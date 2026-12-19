<template>
  <div class="admin-dashboard d-flex">
    <!-- Sidebar Navigation -->
    <nav class="sidebar bg-primary text-white d-flex flex-column pt-4 px-3">
      <h3 class="sidebar-title mb-4">QuizMaster</h3>
      <div class="logo-icon">
        <h3><i class="fas fa-graduation-cap"></i></h3>
      </div>
      <h4 class="text-center mb-4">
        <i class="fas fa-user-shield me-2"></i> Welcome Admin !
      </h4>
      <ul class="nav flex-column gap-3">
        <li>
          <a
            href="#"
            :class="['nav-link', { active: view === 'dashboard' }]"
            @click.prevent="
              view = 'dashboard';
              fetchSubjects();
            "
          >
            <i class="fas fa-book me-2"></i> Subjects
          </a>
        </li>
        <li>
          <a
            href="#"
            :class="['nav-link', { active: view === 'quiz' }]"
            @click.prevent="
              view = 'quiz';
              fetchAllQuizzes();
            "
          >
            <i class="fas fa-list-alt me-2"></i> Quizzes
          </a>
        </li>
        <li>
          <a
            href="#"
            :class="['nav-link', { active: view === 'users' }]"
            @click.prevent="
              view = 'users';
              fetchUsers();
            "
          >
            <i class="fas fa-users me-2"></i> Users
          </a>
        </li>
        <li>
          <a
            href="#"
            :class="['nav-link', { active: view === 'summary' }]"
            @click.prevent="
              view = 'summary';
              fetchSummary();
            "
          >
            <i class="fas fa-chart-pie me-2"></i> Summary
          </a>
        </li>
        <li class="mt-auto">
          <button
            class="btn btn-outline-light w-100"
            @click="logout"
            aria-label="Logout"
          >
            <i class="fas fa-sign-out-alt me-1"></i> Logout
          </button>
        </li>
      </ul>
    </nav>

    <!-- Main content -->
    <div class="main-content flex-grow-1 p-4">
      <!-- Top search bar -->
      <form
        class="d-flex mb-3"
        @submit.prevent="performSearch"
        role="search"
        aria-label="Admin Search"
      >
        <input
          class="form-control me-2"
          v-model="searchQuery"
          placeholder="Search users, subjects, quizzes..."
          :disabled="searching"
          aria-label="Search users, subjects, quizzes"
        />
        <button class="btn btn-primary" type="submit" :disabled="searching">
          Search
        </button>
      </form>

      <!-- Search results overlay -->
      <div
        v-if="searchResults"
        class="search-results-overlay"
        role="dialog"
        aria-modal="true"
      >
        <div class="modal-content search-modal-content">
          <h4>Search Results</h4>

          <!-- USERS -->
          <section>
            <h5>Users</h5>
            <table class="table table-bordered table-sm align-middle">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Username</th>
                  <th>Full Name</th>
                  <th>Qualification</th>
                  <th>DOB</th>
                  <th>Role</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="u in searchResults.users" :key="u.id">
                  <td>{{ u.id }}</td>
                  <td>{{ u.username }}</td>
                  <td>{{ u.full_name }}</td>
                  <td>{{ u.qualification }}</td>
                  <td>{{ u.dob }}</td>
                  <td>{{ u.role }}</td>
                  <td>
                    <button
                      class="btn btn-sm btn-warning me-1"
                      @click="openUserEdit(u)"
                    >
                      Edit
                    </button>
                    <button
                      class="btn btn-sm btn-danger"
                      @click="deleteUser(u)"
                    >
                      Delete
                    </button>
                  </td>
                </tr>
                <tr v-if="!searchResults.users.length">
                  <td colspan="7" class="text-muted text-center">
                    No users found.
                  </td>
                </tr>
              </tbody>
            </table>
          </section>

          <!-- SUBJECTS -->
          <section class="mt-4">
            <h5>Subjects</h5>
            <div v-if="searchResults.subjects.length">
              <div
                v-for="subject in searchResults.subjects"
                :key="subject.id"
                class="card p-3 mb-2"
              >
                <div class="d-flex justify-content-between align-items-center">
                  <div>
                    <b>{{ subject.name }}</b> — {{ subject.description }}
                  </div>
                  <span>
                    <button
                      class="btn btn-sm btn-warning me-1"
                      @click="openSubjectModal(subject)"
                    >
                      Edit
                    </button>
                    <button
                      class="btn btn-sm btn-danger"
                      @click="deleteSubject(subject)"
                    >
                      Delete
                    </button>
                  </span>
                </div>

                <div
                  v-if="subject.chapters && subject.chapters.length"
                  class="mt-2 ms-1"
                >
                  <strong>Chapters:</strong>
                  <ul>
                    <li v-for="chapter in subject.chapters" :key="chapter.id">
                      <div class="d-flex align-items-center">
                        <b>{{ chapter.name }}</b> —
                        <span>{{ chapter.description }}</span>
                        <button
                          class="btn btn-sm btn-warning ms-2 me-1"
                          @click="openChapterModal(chapter, subject.id)"
                        >
                          Edit
                        </button>
                        <button
                          class="btn btn-sm btn-danger"
                          @click="deleteChapter(chapter)"
                        >
                          Delete
                        </button>
                      </div>
                      <div
                        v-if="chapter.quizzes && chapter.quizzes.length"
                        class="ms-3"
                      >
                        <strong>Quizzes:</strong>
                        <ul>
                          <li v-for="quiz in chapter.quizzes" :key="quiz.id">
                            <span
                              @click="openQuizInfoModal(quiz)"
                              style="cursor: pointer"
                              ><b>{{ quiz.title }}</b></span
                            >
                            <span>
                              ({{ quiz.date_of_quiz }},
                              {{ renderDuration(quiz.time_duration) }})</span
                            >
                            <button
                              class="btn btn-sm btn-warning ms-1 me-1"
                              @click="openQuizModal(quiz)"
                            >
                              Edit
                            </button>
                            <button
                              class="btn btn-sm btn-danger"
                              @click="deleteQuiz(quiz)"
                            >
                              Delete
                            </button>
                          </li>
                        </ul>
                      </div>
                    </li>
                  </ul>
                </div>
              </div>
            </div>
            <div v-else class="text-muted">No subjects found.</div>
          </section>

          <!-- QUIZZES -->
          <section class="mt-4">
            <h5>Quizzes</h5>
            <div v-if="searchResults.quizzes.length">
              <div
                v-for="quiz in searchResults.quizzes"
                :key="quiz.id"
                class="card p-3 mb-2"
              >
                <div class="d-flex justify-content-between align-items-center">
                  <div>
                    <b>{{ quiz.title }}</b>
                    <span class="ms-2 text-muted">
                      <i
                        >({{ quiz.date_of_quiz }},
                        {{ renderDuration(quiz.time_duration) }})</i
                      >
                    </span>
                  </div>
                  <span>
                    <button
                      class="btn btn-sm btn-warning me-1"
                      @click="openQuizModal(quiz)"
                    >
                      Edit
                    </button>
                    <button
                      class="btn btn-sm btn-danger"
                      @click="deleteQuiz(quiz)"
                    >
                      Delete
                    </button>
                  </span>
                </div>
                <div class="ms-1">
                  <div><b>Subject:</b> {{ quiz.subject_name }}</div>
                  <div><b>Chapter:</b> {{ quiz.chapter_name }}</div>
                  <div
                    v-if="quiz.questions && quiz.questions.length"
                    class="mt-1"
                  >
                    <b>Questions:</b>
                    <ul>
                      <li
                        v-for="question in quiz.questions"
                        :key="question.id"
                        class="d-flex justify-content-between align-items-center"
                      >
                        <span>{{ question.text }}</span>
                        <span>
                          <button
                            class="btn btn-sm btn-warning me-1"
                            @click="openQuestionModal(quiz, question)"
                          >
                            Edit
                          </button>
                          <button
                            class="btn btn-sm btn-danger"
                            @click="deleteQuestion(question, quiz)"
                          >
                            Delete
                          </button>
                        </span>
                      </li>
                    </ul>
                  </div>
                  <div v-else class="text-muted">
                    No questions found for this quiz.
                  </div>
                </div>
              </div>
            </div>
            <div v-else class="text-muted">No quizzes found.</div>
          </section>

          <div class="text-end mt-4">
            <button class="btn btn-secondary" @click="closeSearch">
              Close
            </button>
          </div>
        </div>
      </div>

      <!-- Dashboard views -->

      <!-- SUBJECTS & CHAPTERS VIEW -->
      <section v-if="!searchResults && view === 'dashboard'">
        <div class="d-flex justify-content-between align-items-end mb-3">
          <h4>Subjects & Chapters</h4>
          <button class="btn btn-success" @click="openSubjectModal()">
            + New Subject
          </button>
        </div>
        <div v-if="subjects.length" class="subject-cards">
          <div
            class="subject-card"
            v-for="subject in subjects"
            :key="subject.id"
          >
            <div class="d-flex justify-content-between align-items-center mb-2">
              <span class="fw-bold">{{ subject.name }}</span>
              <div>
                <button
                  class="btn btn-sm btn-warning me-1"
                  @click="openSubjectModal(subject)"
                >
                  Edit
                </button>
                <button
                  class="btn btn-sm btn-danger"
                  @click="deleteSubject(subject)"
                >
                  Delete
                </button>
              </div>
            </div>
            <div class="mb-2 text-secondary small">
              {{ subject.description }}
            </div>
            <table class="table table-bordered table-sm chapter-table mb-2">
              <thead>
                <tr>
                  <th>Chapter</th>
                  <th>Description</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="chapter in subject.chapters" :key="chapter.id">
                  <td>{{ chapter.name }}</td>
                  <td>{{ chapter.description }}</td>
                  <td>
                    <button
                      class="btn btn-sm btn-warning me-1"
                      @click="openChapterModal(chapter, subject.id)"
                    >
                      Edit
                    </button>
                    <button
                      class="btn btn-sm btn-danger"
                      @click="deleteChapter(chapter)"
                    >
                      Delete
                    </button>
                  </td>
                </tr>
                <tr v-if="!subject.chapters.length">
                  <td colspan="3" class="text-center text-muted">
                    No chapters yet
                  </td>
                </tr>
              </tbody>
            </table>
            <button
              class="btn btn-primary btn-sm w-100"
              @click="openChapterModal(null, subject.id)"
            >
              + Add Chapter
            </button>
          </div>
        </div>
        <div v-else class="text-muted mt-4">No subjects found.</div>
      </section>

      <!-- QUIZ MANAGEMENT VIEW -->
      <section v-if="!searchResults && view === 'quiz'">
        <div class="d-flex justify-content-between align-items-center mb-2">
          <h4>Quiz Management</h4>
          <button class="btn btn-success" @click="openQuizModal()">
            + New Quiz
          </button>
        </div>
        <div v-if="quizzes.length" class="quiz-card-grid" role="list">
          <div
            class="quiz-card"
            v-for="quiz in quizzes"
            :key="quiz.id"
            role="listitem"
          >
            <div class="quiz-card-header d-flex align-items-center">
              <span
                class="quiz-title"
                @click="openQuizInfoModal(quiz)"
                style="cursor: pointer"
                >{{ quiz.title }}</span
              >
              <button
                class="btn btn-sm btn-outline-info ms-auto"
                @click="openQuizInfoModal(quiz)"
              >
                i
              </button>
            </div>
            <div
              class="quiz-info-hover-pop"
              v-if="quiz === hoveredQuiz"
              @mouseleave="hoveredQuiz = null"
            >
              <div><b>Subject:</b> {{ quiz.subject_name }}</div>
              <div><b>Chapter:</b> {{ quiz.chapter_name }}</div>
              <div><b>Date:</b> {{ quiz.date_of_quiz }}</div>
              <div>
                <b>Duration:</b> {{ renderDuration(quiz.time_duration) }}
              </div>
            </div>
            <div class="question-table-container mt-2">
              <table class="table table-bordered table-sm">
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Question</th>
                    <th style="width: 120px">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="(q, i) in quiz.questions" :key="q.id">
                    <td>{{ i + 1 }}</td>
                    <td>{{ q.text }}</td>
                    <td>
                      <button
                        class="btn btn-sm btn-warning me-1"
                        @click="openQuestionModal(quiz, q)"
                      >
                        Edit
                      </button>
                      <button
                        class="btn btn-sm btn-danger"
                        @click="deleteQuestion(q, quiz)"
                      >
                        Delete
                      </button>
                    </td>
                  </tr>
                  <tr v-if="!quiz.questions.length">
                    <td colspan="3" class="text-center text-muted">
                      No questions yet
                    </td>
                  </tr>
                </tbody>
              </table>
              <button
                class="btn btn-primary btn-sm w-100"
                @click="openQuestionModal(quiz, null)"
              >
                + Add Question
              </button>
            </div>
          </div>
        </div>
        <div v-else class="text-muted py-5">
          No quizzes available. Click "+ New Quiz" to add one.
        </div>
      </section>

      <!-- USERS VIEW -->
      <section v-if="!searchResults && view === 'users'">
        <button
          class="btn btn-outline-success mb-3"
          @click="requestExportAllUserStats"
        >
          Export All User Performance (CSV)
        </button>
        <h4 class="mb-2">All Users</h4>
        <div class="table-responsive">
          <table class="table table-bordered table-sm">
            <thead>
              <tr>
                <th>ID</th>
                <th>Username</th>
                <th>Full Name</th>
                <th>Qualification</th>
                <th>DOB</th>
                <th>Role</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="u in users" :key="u.id">
                <td>{{ u.id }}</td>
                <td>{{ u.username }}</td>
                <td>{{ u.full_name }}</td>
                <td>{{ u.qualification }}</td>
                <td>{{ u.dob }}</td>
                <td>{{ u.role }}</td>
                <td>
                  <button
                    class="btn btn-sm btn-warning me-1"
                    @click="openUserEdit(u)"
                  >
                    Edit
                  </button>
                  <button class="btn btn-sm btn-danger" @click="deleteUser(u)">
                    Delete
                  </button>
                </td>
              </tr>
              <tr v-if="!users.length">
                <td colspan="7" class="text-center text-muted">
                  No users found
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- SUMMARY VIEW -->
      <section v-if="!searchResults && view === 'summary'">
        <h4>Summary</h4>
        <div class="row mt-2">
          <div class="col-md-3" v-for="(v, k) in summary" :key="k">
            <div class="card p-3 text-center shadow-sm rounded">
              <b>{{ summaryLabels[k] }}</b>
              <div class="fs-4 mt-2">{{ v }}</div>
            </div>
          </div>
        </div>
      </section>
