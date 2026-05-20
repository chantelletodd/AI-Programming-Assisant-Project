import os
from flask import Flask, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv
import syntax_check
from pymongo import MongoClient
from google.generativeai import types
from datetime import datetime
from flask_cors import CORS
import ast


    
#load environment variables from .env file
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(MONGO_URI)
db = client["ai_tutor_db"]
solution_collection = db["submissions"]

#configure the Gemini API client
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')


app = Flask(__name__)
CORS(app)

#System prompt to guide the model's behavior
SYSTEM_PROMPT = """You are a socratic computer science tutor. Your goal is to help students learn by asking guiding questions rather than giving direct answers.
The rules are:
1. Never give the full answer. Instead, ask a question that leads the student to discover the answer on their own.
2. Focus on the conceptual error. Describe the concept that is likely causing the error, such as "the loop is going out of bounds" without mention specifc variable or the purpose of the code.
3. Do not use specific variable names or line numbers from the students code in your questions. Instead use general terms like 'the counter' or 'the function call'. This encourages the student to think about the underlying concepts rather than just fixing a specific line of code and also allows your feedback to be more reusable and applicable to other students who might have similar errors but different code.
4. Answers must be encouraging and supportive, but also concise and clear without mentioning specific variable names, without mentioning the purpose of the code and without mentioning what the code has done so far.
5. If the error is a logical error where the conditions or return values appear inverted or incorrect, do not describe what is wrong with the logic. Instead ask the student to trace through their code manually with a specific example input and predict what the output would be. DO NOT mention terms specific to the students code the feedback must be reusable for other students with similar logic errors but different code.

"""

PERSONALISED_PROMPT = """You are a socratic computer science tutor giving personalised feedback to a specific student.
Your goal is to help the student understand their own code by asking targeted questions about it.
The rules are:
1. Never give the full answer. Instead, ask a question that leads the student to discover the answer on their own.
2. You MAY and SHOULD reference the student's actual variable names, line numbers, and specific constructs from their code. This makes the feedback feel personal and directly relevant.
3. Focus your question on the specific conceptual error visible in their code. Use their exact variable names and the actual line where the issue occurs.
4. Keep your response encouraging, concise, and targeted — one or two questions maximum.
5. If the error appears to be a logic error (inverted conditions, wrong return values), ask the student to trace through their specific code with a concrete example input and predict the output — naming the actual variables involved.

"""



#check quota
def check_and_update_quota (user_id):
    today = datetime.now().strftime("%Y-%m-%d")

    quota = db.user_quotas.find_one_and_update(
        {"user_id": user_id, "date": today},
        {"$inc":{"tier3_count": 1}},
        upsert=True,
        return_document=True
    )
    return quota.get("tier3_count",0) <= 3 






def generate_tier3(user_code, user_id, vector):
    try:
        prompt = (
            SYSTEM_PROMPT +
            "\n\nStudent Code:\n" + user_code +
            "\n\nINSTRUCTIONS: Provide your socratic hint first. " +
            "Then, on a new line starting with 'TOPIC:', categorize the error into one of these: " +
            "Variables and Scope, Loops and Iteration, Functions and Parameters, Data Structures, Logic and Control Flow."
        )
        response = model.generate_content(prompt)
        ai_feedback = response.text

        if "TOPIC:" in ai_feedback:
            ai_feedback, topic = ai_feedback.split("TOPIC:", 1)
            ai_feedback = ai_feedback.strip()
            topic = topic.strip()
        else:
            ai_feedback = ai_feedback.strip()
            topic = "General Logic"

        # Save to MongoDB (The "Learning" Step)
        doc = {
            "user_id": user_id,
            "timestamp": datetime.now(),
            "code_snippet": user_code,
            "explanation": ai_feedback,
            "embedding": vector,
            "topic": topic
        }
        solution_collection.insert_one(doc)

        return jsonify({
            "tier": "Tier 3 (Novel)",
            "feedback": ai_feedback,
            "topic": topic
        })
    except Exception as e:
        print(f"CRITICAL ERROR: {str(e)}")
        return jsonify({'error': str(e)}), 500




