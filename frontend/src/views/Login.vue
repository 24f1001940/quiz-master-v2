<template>
  <div class="login-container">
    <div class="text-center mb-4">
      <div class="logo-icon"><i class="fas fa-graduation-cap"></i></div>
      <h1 class="welcome-text">Welcome Back!</h1>
      <p class="subtitle">Sign in to your Quiz Master account</p>
    </div>

    <div
      v-if="alertMessage"
      :class="[
        'alert',
        alertType === 'success' ? 'alert-success' : 'alert-danger',
      ]"
    >
      <i
        :class="[
          'fas',
          alertType === 'success'
            ? 'fa-check-circle'
            : 'fa-exclamation-triangle',
          'me-2',
        ]"
      ></i>
      {{ alertMessage }}
    </div>

    <form @submit.prevent="handleLogin">
      <div class="mb-3 position-relative">
        <label class="form-label">Email Address</label>
        <i class="fas fa-user input-icon"></i>
        <input
          v-model="email"
          type="email"
          class="form-control"
          placeholder="Enter your email"
          required
        />
      </div>

      <div class="mb-3 position-relative">
        <label class="form-label">Password</label>
        <i class="fas fa-lock input-icon"></i>
        <input
          v-model="password"
          type="password"
          class="form-control"
          placeholder="Enter your password"
          required
        />
      </div>

      <button type="submit" class="btn btn-login" :disabled="loading">
        <span v-if="!loading"
          ><i class="fas fa-sign-in-alt me-2"></i>Sign In</span
        >
        <span v-else class="spinner-border spinner-border-sm"></span>
      </button>

      <div class="text-center mt-3">
        <a href="#" class="small text-decoration-none">Forgot your password?</a>
      </div>
    </form>

    <hr class="my-4" />
    <div class="text-center">
      <p class="mb-2">Don't have an account?</p>
      <router-link to="/signup" class="fw-semibold text-decoration-none"
        >Create Account</router-link
      >
    </div>
  </div>
</template>

<script>
/* eslint-disable */
import axios from "axios";

export default {
  name: "LoginPage",
  data() {
    return {
      email: "",
      password: "",
      alertMessage: "",
      alertType: "danger",
      loading: false,
    };
  },
  methods: {
    async handleLogin() {
      this.loading = true;
      try {
const res = await axios.post("http://localhost:5000/api/auth/login", {
          username: this.email,
          password: this.password,
        });

        localStorage.setItem("token", res.data.token);
        this.alertType = "success";
        this.alertMessage = "Login successful   ";

        const role = res.data.role || "user";
        setTimeout(() => {
          this.$router.push(
            role === "admin" ? "/admin-dashboard" : "/user-dashboard"
          );
        }, 1200);
      } catch (err) {
        this.alertMessage = err.response?.data?.message || "Login failed ❌";
        this.alertType = "danger";
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>

<style scoped>
@import url("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css");
@import url("https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap");

body {
  font-family: "Inter", sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  padding: 20px;
}

.login-container {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  border-radius: 20px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  padding: 40px;
  width: 100%;
  max-width: 440px;
  margin: 60px auto;
}

.logo-icon {
  width: 80px;
  height: 80px;
  border-radius: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  font-size: 32px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
  margin-bottom: 15px;
}

.welcome-text {
  font-size: 28px;
  font-weight: 700;
  color: #2d3748;
}

.subtitle {
  color: #718096;
}

.form-control {
  background: #f8fafc;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  height: 50px;
  padding-left: 45px;
  font-size: 16px;
}

.input-icon {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #a0aec0;
}

.btn-login {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 12px;
  padding: 12px 24px;
  height: 52px;
  width: 100%;
  font-weight: 600;
  color: #fff;
  margin-top: 10px;
}
</style>