<!-- MODALS (Subject, Chapter, Quiz, Question, Quiz Info) -->
      <div
        v-if="showSubjectModal"
        class="modal"
        @click.self="closeSubjectModal"
        role="dialog"
        aria-modal="true"
      >
        <div class="modal-content" style="width: 350px" role="document">
          <h4>{{ editSubject ? "Edit" : "New" }} Subject</h4>
          <input
            v-model="subjectForm.name"
            placeholder="Subject Name"
            class="form-control mb-2"
          />
          <textarea
            v-model="subjectForm.description"
            placeholder="Description"
            class="form-control mb-2"
          ></textarea>
          <div class="text-end">
            <button class="btn btn-success me-1" @click="saveSubject">
              Save
            </button>
            <button class="btn btn-secondary" @click="closeSubjectModal">
              Cancel
            </button>
          </div>
        </div>
      </div>

      <div
        v-if="showChapterModal"
        class="modal"
        @click.self="closeChapterModal"
        role="dialog"
        aria-modal="true"
      >
        <div class="modal-content" style="width: 350px" role="document">
          <h4>{{ editChapter ? "Edit" : "New" }} Chapter</h4>
          <input
            v-model="chapterForm.name"
            placeholder="Chapter Name"
            class="form-control mb-2"
          />
          <textarea
            v-model="chapterForm.description"
            placeholder="Description"
            class="form-control mb-2"
          ></textarea>
          <div class="text-end">
            <button class="btn btn-success me-1" @click="saveChapter">
              Save
            </button>
            <button class="btn btn-secondary" @click="closeChapterModal">
              Cancel
            </button>
          </div>
        </div>
      </div>

      <div
        v-if="showQuizModal"
        class="modal"
        @click.self="closeQuizModal"
        role="dialog"
        aria-modal="true"
      >
        <div class="modal-content" style="width: 360px" role="document">
          <h4>{{ editQuiz ? "Edit Quiz" : "New Quiz" }}</h4>
          <input
            v-model="quizForm.title"
            class="form-control mb-2"
            placeholder="Quiz Title"
          />
          <select
            v-model="quizForm.subject_id"
            class="form-select mb-2"
            @change="updateChapterOptions(quizForm.subject_id)"
          >
            <option value="">-- Select Subject --</option>
            <option v-for="s in subjects" :key="s.id" :value="s.id">
              {{ s.name }}
            </option>
          </select>
          <select v-model="quizForm.chapter_id" class="form-select mb-2">
            <option value="">-- Select Chapter --</option>
            <option v-for="c in chapterOptions" :key="c.id" :value="c.id">
              {{ c.name }}
            </option>
          </select>
          <input
            v-model="quizForm.date_of_quiz"
            type="datetime-local"
            class="form-control mb-2"
            placeholder="Set Start Date & Time"
          />
          <input
            v-model.number="quizForm.time_duration"
            type="number"
            min="1"
            class="form-control mb-2"
            placeholder="Duration (minutes)"
          />
          <div class="text-end">
            <button class="btn btn-success" @click="saveQuiz">Save</button>
            <button class="btn btn-secondary" @click="closeQuizModal">
              Cancel
            </button>
          </div>
        </div>
      </div>

      <div
        v-if="showQuizInfoModal"
        class="modal"
        @click.self="closeQuizInfoModal"
        role="dialog"
        aria-modal="true"
      >
        <div class="modal-content" style="width: 390px" role="document">
          <h4>{{ infoQuiz?.title }}</h4>
          <div><b>Subject:</b> {{ infoQuiz?.subject_name }}</div>
          <div><b>Chapter:</b> {{ infoQuiz?.chapter_name }}</div>
          <div><b>Date:</b> {{ infoQuiz?.date_of_quiz }}</div>
          <div>
            <b>Duration:</b> {{ renderDuration(infoQuiz?.time_duration) }}
          </div>
          <div class="mt-3 d-flex justify-content-end gap-2">
            <button class="btn btn-warning" @click="openQuizModal(infoQuiz)">
              Edit
            </button>
            <button class="btn btn-danger" @click="deleteQuiz(infoQuiz)">
              Delete
            </button>
            <button class="btn btn-secondary" @click="closeQuizInfoModal">
              Close
            </button>
          </div>
        </div>
      </div>

      <div
        v-if="showQuestionModal"
        class="modal"
        @click.self="closeQuestionModal"
        role="dialog"
        aria-modal="true"
      >
        <div class="modal-content" style="width: 420px" role="document">
          <h5>
            {{ editQuestionMode ? "Edit" : "Add" }} Question for "{{
              selectedQuiz?.title
            }}"
          </h5>
          <input
            v-model="questionForm.text"
            class="form-control mb-2"
            placeholder="Question Title"
          />
          <input
            v-model="questionForm.option_a"
            class="form-control mb-1"
            placeholder="Option A"
          />
          <input
            v-model="questionForm.option_b"
            class="form-control mb-1"
            placeholder="Option B"
          />
          <input
            v-model="questionForm.option_c"
            class="form-control mb-1"
            placeholder="Option C"
          />
          <input
            v-model="questionForm.option_d"
            class="form-control mb-1"
            placeholder="Option D"
          />
          <select
            v-model="questionForm.correct_option"
            class="form-select mb-2"
          >
            <option disabled value="">Select Correct Option</option>
            <option value="A">Option A</option>
            <option value="B">Option B</option>
            <option value="C">Option C</option>
            <option value="D">Option D</option>
          </select>
          <div class="text-end">
            <button class="btn btn-success me-2" @click="saveQuestion">
              {{ editQuestionMode ? "Update" : "Add" }}
            </button>
            <button class="btn btn-secondary" @click="closeQuestionModal">
              Cancel
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
/*eslint-disable*/
import axios from "axios";
const api = "http://localhost:5000/api/admin";