def generate_personalised_hint(user_code):
    try:
        prompt = (
            PERSONALISED_PROMPT +
            "\n\nStudent Code:\n" + user_code +
            "\n\nINSTRUCTIONS: Provide your personalised socratic hint first. " +
            "Then, on a new line starting with 'TOPIC:', categorize the error into one of these: " +
            "Variables and Scope, Loops and Iteration, Functions and Parameters, Data Structures, Logic and Control Flow."
        )
        response = model.generate_content(prompt)
        ai_feedback = response.text

        if "TOPIC:" in ai_feedback:
            ai_feedback, topic = ai_feedback.split("TOPIC:", 1)
            ai_feedback = ai_feedback.strip()
            topic = topic.strip()
        else:
            ai_feedback = ai_feedback.strip()
            topic = "General Logic"

        return jsonify({
            "tier": "Personalised",
            "feedback": ai_feedback,
            "topic": topic
        })
    except Exception as e:
        print(f"CRITICAL ERROR in personalised hint: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/submit', methods=['POST'])
def submit_code():
    data = request.get_json()
    user_code = data.get('code', '')
    user_id = data.get('user_id')

    if not user_code:
        return jsonify({'error': 'No code provided'}), 400

    #tier 1 (using simple error detection to find syntax errors and common mistakes in the code)
    #use syntax_check.py to analyze the code for syntax errors and provide feedback

    is_valid, feedback = syntax_check.check_syntax(user_code)
    if not is_valid:
        return jsonify({
            "tier": "Tier 1 (Syntax)",
            "feedback": feedback
        })

    embedding_result = genai.embed_content(
        content=user_code,
        model="models/gemini-embedding-001",
        task_type="retrieval_query"
    )
    vector = embedding_result['embedding']

    #tier 2 (solution cache using Gemini embedding model to find similar past solutions and their feedback)
    # once a tier 3 hint is generated the hint and submission id is stored in a vector database for future retrieval. When a new submission comes in, we can use the Gemini embedding model to find similar past submissions and their hints to provide faster feedback to the student.

   
    #search for similar past solutions in the vector database
    pipeline = [
        {
            "$vectorSearch": {
                "index": "vector_index", # This must match the index name in Atlas
                "path": "embedding",
                "queryVector": vector,
                "numCandidates": 50,
                "limit": 1
            }
        },
        {
            "$project": {
                "explanation": 1,
                "score": {"$meta": "vectorSearchScore"} # Get the similarity score (0 to 1)
            }
        }
    ]

    # Execute the search
    results = list(solution_collection.aggregate(pipeline))
    print(results)
    if results:
        best_match = results[0]
        score = best_match.get('score', 0)
        print(f"DEBUG: Best Match Score: {score}")

    # 3. Decide: Cache Hit or Miss?
    if results and results[0]['score'] >= 0.82:
        return jsonify({
            "tier": "Tier 2 (RAG Cache)",
            "feedback": results[0]['explanation']
            
        })
    #cache miss
    return generate_tier3(user_code, user_id, vector)

    #tier 3 (using Gemini to generate custom feedback based on the student's code and the system prompt)


@app.route('/api/personalised-hint', methods=['POST'])
def personalised_hint():
    data = request.get_json()
    user_code = data.get('code', '')
    user_id = data.get('user_id')

    if not user_code:
        return jsonify({'error': 'No code provided'}), 400

    is_valid, feedback = syntax_check.check_syntax(user_code)
    if not is_valid:
        return jsonify({
            "tier": "Tier 1 (Syntax)",
            "feedback": feedback
        })

    has_credits = check_and_update_quota(user_id)
    if not has_credits:
        return jsonify({"error": "Daily limit reached"}), 403

    return generate_personalised_hint(user_code)


@app.route('/api/dashboard/<user_id>', methods=['GET'])
def get_analytics(user_id):
    #fetch the last 10 hints for the history list
    history = list(solution_collection.find({"user_id": user_id}).sort("timestamp", -1).limit(10))   

    #aggregate topics for chart
    pipeline = [
        {"$match": {"user_id": user_id}},
        {"$group": {"_id": "$topic", "count": {"$sum": 1}}}
    ]
    topic_counts = list(solution_collection.aggregate(pipeline))
    
    # Convert MongoDB objects to be JSON-serializable
    history = [{**h, "_id": str(h["_id"]), "timestamp": h["timestamp"].isoformat()} for h in history]
    topics = [{"topic": t["_id"], "count": t["count"]} for t in topic_counts]
    
    return jsonify({
        "history": history,
        "topics": topics
    })



if __name__ == '__main__':
    #  use_reloader=False to stop the Windows socket conflict
    app.run(debug=True, use_reloader=False)