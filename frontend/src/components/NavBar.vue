<template>
    <!-- Navbar.vue -->
     <!-- Floating Nav Bar -->
    <nav class="navbar">
    
      <div class="nav-links">
        <a href="/" class="nav-link">Editor</a>
        <a href="/history" class="nav-link">History</a>
        <a href="/info" class="nav-link">Info</a>
      </div>
    </nav>
</template>

<style>
/* ── Floating Navbar ──────────────────────────────── */
.navbar {
  position: fixed;
  top: 18px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 100;
 
  display: flex;
  align-items: center;
  gap: 32px;

  padding: 10px 20px;
  border-radius: 100px;

  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  border: 1px solid rgba(255, 255, 255, 0.10);
  box-shadow:
    0 4px 32px rgba(0, 0, 0, 0.45),
    0 0 0 1px rgba(100, 60, 220, 0.12),
    inset 0 1px 0 rgba(255, 255, 255, 0.08);
}




.nav-links {
  display: flex;
  align-items: center;
  gap: 4px;
}

.nav-link {
  padding: 5px 14px;
  border-radius: 100px;
  font-size: 0.82rem;
  font-weight: 500;
  color: rgba(255, 255, 255);
  text-decoration: none;
  transition: all 0.2s ease;
  letter-spacing: 0.01em;
}
.nav-link:hover { color: #e2d9ff; background: rgba(255,255,255,0.07); }
.nav-link.active {
  color: #fff;
  background: rgba(120, 60, 230, 0.35);
  box-shadow: 0 0 12px rgba(120, 60, 230, 0.25);
}



</style>