/* eslint-disable */
import { createRouter, createWebHistory } from 'vue-router'

import Signup from '@/views/Signup.vue'
import UserDashboard from '@/views/UserDashboard.vue'
import AdminDashboard from '@/views/AdminDashboard.vue'
import LandingPage from '@/views/LandingPage.vue'
import Login from '@/views/Login.vue'
import SubjectManager from '@/components/admin/SubjectManager.vue'
import ChapterManager from '@/components/admin/ChapterManager.vue'
import QuestionManager from '@/components/admin/QuestionManager.vue'
import QuizManager from '@/components/admin/QuizManager.vue'
import SearchUsers from '@/components/admin/SearchUsers.vue'
import AdminCharts from '@/components/admin/AdminCharts.vue'

const routes = [
  { path: '/', component: LandingPage },
  { path: '/signup', component: Signup },
  { path: '/login', component: Login },
  { path: '/user-dashboard', component: UserDashboard },
  { path: '/admin-dashboard', component: AdminDashboard },
  { path: '/admin/subjects', component: SubjectManager },
  { path: '/admin/chapters', component: ChapterManager },
  { path: '/admin/questions', component: QuestionManager },
  { path: '/admin/quizzes', component: QuizManager },
  { path: '/admin/users', component: SearchUsers },
  { path: '/admin/reports', component: AdminCharts },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
