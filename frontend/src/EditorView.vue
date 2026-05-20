<template>
  <div id="app">
   
    <NavBar/>

    <h1 class="page-title">Socratic AI Assistant</h1>
    
    <div class="main-layout">
      <div class="editor-column">
        <div class="editor-container">
          <textarea
            class="textbox"
            v-model="userCode"
            placeholder="Paste your Python code here..."
            rows="10"
          ></textarea>
          
          <div class="actions">
            <button class="buttons" @click="getHint()" :disabled="loading">Get Hint</button>
            <button class="buttons premium-btn" @click="getPersonalisedHint()" :disabled="loading || credits <= 0">
              Personalised Hint ({{ credits }} left)
            </button>
          </div>
        </div>
      </div>

      <transition name="slide-fade">
        <div v-if="displayedFeedback" class="feedback-column">
          <div class="feedback-box">
            <div class="feedback-header">
              <strong class="tier">{{ currentTier }}</strong>
              <span class="topic-tag" v-if="topic">{{ topic }}</span>
            </div>
            <p class="feedback-text">{{ displayedFeedback }}</p>
          </div>
        </div>
      </transition>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import NavBar from './components/NavBar.vue';

export default {
  components: { NavBar },
  data() {
    return {
      userCode: '',
      userId: 'student_test_01',
      currentTier: '',
      topic: '',
      credits: 3,
      loading: false,
      error: null,
      feedback: '',
      displayedFeedback: '',
      typingSpeed: 30
    }
  },
  methods: {
    async getHint() {
      this.loading = true;
      this.error = null;
      this.displayedFeedback = "";
      try {
        const response = await axios.post('/api/submit', {
          code: this.userCode,
          user_id: this.userId
        });
        this.feedback = response.data.feedback;
        this.currentTier = response.data.tier;
        this.topic = response.data.topic;
        this.typeText();
      } catch (err) {
        this.error = err.response?.data?.error || "Server connection failed";
      } finally {
        this.loading = false;
      }
    },
    async getPersonalisedHint() {
      this.loading = true;
      this.error = null;
      this.displayedFeedback = "";
      try {
        const response = await axios.post('/api/personalised-hint', {
          code: this.userCode,
          user_id: this.userId
        });
        this.feedback = response.data.feedback;
        this.currentTier = response.data.tier;
        this.topic = response.data.topic;
        this.typeText();
        this.credits--;
      } catch (err) {
        if (err.response?.status === 403) {
          this.error = "You've used all your personalised hints for today.";
        } else {
          this.error = err.response?.data?.error || "Server connection failed";
        }
      } finally {
        this.loading = false;
      }
    },
    typeText() {
      let i = 0;
      this.displayedFeedback = "";
      const interval = setInterval(() => {
        if (i < this.feedback.length) {
          this.displayedFeedback += this.feedback.charAt(i);
          i++;
        } else {
          clearInterval(interval);
        }
      }, this.typingSpeed);
    }
  }
}
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Fira+Code:wght@400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Base ─────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: 'DM Sans', sans-serif;
  min-height: 100vh;

  /* Rich purple-black gradient: deep indigo bloom at top, fading to black */
  background-color: #07060f;
  background-image:
    radial-gradient(ellipse 80% 50% at 50% -10%,  rgba(88, 28, 220, 0.55) 0%,  transparent 70%),
    radial-gradient(ellipse 50% 40% at 80% 110%,  rgba(120, 40, 200, 0.2)  0%,  transparent 60%),
    radial-gradient(ellipse 40% 30% at 10% 90%,   rgba(60,  20, 160, 0.18) 0%,  transparent 60%);
}



/* ── Page Title ───────────────────────────────────── */
.page-title {
  font-family: 'Instrument Serif', serif;
  font-weight: 400;
  font-size: clamp(2.4rem, 5vw, 3.6rem);
  text-align: center;
  color: #f0ecff;
  letter-spacing: -0.01em;

  /* Push down just enough to clear the fixed navbar */
  margin-top: 100px;
  margin-bottom: 36px;

  /* Subtle text glow */
  text-shadow: 0 0 60px rgba(140, 80, 255, 0.35);

  
  line-height: 1.1;
}

