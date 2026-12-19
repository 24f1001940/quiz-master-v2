<template>
  <div class="user-dashboard min-vh-100 d-flex flex-column" v-if="authReady">
    <!-- Navbar -->
    <nav
      class="navbar navbar-expand-lg navbar-dark bg-teal shadow-sm mb-4 rounded"
    >
      <div class="container-fluid">
        <a class="navbar-brand d-flex align-items-center" href="#">
          <i class="fas fa-graduation-cap me-2"></i>Quiz Master
        </a>
        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#userNavbar"
          aria-controls="userNavbar"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="userNavbar">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0 gap-3">
            <li class="nav-item">
              <a
                class="nav-link"
                :class="{ active: tab === 'dashboard' }"
                href="#"
                @click.prevent="tab = 'dashboard'"
                >Dashboard</a
              >
            </li>
            <li class="nav-item">
              <a
                class="nav-link"
                :class="{ active: tab === 'history' }"
                href="#"
                @click.prevent="
                  tab = 'history';
                  fetchHistory();
                "
                >History</a
              >
            </li>
            <li class="nav-item">
              <a
                class="nav-link"
                :class="{ active: tab === 'summary' }"
                href="#"
                @click.prevent="
                  tab = 'summary';
                  fetchStats();
                "
                >Summary</a
              >
            </li>
            <li class="nav-item">
              <a
                class="nav-link"
                :class="{ active: tab === 'profile' }"
                href="#"
                @click.prevent="tab = 'profile'"
                >Profile</a
              >
            </li>
          </ul>

          <form
            class="d-flex me-3"
            @submit.prevent="doSearch"
            role="search"
            aria-label="Search quizzes and subjects"
          >
            <input
              class="form-control me-2"
              v-model="searchInput"
              placeholder="Search subjects/quizzes"
              aria-label="Search subjects and quizzes"
            />
            <button class="btn btn-outline-light" type="submit">Search</button>
          </form>

          <button
            class="btn btn-outline-danger"
            @click="logout"
            aria-label="Logout"
          >
            <i class="fas fa-sign-out-alt"></i>
          </button>
        </div>
      </div>
    </nav>

    <!-- DASHBOARD: PROFILE + STATS -->
    <div class="container flex-grow-1" v-if="tab === 'dashboard'">
      <div class="row gy-4 mb-4">
        <div class="col-lg-4">
          <div class="profile-card p-4 text-center shadow rounded bg-gradient">
            <div class="profile-avatar mb-3" aria-label="User initials avatar">
              <span class="avatar-initials">{{
                initials(user.full_name)
              }}</span>
            </div>
            <h4>{{ user.full_name }}</h4>
            <div class="text-muted">{{ user.qualification }}</div>
            <div><i class="fas fa-calendar-alt me-2"></i>{{ user.dob }}</div>
            <div><i class="fas fa-user me-2"></i>{{ user.username }}</div>
          </div>
        </div>

        <div class="col-lg-8">
          <div class="row g-4">
            <div class="col-md-4" v-for="(val, label) in stats" :key="label">
              <div class="quiz-card p-4 text-center shadow rounded">
                <h6 class="text-muted mb-1">{{ label }}</h6>
                <h2 class="mb-0">{{ val }}</h2>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Subject & Chapter Select + Quizzes -->
      <div class="row g-4">
        <div class="col-12 mb-4">
          <div class="fw-semibold text-dark fs-4 mb-3">Select Quizzes</div>
          <div class="row g-3 align-items-end">
            <div class="col-sm-6">
              <label class="form-label fw-semibold" for="subject-select"
                >Browse Subjects:</label
              >
              <select
                id="subject-select"
                class="form-select"
                v-model="selectedSubject"
                @change="onSelectSubject"
                aria-label="Select Subject"
              >
                <option value="">-- Select Subject --</option>
                <option v-for="s in filteredSubjects" :key="s.id" :value="s.id">
                  {{ s.name }}
                </option>
              </select>
            </div>
            <div class="col-sm-6" v-if="chapterList.length">
              <label class="form-label fw-semibold" for="chapter-select"
                >Chapters:</label
              >
              <select
                id="chapter-select"
                class="form-select"
                v-model="selectedChapter"
                @change="onSelectChapter"
                aria-label="Select Chapter"
              >
                <option value="">-- Select Chapter --</option>
                <option v-for="c in chapterList" :key="c.id" :value="c.id">
                  {{ c.name }}
                </option>
              </select>
            </div>
          </div>
        </div>

        <div class="col-12" v-if="filteredQuizzes.length">
          <h5 class="mb-3">Available Quizzes</h5>
          <div class="row g-3" role="list">
            <div
              class="quiz-card p-4 d-flex flex-column shadow rounded"
              v-for="quiz in filteredQuizzes"
              :key="quiz.id"
              role="listitem"
            >
              <div>
                <h5 class="fw-semibold mb-1">{{ quiz.title }}</h5>
                <div class="mb-2 text-muted small">
                  <i class="fas fa-clock text-primary me-1"></i
                  >{{ quiz.time_duration }} min
                </div>
                <div>
                  <strong>Opens:</strong>
                  {{ prettyDatetime(quiz.date_of_quiz) }}
                </div>
                <div v-if="getQuizEndTime(quiz)">
                  <strong>Closes:</strong>
                  {{ prettyDatetime(getQuizEndTime(quiz)) }}
                </div>
                <span
                  class="badge bg-warning"
                  v-if="checkQuizStatus(quiz) === 'not_started'"
                >
                  <i class="fas fa-lock"></i> Not open yet
                </span>
                <span
                  class="badge bg-danger"
                  v-else-if="checkQuizStatus(quiz) === 'expired'"
                >
                  <i class="fas fa-lock"></i> Expired
                </span>
              </div>
              <button
                class="btn btn-primary mt-auto"
                @click="startQuiz(quiz)"
                :disabled="checkQuizStatus(quiz) !== 'open'"
                :aria-disabled="checkQuizStatus(quiz) !== 'open'"
                :aria-label="`Attempt Quiz ${quiz.title}`"
              >
                Attempt Quiz
              </button>
            </div>
          </div>
        </div>

        <div
          v-if="selectedChapter && !filteredQuizzes.length"
          class="text-muted ps-3"
        >
          No quizzes found for this chapter.
        </div>
      </div>
    </div>
    <!-- QUIZ ATTEMPT VIEW -->
    <div v-if="tab === 'attempt'">
      <div
        class="card shadow p-4 mx-auto quiz-attempt-area"
        style="max-width: 600px; position: relative"
      >
        <div class="d-flex justify-content-between align-items-center mb-3">
          <div>
            <b>{{ activeQuiz.title }}</b>
            <span class="text-muted small ms-2"
              >({{ currQuizIndex + 1 }} / {{ quizQuestions.length }})</span
            >
          </div>
          <span>
            <i class="fas fa-clock text-primary"></i>
            <b :class="{ 'text-danger': timeLeft <= 20 }">
              {{ Math.floor(timeLeft / 60) }}:{{
                (timeLeft % 60).toString().padStart(2, "0")
              }}
            </b>
          </span>
        </div>
        <div
          class="circle-nav mb-3 d-flex flex-wrap justify-content-center"
          role="navigation"
          aria-label="Question navigation"
        >
          <span
            v-for="(q, i) in quizQuestions"
            :key="'nav' + i"
            class="circle-num"
            :class="{
              active: i === currQuizIndex,
              answered: !!quizAnswers[q.id],
              correct: submitted && isCorrect(q, quizAnswers[q.id]),
            }"
            @click="gotoQuestion(i)"
            tabindex="0"
            @keyup.enter="gotoQuestion(i)"
            aria-current="false"
            >{{ i + 1 }}</span
          >
        </div>
        <form @submit.prevent="submitQuiz">
          <div v-if="currentQuestion" class="question-box mb-4">
            <div class="fw-semibold mb-2">
              {{ currQuizIndex + 1 }}. {{ currentQuestion.question_statement }}
            </div>
            <div
              class="ms-2"
              role="radiogroup"
              :aria-labelledby="'question-' + currentQuestion.id"
            >
              <div
                v-for="(opt, oi) in currentQuestion.options"
                :key="'qo' + oi"
                class="form-check my-1"
              >
                <input
                  :id="'q' + currentQuestion.id + 'opt' + oi"
                  type="radio"
                  class="form-check-input"
                  :name="'qRadio'"
                  :value="indexToLetter(oi)"
                  v-model="quizAnswers[currentQuestion.id]"
                  :disabled="submitted"
                  @keyup.enter.prevent
                />
                <label
                  :for="'q' + currentQuestion.id + 'opt' + oi"
                  class="form-check-label"
                  :class="{
                    'text-success fw-bold':
                      submitted &&
                      currentQuestion.correct_option === indexToLetter(oi),
                    'text-danger':
                      submitted &&
                      quizAnswers[currentQuestion.id] === indexToLetter(oi) &&
                      currentQuestion.correct_option !== indexToLetter(oi),
                  }"
                >
                  {{ indexToLetter(oi) }}. {{ opt }}
                  <span
                    v-if="
                      submitted &&
                      currentQuestion.correct_option === indexToLetter(oi)
                    "
                    class="badge bg-success ms-1"
                    >Correct</span
                  >
                  <span
                    v-if="
                      submitted &&
                      quizAnswers[currentQuestion.id] === indexToLetter(oi) &&
                      currentQuestion.correct_option !== indexToLetter(oi)
                    "
                    class="badge bg-danger ms-1"
                  >
                    Your answer
                  </span>
                </label>
              </div>
            </div>
          </div>
          <!-- Save & nav controls -->
          <div class="d-flex justify-content-between align-items-center mt-3">
            <button
              class="btn btn-outline-secondary"
              :disabled="currQuizIndex === 0"
              type="button"
              @click="prevQuestion"
            >
              <i class="fas fa-arrow-left"></i> Back
            </button>
            <div class="">
              <button
                class="btn btn-outline-primary me-2"
                v-if="currQuizIndex < quizQuestions.length - 1"
                type="button"
                @click="nextQuestion"
              >
                Save & Next <i class="fas fa-arrow-right"></i>
              </button>
              <button
                class="btn btn-success me-2"
                v-if="currQuizIndex === quizQuestions.length - 1 && !submitted"
                type="button"
                @click="submitQuiz"
              >
                <i class="fas fa-check"></i> Submit
              </button>
              <button class="btn btn-secondary" type="button" @click="stopQuiz">
                Cancel
              </button>
            </div>
          </div>
        </form>
        <div class="mt-4" v-if="submitted">
          <h5>Score: {{ lastScore }} / {{ quizQuestions.length }}</h5>
          <button class="btn btn-primary mt-2" @click="stopQuiz">
            Back to Dashboard
          </button>
        </div>
      </div>
    </div>

    <!-- HISTORY TAB -->
    <div v-if="tab === 'history'" class="container">
      <h3 class="fw-bold mb-4">Quiz History</h3>
      <div class="table-responsive">
        <input
          class="form-control mb-2"
          v-model="historySearch"
          placeholder="Search quiz history (title/date/score)"
          aria-label="Search quiz history"
        />
        <table class="table align-middle table-hover">
          <thead class="table-light">
            <tr>
              <th>Date</th>
              <th>Quiz</th>
              <th>Score</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="entry in filteredHistory" :key="entry.id">
              <td>{{ entry.timestamp.split(" ")[0] }}</td>
              <td>{{ entry.quizTitle }}</td>
              <td>{{ entry.score }}</td>
              <td>
                <button
                  class="btn btn-sm btn-outline-secondary"
                  @click="viewHistory(entry)"
                >
                  Details
                </button>
              </td>
            </tr>
            <tr v-if="!filteredHistory.length">
              <td colspan="4" class="text-center text-muted">
                No history found.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <div
        v-if="showHistoryModal"
        class="modal"
        @click.self="showHistoryModal = false"
        role="dialog"
        aria-modal="true"
        aria-labelledby="historyModalLabel"
      >
        <div
          class="modal-content"
          style="min-width: 300px; max-width: 500px"
          role="document"
        >
          <h5 id="historyModalLabel" class="mb-3">Quiz Details</h5>
          <b>Quiz:</b> {{ historyDetail.quizTitle }}<br />
          <b>Date:</b> {{ historyDetail.timestamp }}<br />
          <b>Score:</b> {{ historyDetail.score }}/{{ historyDetail.total
          }}<br />
          <div class="text-end mt-3">
            <button class="btn btn-secondary" @click="showHistoryModal = false">
              Close
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- SUMMARY TAB -->
    <div v-if="tab === 'summary'" class="container mt-4">
      <button
        class="btn btn-outline-primary mb-3"
        @click="requestExportHistory"
      >
        Export My Quiz History (CSV)
      </button>

      <div class="row g-3">
        <div class="col-md-6">
          <canvas id="scoreChart" aria-label="Score Chart" role="img"></canvas>
        </div>
        <div class="col-md-6">
          <canvas
            id="pieChart"
            aria-label="Correct vs Incorrect Chart"
            role="img"
          ></canvas>
        </div>
        <div class="col-md-6">
          <canvas
            id="topicChart"
            aria-label="Topic Distribution Chart"
            role="img"
          ></canvas>
        </div>
        <div class="col-md-6">
          <canvas
            id="attemptChart"
            aria-label="Attempts Per Quiz Chart"
            role="img"
          ></canvas>
        </div>
      </div>
    </div>

    <!-- PROFILE TAB -->
    <div v-if="tab === 'profile'" class="container">
      <div class="card p-4 mx-auto" style="max-width: 400px">
        <div class="d-flex flex-column align-items-center">
          <div class="profile-avatar mb-3">
            <span class="avatar-initials">{{ initials(user.full_name) }}</span>
          </div>
          <h4>{{ user.full_name }}</h4>
          <div>{{ user.qualification }}</div>
          <div>
            <i class="fas fa-birthday-cake"></i> <span>{{ user.dob }}</span>
          </div>
          <div>
            <i class="fas fa-user"></i> <span>{{ user.username }}</span>
          </div>
          <div>
            <span class="badge bg-secondary">{{ user.role }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
/* eslint-disable */
import axios from "axios";
import Chart from "chart.js/auto";
const BASE_API = "http://localhost:5000/user";

export default {
  name: "UserDashboard",
  data() {
    return {
      tab: "dashboard",
      authReady: false,
      user: {},
      stats: {},
      subjects: [],
      filteredSubjects: [],
      chapters: [],
      quizList: [],
      filteredQuizzes: [],
      selectedSubject: "",
      selectedChapter: "",
      chapterList: [],
      quizQuestions: [],
      quizAnswers: {},
      currQuizIndex: 0,
      activeQuiz: {},
      timeLeft: 0,
      timer: null,
      submitted: false,
      lastScore: 0,
      history: [],
      historySearch: "",
      showHistoryModal: false,
      historyDetail: {},
      searchInput: "",
    };
  },
  computed: {
    filteredHistory() {
      if (!this.historySearch) return this.history;
      const q = this.historySearch.trim().toLowerCase();
      return this.history.filter(
        (e) =>
          (e.quizTitle || "").toLowerCase().includes(q) ||
          (e.timestamp || "").toLowerCase().includes(q) ||
          (e.score || "").toString().includes(q)
      );
    },
    currentQuestion() {
      return this.quizQuestions && this.quizQuestions.length
        ? this.quizQuestions[this.currQuizIndex]
        : null;
    },
  },
  async created() {
    const token = localStorage.getItem("token");
    if (!token) return this.$router.push("/login");
    try {
      const { data: u } = await axios.get(BASE_API + "/me", {
        headers: { Authorization: "Bearer " + token },
      });
      this.user = u;
      this.authReady = true;
      await this.fetchSubjects();
      await this.fetchStats();
      await this.fetchHistory();
    } catch (e) {
      alert("Session expired. Please log in.");
      localStorage.clear();
      return this.$router.push("/login");
    }
  },
  methods: {
    initials(name) {
      if (!name) return "U";
      const parts = name.trim().split(" ");
      if (parts.length > 1) return (parts[0][0] + parts[1][0]).toUpperCase();
      return name[0].toUpperCase();
    },
    async logout() {
      localStorage.clear();
      this.$router.push("/login");
    },
    async fetchSubjects() {
      const token = localStorage.getItem("token");
      const { data } = await axios.get(BASE_API + "/subjects", {
        headers: { Authorization: "Bearer " + token },
      });
      this.subjects = data;
      this.filteredSubjects = data;
      this.selectedSubject = "";
      this.selectedChapter = "";
      this.chapterList = [];
      this.quizList = [];
      this.filteredQuizzes = [];
    },
    prettyDatetime(dt) {
      if (!dt) return "";
      return new Date(dt).toLocaleString("en-IN", {
        timeZone: "Asia/Kolkata",
        hour12: false,
        year: "numeric",
        month: "short",
        day: "numeric",
        hour: "2-digit",
        minute: "2-digit",
      });
    },
    getQuizEndTime(quiz) {
      if (!quiz?.date_of_quiz || !quiz?.time_duration) return "";
      const startUTC = new Date(quiz.date_of_quiz);
      return new Date(startUTC.getTime() + Number(quiz.time_duration) * 60000);
    },
    checkQuizStatus(quiz) {
      if (!quiz?.date_of_quiz || !quiz?.time_duration) return "expired";
      const nowUTC = new Date(new Date().toISOString());
      const startUTC = new Date(quiz.date_of_quiz);
      const endUTC = new Date(
        startUTC.getTime() + Number(quiz.time_duration) * 60000
      );
      if (nowUTC < startUTC) return "not_started";
      if (nowUTC > endUTC) return "expired";
      return "open";
    },
    async onSelectSubject() {
      this.selectedChapter = "";
      this.chapterList = [];
      this.quizList = [];
      if (!this.selectedSubject) return;
      const token = localStorage.getItem("token");
      const { data } = await axios.get(
        `${BASE_API}/chapters/${this.selectedSubject}`,
        {
          headers: { Authorization: "Bearer " + token },
        }
      );
      this.chapterList = data;
      this.filteredQuizzes = [];
    },
    async onSelectChapter() {
      this.quizList = [];
      if (!this.selectedChapter) return;
      const token = localStorage.getItem("token");
      const { data } = await axios.get(
        `${BASE_API}/quizzes/${this.selectedChapter}`,
        {
          headers: { Authorization: "Bearer " + token },
        }
      );
      this.quizList = data.map((q) => ({
        ...q,
        chapter_id: this.selectedChapter,
      }));
      this.filteredQuizzes = this.quizList;
    },
    indexToLetter(i) {
      return String.fromCharCode(65 + i);
    },
    async startQuiz(quiz) {
      const token = localStorage.getItem("token");
      try {
        const { data } = await axios.get(`${BASE_API}/questions/${quiz.id}`, {
          headers: { Authorization: "Bearer " + token },
        });
        this.quizQuestions = data;
        this.quizAnswers = {};
        this.activeQuiz = quiz;
        this.timeLeft = (quiz.time_duration || 2) * 60;
        this.tab = "attempt";
        this.submitted = false;
        this.lastScore = 0;
        this.currQuizIndex = 0;
        clearInterval(this.timer);
        this.timer = setInterval(() => {
          if (this.timeLeft > 0) this.timeLeft--;
          else if (!this.submitted) this.submitQuiz();
        }, 1000);
      } catch (e) {
        alert(e.response?.data?.error || "Quiz is not available at this time.");
        return;
      }
    },
    nextQuestion() {
      if (this.currQuizIndex < this.quizQuestions.length - 1)
        this.currQuizIndex++;
    },
    prevQuestion() {
      if (this.currQuizIndex > 0) this.currQuizIndex--;
    },
    gotoQuestion(idx) {
      this.currQuizIndex = idx;
    },
    isCorrect(q, userAnswer) {
      if (!this.submitted || !userAnswer) return false;
      return q.correct_option === userAnswer;
    },
    async submitQuiz() {
      this.submitted = true;
      clearInterval(this.timer);
      const token = localStorage.getItem("token");
      const payload = {
        answers: this.quizQuestions.reduce((obj, q) => {
          obj[q.id] = this.quizAnswers[q.id] || null;
          return obj;
        }, {}),
      };
      try {
        const { data } = await axios.post(
          `${BASE_API}/submit_quiz/${this.activeQuiz.id}`,
          payload,
          {
            headers: { Authorization: "Bearer " + token },
          }
        );
        this.lastScore = data.score;
        await this.fetchStats();
        await this.fetchHistory();
      } catch (e) {
        alert(
          "Quiz submission failed: " + (e.response?.data?.error || e.message)
        );
      }
    },
    stopQuiz() {
      clearInterval(this.timer);
      this.tab = "dashboard";
      this.quizQuestions = [];
      this.quizAnswers = {};
      this.activeQuiz = {};
      this.submitted = false;
      this.currQuizIndex = 0;
    },
    async requestExportHistory() {
      try {
        const token = localStorage.getItem("token");
        const { data } = await axios.post(
          BASE_API + "/export_history",
          {},
          { headers: { Authorization: "Bearer " + token } }
        );
        alert(data.message || "Export started! You'll get an email soon.");
      } catch (e) {
        alert("There was a problem starting the export.");
      }
    },
    async fetchStats() {
      const token = localStorage.getItem("token");
      const { data } = await axios.get(BASE_API + "/stats", {
        headers: { Authorization: "Bearer " + token },
      });
      this.stats = {
        "Quizzes Attempted": data.quizzes_attempted,
        "Total Score": data.total_score,
        "Avg Score": data.avg_score,
      };
      setTimeout(() => this.renderCharts(), 100);
    },
    async fetchHistory() {
      const token = localStorage.getItem("token");
      const { data } = await axios.get(BASE_API + "/my_scores", {
        headers: { Authorization: "Bearer " + token },
      });
      this.history = data;
    },
    viewHistory(entry) {
      this.historyDetail = entry;
      this.showHistoryModal = true;
    },
    doSearch() {
      if (!this.searchInput) {
        this.filteredSubjects = this.subjects;
        this.filteredQuizzes = this.quizList;
        return;
      }
      const term = this.searchInput.trim().toLowerCase();
      this.filteredSubjects = this.subjects.filter(
        (s) =>
          s.name.toLowerCase().includes(term) ||
          (s.description || "").toLowerCase().includes(term)
      );
      let quizMatches = [];
      for (const subj of this.subjects) {
        for (const ch of subj.chapters || []) {
          for (const qz of ch.quizzes || []) {
            if (
              (qz.title || "").toLowerCase().includes(term) ||
              (qz.date_of_quiz || "").toLowerCase().includes(term)
            ) {
              quizMatches.push({ ...qz, chapter_id: ch.id });
            }
          }
        }
      }
      quizMatches = quizMatches.concat(
        (this.quizList || []).filter(
          (q) =>
            (q.title || "").toLowerCase().includes(term) ||
            (q.date_of_quiz || "").toLowerCase().includes(term)
        )
      );
      this.filteredQuizzes = [...new Set(quizMatches)].map((q) => q);
    },
    renderCharts() {
      if (window.__score_chart) window.__score_chart.destroy();
      if (window.__pie_chart) window.__pie_chart.destroy();
      if (window.__topic_chart) window.__topic_chart.destroy();
      if (window.__attempt_chart) window.__attempt_chart.destroy();

      const scores = this.history || [];
      // Score/time bar
      const dates = (scores || []).map((s) => s.timestamp.split(" ")[0]);
      const vals = (scores || []).map((s) => +s.score);
      const ctx1 = document.getElementById("scoreChart");
      if (ctx1) {
        window.__score_chart = new Chart(ctx1, {
          type: "bar",
          data: {
            labels: dates,
            datasets: [
              { label: "Score", data: vals, backgroundColor: "#6366f1" },
            ],
          },
          options: { plugins: { legend: { display: false } } },
        });
      }
      // Pie: correct/other
      const correct = vals.reduce((a, b) => a + b, 0);
      const total = vals.length * 10 || 1;
      const incorrect = total - correct;
      const ctx2 = document.getElementById("pieChart");
      if (ctx2) {
        window.__pie_chart = new Chart(ctx2, {
          type: "doughnut",
          data: {
            labels: ["Correct", "Incorrect"],
            datasets: [
              {
                data: [correct, incorrect > 0 ? incorrect : 0],
                backgroundColor: ["#10b981", "#f87171"],
              },
            ],
          },
        });
      }
      // Topic distribution (mock)
      const topicMap = {};
      for (const s of this.filteredSubjects) {
        for (const ch of s.chapters || []) {
          for (const qz of ch.quizzes || []) {
            topicMap[s.name] = (topicMap[s.name] || 0) + 1;
          }
        }
      }
      const ctx3 = document.getElementById("topicChart");
      if (ctx3 && Object.keys(topicMap).length) {
        window.__topic_chart = new Chart(ctx3, {
          type: "polarArea",
          data: {
            labels: Object.keys(topicMap),
            datasets: [
              {
                label: "Quizzes per Subject",
                data: Object.values(topicMap),
                backgroundColor: [
                  "#3b82f6",
                  "#fbbf24",
                  "#f87171",
                  "#34d399",
                  "#6366f1",
                  "#fb7185",
                ],
              },
            ],
          },
        });
      }
      // Attempts per quiz
      const attemptMap = {};
      for (const h of scores)
        attemptMap[h.quizTitle] = (attemptMap[h.quizTitle] || 0) + 1;
      const ctx4 = document.getElementById("attemptChart");
      if (ctx4 && Object.keys(attemptMap).length) {
        window.__attempt_chart = new Chart(ctx4, {
          type: "bar",
          data: {
            labels: Object.keys(attemptMap),
            datasets: [
              {
                label: "Quiz Attempts",
                data: Object.values(attemptMap),
                backgroundColor: "#4ADE80",
              },
            ],
          },
          options: { indexAxis: "y", plugins: { legend: { display: false } } },
        });
      }
    },
  },
};
</script>

<style scoped>
.user-dashboard {
  background-color: #f7f9fb;
  color: #212529;
  min-height: 100vh;
  font-family: "Inter", sans-serif;
}
.bg-teal {
  background-color: #4a90e2 !important;
}
.navbar-nav .nav-link.active {
  font-weight: bold;
  color: #fff !important;
  border-bottom: 2px solid #fff;
}
.quiz-card {
  background: #ffffff;
  border-radius: 14px;
  box-shadow: 0 4px 14px rgb(0 0 0 / 0.08);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.quiz-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgb(0 0 0 / 0.12);
}
.profile-card {
  background: linear-gradient(135deg, #6b7dfa, #b77cff);
  color: rgb(3, 3, 3);
  border-radius: 18px;
  box-shadow: 0 6px 24px rgba(107, 125, 250, 0.5);
}
.profile-avatar {
  width: 80px;
  height: 80px;
  background: rgba(255 255 255 / 0.9);
  border-radius: 50%;
  margin: 0 auto 1rem auto;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2.5rem;
  font-weight: 700;
  color: #4a5ae9;
  user-select: none;
}
.avatar-initials {
  user-select: none;
}
button.btn-primary {
  font-weight: 600;
}
.badge {
  font-weight: 600;
}
.circle-nav {
  margin-bottom: 10px;
}
.circle-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 30px;
  height: 30px;
  margin: 0 4px 4px 0;
  border-radius: 50%;
  border: 2px solid #6366f1;
  color: #6366f1;
  font-weight: bold;
  background: #f3f4f6;
  cursor: pointer;
  transition: 0.15s;
  user-select: none;
}
.circle-num.active {
  background: #6366f1;
  color: #fff;
  border-color: #6366f1;
  box-shadow: 0 0 2px #6366f1b2;
}
.circle-num.answered {
  border-color: #10b981;
  color: #10b981;
  background: #e0faef;
}
.circle-num.correct {
  border-color: #10b981;
  background: #10b981;
  color: #fff;
}

.quiz-attempt-area {
  animation: quizfade 0.18s;
}
@keyframes quizfade {
  from {
    opacity: 0;
    transform: scale(0.97);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.17);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1100;
}

.modal-content {
  background: white;
  border-radius: 13px;
  padding: 22px 28px;
  box-shadow: 0 5px 45px #0005;
  min-width: 300px;
  max-width: 95vw;
}

.table-responsive {
  overflow-x: auto;
}

.badge {
  font-weight: 600;
}

button.btn-secondary {
  font-weight: 500;
}

/* Accessibility & focus outlines for interactive elements */
button:focus,
input:focus,
select:focus {
  outline: 2px solid #4a90e2;
  outline-offset: 2px;
}

@media (max-width: 768px) {
  .profile-card {
    margin-bottom: 2rem;
  }
  .quiz-card {
    width: 100%;
  }
}
.card {
  background: #f8f9fa;
}
.form-control {
  background: #f8f9fa;
}
h1,h2,h3,h4,h5,h6 {
  color: #212529;
}

</style>
