<template>
  <div id="app">
    <h1>Socratic AI Assistant</h1>
    
    <div class="editor-container">
      <textarea class="textbox"
        v-model="userCode" 
        placeholder="Paste your Python code here..."
        rows="10"
      ></textarea>
      
      <div class="actions">
        <button @click="getHint(false)" :disabled="loading">Get Hint</button>
        <button @click="getHint(true)" :disabled="loading || credits <= 0">
          Personalised Hint ({{ credits }} left)
        </button>
      </div>
    </div>

    <div v-if="feedback" class="feedback-box" :class="tierClass">
      <strong class="tier">{{ currentTier }}</strong>
      <p class="feedback-text">{{ feedback }}</p>
      <small v-if="topic">Topic: {{ topic }}</small>
    </div>
    
    <p v-if="error" class="error">{{ error }}</p>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      userCode: '',
      userId: 'student_test_01',
      feedback: '',
      currentTier: '',
      topic: '',
      credits: 3,
      loading: false,
      error: null
    }
  },
  methods: {
    async getHint(isManual) {
      this.loading = true;
      this.error = null;
      try {
        const response = await axios.post('/api/submit', {
          code: this.userCode,
          user_id: this.userId,
          force_fresh: isManual
        });
        
        this.feedback = response.data.feedback;
        this.currentTier = response.data.tier;
        this.topic = response.data.topic;
        
        if (isManual) this.credits--;
      } catch (err) {
        this.error = err.response?.data?.error || "Server connection failed";
      } finally {
        this.loading = false;
      }
    }
  }
}
</script>

<style>

.textbox{border-radius: 10px; margin-bottom: 20px; }
.textbox:hover{border-color: #646cff; outline: none;}
.feedback-box { padding: 15px; border-radius: 10px; margin-top: 20px; background: #f0f7ff; border-left: 5px solid #007bff; }
.feedback-text{color: black;}
.tier { font-size: 1.2em; color: black;}
.error { color: red; font-weight: bold; }
textarea { width: 100%; font-family: monospace; padding: 10px; }
button:hover:not(:disabled) {
  /* box-shadow: [horizontal] [vertical] [blur] [spread] [color] */
  box-shadow: 0 0 15px rgba(100, 108, 255, 0.6);
  transform: translateY(-2px); /* Optional: subtle "lift" effect */
}

/* Specific glow for the Personalised button if you want it to look different */
.premium-btn:hover:not(:disabled) {
  box-shadow: 0 0 20px rgba(155, 89, 182, 0.7); /* A softer purple glow */
}

/* Ensure disabled buttons don't glow */
button:disabled {
  cursor: not-allowed;
  opacity: 0.6;
}
</style>