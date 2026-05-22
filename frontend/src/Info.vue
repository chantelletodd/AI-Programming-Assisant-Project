<template>
  <div id="info-page">
    <NavBar />

    <h1 class="page-title">How It Works</h1>

    <div class="info-layout">

      <!-- Section 1: Getting Started -->
      <section class="info-card">
        <h2 class="section-title">Getting Started</h2>
        <p class="section-intro">The Socratic AI Assistant helps you debug Python code by guiding you to find the answer yourself — rather than just handing it over.</p>
        <ol class="steps-list">
          <li>
            <span class="step-num">1</span>
            <div>
              <strong>Paste your Python code</strong> into the editor on the main page.
            </div>
          </li>
          <li>
            <span class="step-num">2</span>
            <div>
              <strong>Click a hint button</strong> — either <span class="inline-badge">Get Hint</span> for a free general hint, or <span class="inline-badge premium">Personalised Hint</span> for a hint tailored to your specific code.
            </div>
          </li>
          <li>
            <span class="step-num">3</span>
            <div>
              <strong>Read your feedback.</strong> The assistant will ask you a guiding question or point you in the right direction — it won't just tell you the answer.
            </div>
          </li>
        </ol>
      </section>

      <!-- Section 2: The Three Tiers -->
      <section class="info-card">
        <h2 class="section-title">The Three Response Tiers</h2>
        <p class="section-intro">When you receive a hint, you'll see a tier label in the feedback panel. This tells you how your hint was generated.</p>
        <div class="tier-list">
          <div class="tier-item">
            <span class="tier-badge">Tier 1 · Syntax</span>
            <p>Your code has a <strong>syntax error</strong> — a spelling or formatting mistake that stops Python from running it at all (e.g. a missing colon, mismatched bracket, or bad indentation). This check is instant and always free.</p>
            <p class="tier-example">Example message: <em>"Did you forget a punctuation mark?"</em></p>
          </div>
          <div class="tier-item">
            <span class="tier-badge">Tier 2 · Smart Cache</span>
            <p>Your code is syntactically correct but has a logic error. The system found a <em>very similar</em> submission from a past student and is reusing that feedback. This is fast and still highly relevant to your mistake.</p>
          </div>
          <div class="tier-item">
            <span class="tier-badge">Tier 3 · Novel</span>
            <p>Your code has a logic error the system hasn't seen before. The AI <strong>generates a brand-new hint</strong> specifically for the pattern of mistake in your code. This hint is then saved so future students with the same error benefit from it too.</p>
          </div>
        </div>
      </section>

      <!-- Section 3: Hint Types -->
      <section class="info-card">
        <h2 class="section-title">Normal Hint vs Personalised Hint</h2>
        <div class="comparison-grid">
          <div class="compare-col">
            <h3 class="compare-heading">Get Hint <span class="compare-tag free">Free · Unlimited</span></h3>
            <ul class="compare-list">
              <li>Works for any Python code you paste in</li>
              <li>Feedback is <strong>conceptual</strong> — it describes the <em>type</em> of mistake without referencing your specific variable names or line numbers</li>
              <li>Designed to work across many students with similar errors</li>
              <li>Great for understanding <em>what kind</em> of problem you have</li>
            </ul>
            <p class="compare-example">"Think about what happens to your loop counter each iteration — is it moving in the direction you expect?"</p>
          </div>
          <div class="compare-divider"></div>
          <div class="compare-col">
            <h3 class="compare-heading">Personalised Hint <span class="compare-tag premium">3 per day</span></h3>
            <ul class="compare-list">
              <li>References your <strong>actual variable names</strong> and <strong>line numbers</strong></li>
              <li>Asks a question directly about your specific code</li>
              <li>Limited to <strong>3 uses per day</strong> — the counter in the button shows how many you have left</li>
              <li>Best used when a general hint hasn't been enough</li>
            </ul>
            <p class="compare-example">"On line 4, what value does <code>count</code> hold after the first iteration? Does that match what you intended?"</p>
          </div>
        </div>
      </section>

      <!-- Section 4: The Socratic Method -->
      <section class="info-card">
        <h2 class="section-title">Why Doesn't It Just Tell Me the Answer?</h2>
        <p class="section-intro">This assistant uses the <strong>Socratic method</strong> — a teaching approach based on asking questions rather than giving answers directly.</p>
        <p class="section-body">Research shows that students who work through problems themselves retain the knowledge far better than those who are simply shown the solution. The AI will never write corrected code for you or point to the exact bug. Instead it will help you <em>reason</em> towards the answer by asking targeted questions like:</p>
        <ul class="socratic-examples">
          <li>"What do you expect this line to output? What does it actually output?"</li>
          <li>"Can you trace through your code step-by-step with the input <code>x = 5</code>?"</li>
          <li>"What does this function return when the list is empty?"</li>
        </ul>
        <p class="section-body">Try to answer the question out loud or on paper before going back to your code — that process of reasoning is where the learning happens.</p>
      </section>

      <!-- Section 5: Your History -->
      <section class="info-card">
        <h2 class="section-title">Your History</h2>
        <p class="section-intro">The <strong>History</strong> tab (accessible from the navigation bar) gives you a personal overview of all your past submissions.</p>
        <ul class="compare-list" style="margin-top: 12px;">
          <li><strong>Topic breakdown chart</strong> — a bar chart showing which error categories you encounter most (Variables &amp; Scope, Loops, Functions, Data Structures, Logic &amp; Control Flow)</li>
          <li><strong>Submission log</strong> — every code snippet you have submitted, with the feedback you received, listed in order</li>
        </ul>
        <p class="section-body" style="margin-top: 14px;">Use your history to spot patterns: if Loops keeps appearing at the top of your chart, that is the concept to revisit in your notes or course materials.</p>
      </section>

    </div>
  </div>