export default {
  data() {
    return {
      view: "dashboard",
      searchQuery: "",
      searchResults: null,
      searching: false,

      subjects: [],
      showSubjectModal: false,
      editSubject: false,
      subjectForm: { id: null, name: "", description: "" },

      showChapterModal: false,
      editChapter: false,
      chapterForm: { id: null, name: "", description: "", subject_id: null },

      quizzes: [],
      showQuizModal: false,
      editQuiz: false,
      quizForm: {
        id: null,
        title: "",
        subject_id: "",
        chapter_id: "",
        date_of_quiz: "",
        time_duration: 0,
      },
      chapterOptions: [],
      showQuizInfoModal: false,
      infoQuiz: null,
      hoveredQuiz: null,

      showQuestionModal: false,
      editQuestionMode: false,
      selectedQuiz: null,
      questionForm: {
        id: null,
        text: "",
        option_a: "",
        option_b: "",
        option_c: "",
        option_d: "",
        correct_option: "",
      },

      users: [],
      summary: {},
      summaryLabels: {
        total_users: "Users",
        total_subjects: "Subjects",
        total_quizzes: "Quizzes",
        total_attempts: "Quiz Attempts",
      },
    };
  },

  mounted() {
    this.fetchSubjects();
  },

  methods: {
    async fetchSubjects() {
      try {
        const { data } = await axios.get(`${api}/subjects/with-chapters`);
        this.subjects = data.subjects || [];
      } catch (e) {
        alert(
          "Failed to fetch subjects. " + (e.response?.data?.error || e.message)
        );
        this.subjects = [];
      }
    },

    async fetchAllQuizzes() {
      try {
        const { data } = await axios.get(`${api}/subjects/with-chapters`);
        this.subjects = data.subjects || [];
        let allQuizzes = [];
        for (const subj of this.subjects) {
          for (const chapter of subj.chapters) {
            for (const quiz of chapter.quizzes || []) {
              allQuizzes.push({
                ...quiz,
                subject_name: subj.name,
                chapter_name: chapter.name,
                chapter_id: chapter.id,
                subject_id: subj.id,
                questions: [],
              });
            }
          }
        }
        // Fetch questions for each quiz
        const promises = allQuizzes.map(async (quiz) => {
          try {
            const { data } = await axios.get(
              `${api}/quiz/${quiz.id}/questions`
            );
            quiz.questions = data || [];
          } catch {
            quiz.questions = [];
          }
        });
        await Promise.all(promises);
        this.quizzes = allQuizzes;
      } catch (e) {
        alert(
          "Failed to fetch quizzes: " + (e.response?.data?.error || e.message)
        );
        this.quizzes = [];
      }
    },

    async fetchUsers() {
      try {
        const { data } = await axios.get(`${api}/users`);
        this.users = data;
      } catch (e) {
        alert(
          "Failed to fetch users. " + (e.response?.data?.error || e.message)
        );
        this.users = [];
      }
    },

    async fetchSummary() {
      try {
        const { data } = await axios.get(`${api}/summary`);
        this.summary = data;
      } catch (e) {
        alert(
          "Failed to load summary. " + (e.response?.data?.error || e.message)
        );
        this.summary = {};
      }
    },

    openUserEdit(user) {
      alert(`Edit user functionality to implement for ${user.username}`);
    },

    async deleteUser(user) {
      if (!confirm(`Delete user ${user.username}?`)) return;
      try {
        await axios.delete(`${api}/users/${user.id}`);
        this.fetchUsers();
      } catch (e) {
        alert(
          "Failed to delete user: " + (e.response?.data?.error || e.message)
        );
      }
    },

    openSubjectModal(subject = null) {
      this.editSubject = !!subject;
      this.subjectForm = subject
        ? { ...subject }
        : { id: null, name: "", description: "" };
      this.showSubjectModal = true;
    },

    closeSubjectModal() {
      this.showSubjectModal = false;
      this.subjectForm = { id: null, name: "", description: "" };
    },

    async saveSubject() {
      if (!this.subjectForm.name.trim()) return alert("Name is required.");
      try {
        if (this.editSubject) {
          await axios.put(
            `${api}/subjects/${this.subjectForm.id}`,
            this.subjectForm
          );
        } else {
          await axios.post(`${api}/subjects`, this.subjectForm);
        }
        this.closeSubjectModal();
        this.fetchSubjects();
      } catch (e) {
        alert(
          "Failed to create/update subject. " +
            (e.response?.data?.error || e.message)
        );
      }
    },

    async deleteSubject(subject) {
      if (!confirm(`Delete subject "${subject.name}"?`)) return;
      try {
        await axios.delete(`${api}/subjects/${subject.id}`);
        this.fetchSubjects();
      } catch (e) {
        alert(
          "Failed to delete subject. " + (e.response?.data?.error || e.message)
        );
      }
    },

    openChapterModal(chapter = null, subject_id = null) {
      this.editChapter = !!chapter;
      this.chapterForm = chapter
        ? { ...chapter }
        : { id: null, name: "", description: "", subject_id };
      this.showChapterModal = true;
    },

    closeChapterModal() {
      this.showChapterModal = false;
      this.chapterForm = {
        id: null,
        name: "",
        description: "",
        subject_id: null,
      };
    },

    async saveChapter() {
      if (!this.chapterForm.name.trim() || !this.chapterForm.subject_id)
        return alert("Chapter name and subject required.");
      try {
        if (this.editChapter) {
          await axios.put(
            `${api}/chapters/${this.chapterForm.id}`,
            this.chapterForm
          );
        } else {
          await axios.post(`${api}/chapters`, this.chapterForm);
        }
        this.closeChapterModal();
        this.fetchSubjects();
      } catch (e) {
        alert(
          "Failed to create/update chapter. " +
            (e.response?.data?.error || e.message)
        );
      }
    },

    async deleteChapter(chapter) {
      if (!confirm(`Delete chapter "${chapter.name}"?`)) return;
      try {
        await axios.delete(`${api}/chapters/${chapter.id}`);
        this.fetchSubjects();
      } catch (e) {
        alert(
          "Failed to delete chapter. " + (e.response?.data?.error || e.message)
        );
      }
    },

    openQuizModal(quiz = null) {
      this.editQuiz = !!quiz;
      this.updateChapterOptions(quiz?.subject_id || this.subjects[0]?.id || "");
      this.quizForm = quiz
        ? { ...quiz }
        : {
            id: null,
            title: "",
            subject_id: "",
            chapter_id: "",
            date_of_quiz: "",
            time_duration: 0,
          };
      this.showQuizModal = true;
    },

    closeQuizModal() {
      this.showQuizModal = false;
      this.quizForm = {
        id: null,
        title: "",
        subject_id: "",
        chapter_id: "",
        date_of_quiz: "",
        time_duration: 0,
      };
    },

    async saveQuiz() {
      const q = this.quizForm;
      if (
        !q.title ||
        !q.subject_id ||
        !q.chapter_id ||
        !q.date_of_quiz ||
        !q.time_duration
      ) {
        return alert("Please fill all quiz fields!");
      }
      try {
        if (this.editQuiz) {
          await axios.put(`${api}/quizzes/${q.id}`, {
            ...q,
            subject_id: undefined,
          });
        } else {
          await axios.post(`${api}/quizzes`, { ...q, subject_id: undefined });
        }
        this.closeQuizModal();
        await this.fetchAllQuizzes();
      } catch (e) {
        alert("Failed to save quiz. " + (e.response?.data?.error || e.message));
      }
    },

    async deleteQuiz(quiz) {
      if (!confirm(`Delete quiz "${quiz.title}"?`)) return;
      try {
        await axios.delete(`${api}/quizzes/${quiz.id}`);
        await this.fetchAllQuizzes();
      } catch (e) {
        alert(
          "Failed to delete quiz. " + (e.response?.data?.error || e.message)
        );
      }
      this.closeQuizInfoModal();
    },

    updateChapterOptions(subject_id) {
      if (!subject_id) {
        this.chapterOptions = [];
        return;
      }
      const subj = this.subjects.find((s) => s.id == subject_id);
      this.chapterOptions = subj?.chapters || [];
      if (!this.chapterOptions.find((c) => c.id == this.quizForm.chapter_id)) {
        this.quizForm.chapter_id = this.chapterOptions[0]?.id || "";
      }
    },

    showQuizInfo(quiz) {
      this.hoveredQuiz = quiz;
    },

    openQuizInfoModal(quiz) {
      this.infoQuiz = quiz;
      this.showQuizInfoModal = true;
    },

    closeQuizInfoModal() {
      this.infoQuiz = null;
      this.showQuizInfoModal = false;
    },

    openQuestionModal(quiz, question = null) {
      this.selectedQuiz = quiz;
      this.editQuestionMode = !!question;
      this.questionForm = question
        ? { ...question }
        : {
            id: null,
            text: "",
            option_a: "",
            option_b: "",
            option_c: "",
            option_d: "",
            correct_option: "",
          };
      this.showQuestionModal = true;
    },

    closeQuestionModal() {
      this.selectedQuiz = null;
      this.showQuestionModal = false;
    },

    async saveQuestion() {
      const q = this.questionForm,
        quiz = this.selectedQuiz;
      if (
        !q.text ||
        !q.option_a ||
        !q.option_b ||
        !q.option_c ||
        !q.option_d ||
        !q.correct_option
      )
        return alert("All question fields are required!");

      try {
        if (this.editQuestionMode) {
          await axios.put(`${api}/questions/${q.id}`, {
            ...q,
            quiz_id: quiz.id,
            chapter_id: quiz.chapter_id,
          });
        } else {
          await axios.post(`${api}/questions`, {
            ...q,
            quiz_id: quiz.id,
            chapter_id: quiz.chapter_id,
          });
        }
        this.closeQuestionModal();
        await this.fetchAllQuizzes();
      } catch (e) {
        alert(
          "Failed to save question. " + (e.response?.data?.error || e.message)
        );
      }
    },

    async deleteQuestion(question, quiz) {
      if (!confirm("Delete this question?")) return;
      try {
        await axios.delete(`${api}/questions/${question.id}`);
        await this.fetchAllQuizzes();
      } catch (e) {
        alert(
          "Failed to delete question. " + (e.response?.data?.error || e.message)
        );
      }
    },

    async performSearch() {
      if (!this.searchQuery.trim()) return;
      this.searching = true;
      try {
        const { data } = await axios.get(
          `${api}/search?q=${encodeURIComponent(this.searchQuery.trim())}`
        );
        // Fetch full details if needed
        // Subjects
        const subjPromises = (data.subjects || []).map(async (subj) => {
          let found = this.subjects.find((s) => s.id === subj.id);
          return found || subj;
        });
        // Quizzes
        const quizPromises = (data.quizzes || []).map(async (quiz) => {
          let found = null;
          if (this.quizzes && this.quizzes.length) {
            found = this.quizzes.find((qz) => qz.id === quiz.id);
          }
          if (!found) {
            try {
              const { data: questions } = await axios.get(
                `${api}/quiz/${quiz.id}/questions`
              );
              quiz.questions = questions || [];
            } catch {
              quiz.questions = [];
            }
          } else {
            quiz = { ...found };
          }
          if (!quiz.subject_name || !quiz.chapter_name) {
            outer: for (const s of this.subjects) {
              for (const c of s.chapters) {
                if (c.quizzes && c.quizzes.find((qz) => qz.id === quiz.id)) {
                  quiz.subject_name = s.name;
                  quiz.chapter_name = c.name;
                  break outer;
                }
              }
            }
          }
          return quiz;
        });

        let subjectsFull = await Promise.all(subjPromises);
        let quizzesFull = await Promise.all(quizPromises);

        this.searchResults = {
          users: data.users || [],
          subjects: subjectsFull,
          quizzes: quizzesFull,
        };
      } catch (e) {
        alert("Search failed. " + (e.response?.data?.error || e.message));
        this.searchResults = null;
      }
      this.searching = false;
    },

    closeSearch() {
      this.searchResults = null;
      this.searchQuery = "";
    },

    renderDuration(min) {
      if (!min) return "";
      const h = Math.floor(min / 60),
        m = min % 60;
      return (h ? h + "h " : "") + m + "m";
    },

    async requestExportAllUserStats() {
      try {
        const token = localStorage.getItem("token");
        const { data } = await axios.post(
          "http://localhost:5000/api/admin/export_user_stats",
          {},
          { headers: { Authorization: "Bearer " + token } }
        );
        alert(
          data.message || "Admin export started. You'll get an email soon."
        );
      } catch (e) {
        alert("There was a problem starting the admin export.");
      }
    },

    logout() {
      localStorage.clear();
      this.$router.push("/login");
    },
  },
};
</script>

