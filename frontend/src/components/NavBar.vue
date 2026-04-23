<template>
    <!-- Navbar.vue -->
     <!-- Floating Nav Bar -->
    <nav class="navbar">
      <div class="nav-logo">
        <span class="nav-dot"></span>
        Socratic
      </div>
      <div class="nav-links">
        <a href="/" class="nav-link active">Editor</a>
        <a href="/history" class="nav-link">History</a>
        <a href="#" class="nav-link">Docs</a>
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

.nav-logo {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
  font-size: 0.9rem;
  color: #e2d9ff;
  letter-spacing: 0.02em;
  white-space: nowrap;
}

.nav-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #8b5cf6;
  box-shadow: 0 0 8px rgba(139, 92, 246, 0.8);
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
  color: rgba(200, 190, 240, 0.65);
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

.nav-credits {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 0.78rem;
  font-weight: 500;
  color: rgba(180, 160, 255, 0.75);
  white-space: nowrap;
}
.credit-icon { font-size: 0.7rem; color: #a78bfa; }
</style>