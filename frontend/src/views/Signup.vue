<template>
  <div class="signup-container">
    <div class="text-center mb-4">
      <div class="logo-icon"><i class="fas fa-graduation-cap"></i></div>
      <h1 class="welcome-text">Create Account</h1>
      <p class="text-muted">Start your journey with Quiz Master</p>
    </div>

    <div
      v-if="message"
      :class="`alert alert-${success ? 'success' : 'danger'}`"
    >
      <i
        class="fas"
        :class="success ? 'fa-check-circle' : 'fa-exclamation-triangle'"
      ></i>
      {{ message }}
    </div>

    <form @submit.prevent="signup">
      <div class="row g-3">
        <div class="col-md-6 position-relative">
          <label class="form-label">Email Address</label>
          <i class="fas fa-envelope input-icon"></i>
          <input
            type="email"
            class="form-control"
            v-model="form.username"
            required
          />
        </div>
        <div class="col-md-6 position-relative">
          <label class="form-label">Full Name</label>
          <i class="fas fa-user input-icon"></i>
          <input
            type="text"
            class="form-control"
            v-model="form.full_name"
            required
          />
        </div>
        <div class="col-md-6 position-relative">
          <label class="form-label">Qualification</label>
          <i class="fas fa-user-graduate input-icon"></i>
          <input
            type="text"
            class="form-control"
            v-model="form.qualification"
            required
          />
        </div>
        <div class="col-md-6 position-relative">
          <label class="form-label">Date of Birth</label>
          <i class="fas fa-calendar input-icon"></i>
          <input type="date" class="form-control" v-model="form.dob" required />
        </div>
      </div>

      <div class="position-relative mt-3">
        <label class="form-label">Password</label>
        <i class="fas fa-lock input-icon"></i>
        <input
          type="password"
          class="form-control"
          v-model="form.password"
          required
        />
      </div>

      <button type="submit" class="btn btn-signup mt-4">
        <i class="fas fa-user-plus me-2"></i> Sign Up
      </button>
    </form>

    <hr class="my-4" />

    <div class="text-center">
      <p class="mb-2">Already have an account?</p>
      <router-link to="/login" class="fw-semibold text-decoration-none"
        >Sign In</router-link
      >
    </div>
  </div>
</template>

<script>
/* eslint-disable */
import axios from "axios";

export default {
  name: "SignupPage",
  data() {
    return {
      form: {
        username: "",
        email: "",
        full_name: "",
        qualification: "",
        dob: "",
        password: "",
      },
      message: "",
      success: false,
    };
  },
  methods: {
    async signup() {
      try {
        const response = await axios.post(
          "http://localhost:5000/api/auth/signup",
          {
            ...this.form,
            email: this.form.username,
          }
        );
        this.message = "Signup successful 🎉";
        this.success = true;
        setTimeout(() => this.$router.push("/login"), 1500);
      } catch (error) {
        this.success = false;
        this.message = error.response?.data?.message || "Signup failed";
      }
    },
  },
};
</script>

<style scoped>
/* Use same styles as your previous HTML */
.signup-container {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  border-radius: 20px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  padding: 40px;
  width: 100%;
  max-width: 540px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  margin: 70px auto;
}
.logo-icon {
  width: 80px;
  height: 80px;
  border-radius: 20px;
  background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%);
  color: #fff;
  font-size: 32px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 10px 30px rgba(255, 154, 158, 0.3);
}
.welcome-text {
  font-weight: 700;
  font-size: 28px;
  color: #2d3748;
}
.form-control {
  background: #f8fafc;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  height: 50px;
  padding: 12px 16px 12px 45px;
  font-size: 16px;
}
.form-control:focus {
  border-color: #ff9a9e;
  box-shadow: 0 0 0 3px rgba(255, 154, 158, 0.15);
}
.input-icon {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #a0aec0;
}
.btn-signup {
  background: linear-gradient(135deg, #ff9a9e 0%, #fad0c4 100%);
  border: none;
  border-radius: 12px;
  height: 52px;
  width: 100%;
  font-weight: 600;
  color: #fff;
  box-shadow: 0 4px 15px rgba(255, 154, 158, 0.4);
  transition: 0.3s;
}
.btn-signup:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(255, 154, 158, 0.5);
}
.alert {
  border-radius: 12px;
  border: none;
  padding: 12px 16px;
  margin-bottom: 20px;
}
</style>
