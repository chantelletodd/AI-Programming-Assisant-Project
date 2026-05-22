<template>
  <div class="dashboard">
    <NavBar />

    <div class="dash-content">
      <h1 class="page-title">Dashboard</h1>

      <!-- Loading / Error states -->
      <div v-if="loading" class="state-msg">Loading your data...</div>
      <div v-else-if="error" class="state-msg error">{{ error }}</div>

      <div v-else class="dash-grid">

        <!-- Topic Chart -->
        <div class="card chart-card">
          <div class="card-header">
            <h2 class="card-title">Top Topics</h2>
            <span class="card-sub">Last 30 days</span>
          </div>

          <div v-if="topics.length === 0" class="empty">No data yet.</div>
          <div v-else class="bar-chart">
            <div
              v-for="t in topics"
              :key="t.topic"
              class="bar-row"
            >
              <span class="bar-label">{{ t.topic }}</span>
              <div class="bar-track">
                <div
                  class="bar-fill"
                  :style="{ width: barWidth(t.count) + '%' }"
                ></div>
              </div>
              <span class="bar-count">{{ t.count }}</span>
            </div>
          </div>
        </div>

        <!--  Submission History  -->
        <div class="card history-card">
          <div class="card-header">
            <h2 class="card-title">Submission History</h2>
            <span class="card-sub">{{ history.length }} recent</span>
          </div>

          <div v-if="history.length === 0" class="empty">No submissions yet.</div>
          <div v-else class="history-list">
            <div
              v-for="(item, i) in history"
              :key="i"
              class="history-item"
              :class="{ expanded: expandedIndex === i }"
              @click="toggle(i)"
            >
              <div class="history-row">
                <span class="topic-pill">{{ item.topic || 'General' }}</span>
                <code class="code-preview">{{ truncate(item.code_snippet) }}</code>
                <span class="chevron">{{ expandedIndex === i ? '▲' : '▼' }}</span>
              </div>

              <transition name="expand">
                <div v-if="expandedIndex === i" class="history-detail">
                  <div class="detail-section">
                    <p class="detail-label">Code</p>
                    <pre class="detail-code">{{ item.code_snippet }}</pre>
                  </div>
                  <div class="detail-section">
                    <p class="detail-label">Feedback</p>
                    <p class="detail-feedback">{{ item.explanation }}</p>
                  </div>
                </div>
              </transition>
            </div>
          </div>
        </div>

      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import NavBar from './components/NavBar.vue';

export default {
  name: 'Dashboard',
  components: { NavBar },

  data() {
    return {
      userId: 'student_test_01',
      history: [],
      topics: [],
      loading: true,
      error: null,
      expandedIndex: null
    };
  },

  // Fetch dashboard data on mount
  async mounted() {
    try {
      const { data } = await axios.get(`/api/dashboard/${this.userId}`);
      this.history = data.history;
      this.topics  = data.topics;
    } catch (err) {
      this.error = err.response?.data?.error || 'Failed to load dashboard';
    } finally {
      this.loading = false;
    }
  },

  // Calculate bar width as percentage of max count
  methods: {
    // Returns a width percentage for the bar based on the count relative to the max count
    barWidth(count) {
      const max = Math.max(...this.topics.map(t => t.count));
      return max === 0 ? 0 : Math.round((count / max) * 100);
    },
    truncate(str) {
      // Truncate code snippet to one line, max 60 chars, with ellipsis if too long
      if (!str) return '';
      const first = str.trim().split('\n')[0];
      return first.length > 60 ? first.slice(0, 60) + '…' : first;
    },
    toggle(i) { // Toggle expanded index; collapse if clicking the same item
      this.expandedIndex = this.expandedIndex === i ? null : i;
    }
  }
};
</script>

<style scoped>
/* Layout */
.dashboard {
  min-height: 100vh;
}

.dash-content {
  max-width: 1100px;
  margin: 0 auto;
  padding: 0 24px 60px;
}

/* reuse the global page-title style; scoped override for margin */
.page-title {
  font-family: 'Instrument Serif', serif;
  font-weight: 400;
  font-size: clamp(2rem, 4vw, 3rem);
  text-align: center;
  color: #f0ecff;
  margin-top: 100px;
  margin-bottom: 36px;
  text-shadow: 0 0 60px rgba(140, 80, 255, 0.35);
}