/* ── Main Layout ──────────────────────────────────── */
.main-layout {
  display: flex;
  gap: 20px;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px 60px;
  align-items: flex-start;
  justify-content: center;
  transition: all 0.5s ease;
}

.editor-column {
  flex: 1;
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
  max-width: 640px;
}

.feedback-column {
  flex: 1;
  max-width: 640px;
}

/* ── Editor Container ─────────────────────────────── */
.editor-container {
  display: flex;
  flex-direction: column;
  background: rgba(37, 33, 54, 0.75);
  border: 1px solid rgba(100, 70, 200, 0.25);
  border-radius: 16px;
  overflow: hidden;
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
  backdrop-filter: blur(10px);
}

.editor-container:focus-within {
  border-color: rgba(120, 60, 220, 0.6);
  box-shadow: 0 0 24px rgba(98, 30, 194, 0.2), 0 0 0 1px rgba(120, 60, 220, 0.1);
}

.textbox {
  width: 100%;
  min-height: 420px;
  background: transparent;
  color: #ede9fa;
  border: none;
  padding: 18px;
  resize: none;
  outline: none;
  font-family: 'Fira Code', monospace;
  font-size: 0.88rem;
  line-height: 1.65;
}

.textbox::placeholder { color: rgba(160, 140, 220, 0.35); }

.actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  padding: 12px 16px;
  background: rgba(255, 255, 255, 0.025);
  border-top: 1px solid rgba(100, 70, 200, 0.18);
}

/* ── Buttons ──────────────────────────────────────── */
.buttons {
  background: linear-gradient(135deg, #5b21b6, #7c3aed);
  color: white;
  border: none;
  padding: 8px 18px;
  border-radius: 20px;
  font-family: 'DM Sans', sans-serif;
  font-weight: 600;
  font-size: 0.83rem;
  cursor: pointer;
  transition: all 0.2s ease;
  letter-spacing: 0.02em;
}

.buttons:hover:not(:disabled) {
  box-shadow: 0 0 20px rgba(124, 58, 237, 0.55);
  transform: translateY(-2px);
  filter: brightness(1.1);
}

.premium-btn {
  background: linear-gradient(135deg, #6d28d9, #9333ea);
}
.premium-btn:hover:not(:disabled) {
  box-shadow: 0 0 24px rgba(147, 51, 234, 0.6);
}

button:disabled {
  cursor: not-allowed;
  opacity: 0.45;
}

/* ── Feedback Box ─────────────────────────────────── */
.feedback-box {
  background: rgba(15, 12, 28, 0.75);
  border: 1px solid rgba(100, 70, 200, 0.25);
  border-radius: 16px;
  padding: 22px;
  color: #e6edf3;
  min-height: 200px;
  word-wrap: break-word;
  overflow-wrap: break-word;
  white-space: pre-wrap;
  backdrop-filter: blur(10px);
}

.feedback-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  border-bottom: 1px solid rgba(100, 70, 200, 0.2);
  padding-bottom: 12px;
}

.tier {
  font-family: 'DM Sans', sans-serif;
  font-size: 0.75rem;
  font-weight: 700;
  color: #a78bfa;
  text-transform: uppercase;
  letter-spacing: 1.5px;
}

.topic-tag {
  font-size: 0.75rem;
  font-weight: 500;
  color: rgba(167, 139, 250, 0.7);
  background: rgba(120, 60, 230, 0.15);
  border: 1px solid rgba(120, 60, 230, 0.25);
  padding: 3px 10px;
  border-radius: 100px;
}

.feedback-text {
  line-height: 1.7;
  color: #ede9fa;
  font-size: 0.9rem;
}

/* ── Slide Transition ─────────────────────────────── */
.slide-fade-enter-active { transition: all 0.5s cubic-bezier(0.22, 1, 0.36, 1); }
.slide-fade-leave-active { transition: all 0.25s cubic-bezier(0.4, 0, 1, 1); }
.slide-fade-enter-from   { transform: translateX(24px); opacity: 0; }
.slide-fade-leave-to     { transform: translateX(24px); opacity: 0; }

/* ── Error ────────────────────────────────────────── */
.error { color: #f87171; font-weight: bold; }
</style>