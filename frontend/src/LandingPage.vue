<template>
  <div id="app">
   
    <NavBar/>

    <h1 class="page-title"> Welcome to Socratic AI Assistant</h1>
    
    <div class="main-layout">
        <div class="welcome-column">
          <p class="welcome-text">
            Get hints and feedback on your Python code submissions, track your progress, and explore insights with our interactive dashboard. 
          </p>
            <a href="/" class="btn">Get Started</a>
            <a href="/" class="btn">Sign In</a>

        </div>
      </div>
  </div>

   
</template>

<script>
import NavBar from './components/NavBar.vue';
export default {
  components: { NavBar }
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

.btn{

    display: inline-block;
    margin-top: 20px;
    margin-right: 20px;
    padding: 12px 28px;
    border-radius: 100px;
    font-size: 0.9rem;
    font-weight: 500;
    color: #e2d9ff;
    text-decoration: none;
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.10);
    box-shadow:
        0 4px 32px rgba(0, 0, 0, 0.45),
        inset 0 1px 0 rgba(255, 255, 255, 0.08);

}
</style>