import requests
import json

URL = "http://127.0.0.1:5000/api/submit"

user_id = "student_test_01"

def test_request(description, code, force_fresh=False):
    print(f"\n--- Testing: {description} ---")
    payload = {
        "user_id": user_id,
        "code": code,
        "force_fresh": force_fresh
    }
    
    try:
        response = requests.post(URL, json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"Connection Error: {e}")

# TEST 1: Syntax Error (Should trigger Tier 1) 
test_request("Tier 1 Syntax Check", "print('Hello'")

# TEST 2: Novel Logic Error (Should trigger Tier 3 Novel and save to Cache) 
test_request("Tier 3 Novel Error", "x = 10\ny = 0\nprint(x / y)", force_fresh=False)

# TEST 3: Repeat Same Error (Should trigger Tier 2 Cache) 
test_request("Tier 2 Cache Hit", "x = 10\ny = 0\nprint(x / y)", force_fresh=False)

# TEST 4: Manual Request (Should use 1 of 3 daily credits) 
test_request("Tier 3 Manual (Spend Credit)", "x = 10\ny = 0\nprint(x / y)", force_fresh=True)