</template>

<script>
import NavBar from './components/NavBar.vue';

export default {
  components: { NavBar }
}
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Fira+Code:wght@400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

#info-page {
  font-family: 'DM Sans', sans-serif;
  min-height: 100vh;
  background-color: #07060f;
  background-image:
    radial-gradient(ellipse 80% 50% at 50% -10%, rgba(88, 28, 220, 0.55) 0%, transparent 70%),
    radial-gradient(ellipse 50% 40% at 80% 110%, rgba(120, 40, 200, 0.2) 0%, transparent 60%),
    radial-gradient(ellipse 40% 30% at 10% 90%, rgba(60, 20, 160, 0.18) 0%, transparent 60%);
}

.page-title {
  font-family: 'Instrument Serif', serif;
  font-weight: 400;
  font-size: clamp(2.4rem, 5vw, 3.6rem);
  text-align: center;
  color: #f0ecff;
  letter-spacing: -0.01em;
  margin-top: 100px;
  margin-bottom: 36px;
  text-shadow: 0 0 60px rgba(140, 80, 255, 0.35);
  line-height: 1.1;
}

.info-layout {
  max-width: 760px;
  margin: 0 auto;
  padding: 0 20px 80px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.info-card {
  background: rgba(37, 33, 54, 0.75);
  border: 1px solid rgba(100, 70, 200, 0.25);
  border-radius: 16px;
  padding: 28px 30px;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}

.section-title {
  font-family: 'Instrument Serif', serif;
  font-weight: 400;
  font-size: 1.45rem;
  color: #ffffff;
  margin-bottom: 12px;
  letter-spacing: -0.01em;
}

.section-intro {
  color: rgb(255, 255, 255);
  font-size: 0.92rem;
  line-height: 1.7;
  margin-bottom: 18px;
}

.section-body {
  color: rgb(255, 255, 255);
  font-size: 0.92rem;
  line-height: 1.7;
  margin-bottom: 10px;
}

.steps-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.steps-list li {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  color: #ffffff;
  font-size: 0.92rem;
  line-height: 1.65;
}

/* Step number circles on the left of the steps list */
.step-num {
  flex-shrink: 0;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  background: rgba(120, 60, 230, 0.35);
  border: 1px solid rgba(120, 60, 230, 0.5);
  color: #ffffff;
  font-size: 0.78rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 2px;
}
/*Get hint badge */
.inline-badge {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 600;
  color: #a78bfa;
  background: rgba(120, 60, 230, 0.18);
  border: 1px solid rgba(120, 60, 230, 0.3);
  padding: 2px 9px;
  border-radius: 100px;
}
/*Personalised hint badge */
.inline-badge.premium {
  color: #c084fc;
  background: rgba(147, 51, 234, 0.18);
  border-color: rgba(147, 51, 234, 0.35);
}

.tier-list {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.tier-item {
  background: rgba(15, 12, 28, 0.5);
  border: 1px solid rgba(100, 70, 200, 0.18);
  border-radius: 12px;
  padding: 16px 18px;
}

.tier-badge {
  display: inline-block;
  font-family: 'DM Sans', sans-serif;
  font-size: 0.72rem;
  font-weight: 700;
  color: #cbbafb;
  text-transform: uppercase;
  letter-spacing: 1.4px;
  background: rgba(120, 60, 230, 0.15);
  border: 1px solid rgba(120, 60, 230, 0.25);
  padding: 3px 10px;
  border-radius: 100px;
  margin-bottom: 10px;
}

/* Tier description paragraphs*/
.tier-item p {
  color: rgb(255, 255, 255);
  font-size: 0.9rem;
  line-height: 1.65;
  margin-bottom: 6px;
}

.tier-item p:last-child { margin-bottom: 0; }

/*Tier 1 example message */
.tier-example {
  color: rgb(255, 199, 250) !important;
  font-size: 0.84rem !important;
}

.comparison-grid {
  display: flex;
  gap: 0;
}

.compare-col {
  flex: 1;
  padding: 4px 0;
}

.compare-col:first-child { padding-right: 24px; }
.compare-col:last-child { padding-left: 24px; }

.compare-divider {
  width: 1px;
  background: rgba(100, 70, 200, 0.22);
  flex-shrink: 0;
}

.compare-heading {
  font-size: 0.95rem;
  font-weight: 600;
  color: #ffffff;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.compare-tag {
  font-size: 0.68rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 100px;
  text-transform: uppercase;
  letter-spacing: 0.8px;
}

.compare-tag.free {
  color: #a78bfa;
  background: rgba(120, 60, 230, 0.15);
  border: 1px solid rgba(120, 60, 230, 0.25);
}

.compare-tag.premium {
  color: #c084fc;
  background: rgba(147, 51, 234, 0.18);
  border: 1px solid rgba(147, 51, 234, 0.35);
}

.compare-list {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 14px;
}

.compare-list li {
  color: rgb(255, 255, 255);
  font-size: 0.88rem;
  line-height: 1.6;
  padding-left: 14px;
  position: relative;
}

.compare-list li::before {
  content: '–';
  position: absolute;
  left: 0;
  color: rgba(255, 255, 255, 0.5);
}

.compare-example {
  font-size: 0.84rem;
  color: rgba(255, 255, 255, 0.95);
  background: rgba(89, 23, 212, 0.318);
  border-left: 2px solid rgba(120, 60, 230, 0.35);
  padding: 10px 12px;
  border-radius: 0 8px 8px 0;
  line-height: 1.6;
  font-style: italic;
}

/* Code variable example */
.compare-example code {
  font-family: 'Fira Code', monospace;
  font-style: normal;
  font-size: 0.82rem;
  color: #ffa9e5;
}

.socratic-examples {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 14px 0;
}

/* Socratic Examples in the "Why Doesnt it just tell  Me the Answer section"*/
.socratic-examples li {
  color: rgb(255, 255, 255);
  font-size: 0.88rem;
  font-style: italic;
  line-height: 1.6;
  padding-left: 16px;
  position: relative;
}

.socratic-examples li::before {
  content: '"';
  position: absolute;
  left: 0;
  color: rgba(167, 139, 250, 0.4);
  font-style: normal;
  font-weight: 700;
}

.socratic-examples code {
  font-family: 'Fira Code', monospace;
  font-style: normal;
  font-size: 0.82rem;
  color: #ffffff;
}

@media (max-width: 580px) {
  .comparison-grid { flex-direction: column; gap: 20px; }
  .compare-divider { display: none; }
  .compare-col:first-child, .compare-col:last-child { padding: 0; }
  .info-card { padding: 22px 18px; }
}
</style>