<style scoped>
.admin-dashboard {
  height: 100vh;
  background-color: #fafafa;
  font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
}
.sidebar {
  width: 240px;
  min-width: 240px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #4f46e5;
}
.sidebar-title {
  font-weight: 700;
  font-size: 1.5rem;
  color: white;
  padding-left: 1rem;
}
.sidebar .nav-link {
  color: white;
  font-weight: 600;
  padding: 0.75rem 1rem;
  border-radius: 6px;
  display: flex;
  align-items: center;
  text-decoration: none;
}
.sidebar .nav-link i {
  width: 1.4rem;
  text-align: center;
}
.sidebar .nav-link:hover,
.sidebar .nav-link.active {
  background-color: rgba(255 255 255 / 0.2);
  text-decoration: none;
  color: white;
}
.main-content {
  overflow-y: auto;
  background: #fff;
  min-height: 100vh;
  padding-bottom: 40px;
}
.subject-cards {
  display: flex;
  flex-wrap: wrap;
  gap: 18px;
}
.subject-card {
  background: white;
  padding: 18px;
  border-radius: 12px;
  min-width: 315px;
  max-width: 420px;
  box-shadow: 0 0 6px #0001;
  margin-bottom: 10px;
}
.chapter-table th,
.chapter-table td {
  font-size: 14px;
  padding: 6px;
}
.quiz-card-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
}
.quiz-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 1px 10px #0002;
  width: 360px;
  min-width: 260px;
  padding: 18px 16px 8px 16px;
  margin-bottom: 20px;
  position: relative;
}
.quiz-card-header {
  font-size: 1.17rem;
  margin-bottom: 3px;
}
.quiz-title {
  font-weight: bold;
}
.quiz-info-hover-pop {
  background: #e4f3ff;
  position: absolute;
  top: 8px;
  left: 60px;
  z-index: 120;
  border-radius: 8px;
  box-shadow: 0 2px 16px #0001;
  padding: 8px 18px 8px 12px;
  font-size: 14px;
  min-width: 190px;
  max-width: 270px;
}
.question-table-container {
  min-height: 90px;
}
.modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: rgba(0, 0, 0, 0.38);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}
.modal-content {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 2px 40px #0003;
}
.table-responsive {
  overflow-x: auto;
}
.search-results-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: #fffdfd;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 3000;
  padding: 3rem 1rem;
}
.search-modal-content {
  background: white;
  border-radius: 16px;
  max-width: 900px;
  max-height: 94vh;
  overflow-y: auto;
  padding: 28px 32px;
  /* box-shadow: 0 2px 44px #0002; */
  width: 98vw;
}
button.btn-sm {
  border-radius: 6px;
}
button.btn-primary {
  font-weight: 600;
}
.card {
  background: #f8f9fa;
}
.form-control {
  background: #f8f9fa;
  color : black;
}
h1, h2, h3, h4, h5, h6 {
    margin: 0;
    font-weight: var(--font-weight-semibold);
    line-height: var(--line-height-tight);
    color: black;
    letter-spacing: var(--letter-spacing-tight);
}
</style>