/* Grid */
.dash-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}
@media (max-width: 800px) {
  .dash-grid { grid-template-columns: 1fr; }
}

/* Cards */
.card {
  background: rgba(15, 12, 28, 0.75);
  border: 1px solid rgba(100, 70, 200, 0.25);
  border-radius: 16px;
  padding: 22px;
  backdrop-filter: blur(10px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid rgba(100, 70, 200, 0.2);
}

.card-title {
  font-family: 'DM Sans', sans-serif;
  font-size: 1rem;
  font-weight: 700;
  color: #e2d9ff;
  letter-spacing: 0.02em;
}

.card-sub {
  font-size: 0.75rem;
  color: rgba(167, 139, 250, 0.6);
}

/* Bar Chart  */
.bar-chart {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.bar-row {
  display: grid;
  grid-template-columns: 180px 1fr 32px;
  align-items: center;
  gap: 10px;
}

.bar-label {
  font-size: 0.78rem;
  color: #ffffff;
  text-align: right;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.bar-track {
  height: 10px;
  background: rgba(100, 70, 200, 0.12);
  border-radius: 100px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #5b21b6, #9333ea);
  border-radius: 100px;
  transition: width 0.8s cubic-bezier(0.22, 1, 0.36, 1);
  box-shadow: 0 0 8px rgba(147, 51, 234, 0.5);
}

.bar-count {
  font-size: 0.75rem;
  font-weight: 600;
  color: #a78bfa;
  text-align: right;
}

/* History List  */
.history-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-height: 480px;
  overflow-y: auto;
  scrollbar-width: thin;
  scrollbar-color: rgba(100, 70, 200, 0.3) transparent;
}

.history-item {
  background: rgba(37, 33, 54, 0.6);
  border: 1px solid rgba(100, 70, 200, 0.18);
  border-radius: 10px;
  overflow: hidden;
  cursor: pointer;
  transition: border-color 0.2s ease;
}

.history-item:hover,
.history-item.expanded {
  border-color: rgba(120, 60, 220, 0.5);
}

.history-row {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 14px;
}

.topic-pill {
  flex-shrink: 0;
  font-size: 0.7rem;
  font-weight: 600;
  color: rgba(255, 255, 255, 0.85);
  background: rgba(120, 60, 230, 0.2);
  border: 1px solid rgba(120, 60, 230, 0.3);
  padding: 2px 9px;
  border-radius: 100px;
  white-space: nowrap;
}

.code-preview {
  flex: 1;
  font-family: 'Fira Code', monospace;
  font-size: 0.75rem;
  color: #d6d0ed;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.chevron {
  font-size: 0.6rem;
  color: rgba(167, 139, 250, 0.5);
  flex-shrink: 0;
}

/* Expanded Detail */
.history-detail {
  padding: 0 14px 14px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  border-top: 1px solid rgba(100, 70, 200, 0.15);
}

.detail-label {
  font-size: 0.68rem;
  font-weight: 700;
  color: #a78bfa;
  text-transform: uppercase;
  letter-spacing: 1px;
  margin-bottom: 5px;
  margin-top: 10px;
}

.detail-code {
  font-family: 'Fira Code', monospace;
  font-size: 0.76rem;
  color: #ffffff;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 8px;
  padding: 10px 12px;
  overflow-x: auto;
  white-space: pre;
}

.detail-feedback {
  font-size: 0.85rem;
  line-height: 1.65;
  color: #ffffff;
}

/* Expand animation */
.expand-enter-active { transition: all 0.3s ease; }
.expand-leave-active { transition: all 0.2s ease; }
.expand-enter-from, .expand-leave-to { opacity: 0; transform: translateY(-6px); }

/* States  */
.state-msg {
  text-align: center;
  color: #9d8fd4;
  margin-top: 80px;
  font-size: 0.9rem;
}
.state-msg.error { color: #f87171; }
.empty {
  color: rgba(167, 139, 250, 0.4);
  font-size: 0.85rem;
  text-align: center;
  padding: 20px 0;
}
</style>
