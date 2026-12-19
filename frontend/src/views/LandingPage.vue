<template>
  <div>
    <!-- Navigation -->
    <nav class="navbar navbar-expand-lg navbar-dark fixed-top">
      <div class="container">
        <router-link class="navbar-brand fw-bold" to="/">
          <i class="fas fa-brain text-primary me-2"></i>QuizMaster
        </router-link>

        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#navbarNav"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="navbarNav">
          <ul class="navbar-nav mx-auto">
            <li class="nav-item">
              <a class="nav-link active" href="#home">Home</a>
            </li>
            <li class="nav-item">
              <a class="nav-link" href="#features">Features</a>
            </li>
            <li class="nav-item">
              <a class="nav-link" href="#categories">Categories</a>
            </li>
            <li class="nav-item">
              <a class="nav-link" href="#testimonials">Testimonials</a>
            </li>
            <li class="nav-item">
              <a class="nav-link" href="#contact">Contact</a>
            </li>
          </ul>
          <div class="d-flex">
            <router-link to="/signup" class="btn btn-primary"
              >Signup</router-link
            >
          </div>
          <div class="d-flex ms-3">
            <router-link to="/login" class="btn btn-primary">Login</router-link>
          </div>
        </div>
      </div>
    </nav>

    <!-- Hero Section -->
    <section id="home" class="hero-section">
      <div class="container">
        <div class="row align-items-center min-vh-100">
          <div class="col-lg-6">
            <div class="hero-content">
              <h1 class="hero-title mb-4">
                Master Every Quiz with
                <span class="text-primary">Confidence</span>
              </h1>
              <p class="hero-subtitle mb-4">
                Unlock your potential with our interactive quiz platform. Learn,
                practice, and excel across thousands of topics with real-time
                feedback and personalized progress tracking.
              </p>
              <div class="hero-buttons">
                <a href="#signup" class="btn btn-primary btn-lg me-3"
                  >Start Learning Now</a
                >
                <a href="#features" class="btn btn-outline-light btn-lg"
                  >Explore Features</a
                >
              </div>
              <div class="hero-stats mt-5">
                <div class="row">
                  <div class="col-4">
                    <div class="stat-item">
                      <h3 class="stat-number">1M+</h3>
                      <p class="stat-label">Active Users</p>
                    </div>
                  </div>
                  <div class="col-4">
                    <div class="stat-item">
                      <h3 class="stat-number">50K+</h3>
                      <p class="stat-label">Quizzes</p>
                    </div>
                  </div>
                  <div class="col-4">
                    <div class="stat-item">
                      <h3 class="stat-number">98%</h3>
                      <p class="stat-label">Success Rate</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="col-lg-6">
            <div class="hero-image">
              <div class="hero-illustration">
                <i class="fas fa-graduation-cap hero-icon"></i>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section id="features" class="features-section py-5">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="section-title">Why Choose QuizMaster</h2>
          <p class="section-subtitle">
            Discover what makes our platform the perfect choice for learners
            worldwide
          </p>
        </div>

        <div class="row g-4">
          <div class="col-lg-4 col-md-6">
            <div class="feature-card">
              <div class="feature-icon">
                <i class="fas fa-brain"></i>
              </div>
              <h4 class="feature-title">Interactive Learning</h4>
              <p class="feature-description">
                Engage with dynamic quizzes designed to enhance your learning
                experience
              </p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="feature-card">
              <div class="feature-icon">
                <i class="fas fa-chart-line"></i>
              </div>
              <h4 class="feature-title">Progress Tracking</h4>
              <p class="feature-description">
                Monitor your improvement with detailed analytics and performance
                insights
              </p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="feature-card">
              <div class="feature-icon">
                <i class="fas fa-layer-group"></i>
              </div>
              <h4 class="feature-title">Multiple Categories</h4>
              <p class="feature-description">
                Access thousands of quizzes across various subjects and
                difficulty levels
              </p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="feature-card">
              <div class="feature-icon">
                <i class="fas fa-clock"></i>
              </div>
              <h4 class="feature-title">Real-time Results</h4>
              <p class="feature-description">
                Get instant feedback and explanations for every question you
                answer
              </p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="feature-card">
              <div class="feature-icon">
                <i class="fas fa-users"></i>
              </div>
              <h4 class="feature-title">Community Learning</h4>
              <p class="feature-description">
                Join millions of learners and compete with friends in challenges
              </p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="feature-card">
              <div class="feature-icon">
                <i class="fas fa-trophy"></i>
              </div>
              <h4 class="feature-title">Achievements</h4>
              <p class="feature-description">
                Earn badges and certificates as you master different topics
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Categories Section -->
    <section id="categories" class="categories-section py-5">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="section-title">Explore Solutions</h2>
          <p class="section-subtitle">
            Choose from our wide range of quiz categories
          </p>
        </div>

        <div class="row g-4">
          <div class="col-lg-4 col-md-6">
            <div class="category-card category-primary">
              <div class="category-icon">
                <i class="fas fa-atom"></i>
              </div>
              <h4 class="category-title">Science & Technology</h4>
              <p class="category-count">2,500+ Quizzes</p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="category-card category-success">
              <div class="category-icon">
                <i class="fas fa-calculator"></i>
              </div>
              <h4 class="category-title">Mathematics</h4>
              <p class="category-count">1,800+ Quizzes</p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="category-card category-warning">
              <div class="category-icon">
                <i class="fas fa-globe"></i>
              </div>
              <h4 class="category-title">History & Geography</h4>
              <p class="category-count">2,200+ Quizzes</p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="category-card category-info">
              <div class="category-icon">
                <i class="fas fa-language"></i>
              </div>
              <h4 class="category-title">Languages</h4>
              <p class="category-count">1,500+ Quizzes</p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="category-card category-secondary">
              <div class="category-icon">
                <i class="fas fa-palette"></i>
              </div>
              <h4 class="category-title">Arts & Literature</h4>
              <p class="category-count">1,200+ Quizzes</p>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="category-card category-danger">
              <div class="category-icon">
                <i class="fas fa-chart-bar"></i>
              </div>
              <h4 class="category-title">Business & Finance</h4>
              <p class="category-count">1,600+ Quizzes</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Mobile App Section -->
    <section id="mobile-app" class="mobile-app-section py-5">
      <div class="container">
        <div class="row align-items-center">
          <div class="col-lg-6">
            <div class="mobile-mockup">
              <div class="phone-frame">
                <div class="phone-screen">
                  <div class="app-interface">
                    <div class="app-header">
                      <i class="fas fa-brain text-primary"></i>
                      <span>QuizMaster</span>
                    </div>
                    <div class="app-content">
                      <div class="quiz-card">
                        <h6>Science Quiz</h6>
                        <div class="progress-bar">
                          <div class="progress-fill"></div>
                        </div>
                        <span>8/10 Questions</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div class="col-lg-6">
            <div class="mobile-content">
              <h2 class="section-title">Experience the Power of Learning</h2>
              <p class="section-subtitle mb-4">
                Take your learning journey anywhere with our mobile app. Access
                all features on the go and never miss a learning opportunity.
              </p>

              <div class="app-features mb-4">
                <div class="app-feature">
                  <i class="fas fa-check text-primary me-3"></i>
                  <span>Personalized learning paths</span>
                </div>
                <div class="app-feature">
                  <i class="fas fa-check text-primary me-3"></i>
                  <span>Offline quiz access</span>
                </div>
                <div class="app-feature">
                  <i class="fas fa-check text-primary me-3"></i>
                  <span>Smart notifications</span>
                </div>
                <div class="app-feature">
                  <i class="fas fa-check text-primary me-3"></i>
                  <span>Detailed analytics</span>
                </div>
                <div class="app-feature">
                  <i class="fas fa-check text-primary me-3"></i>
                  <span>Multi-device sync</span>
                </div>
                <div class="app-feature">
                  <i class="fas fa-check text-primary me-3"></i>
                  <span>Community challenges</span>
                </div>
              </div>

              <div class="download-buttons">
                <a href="#" class="btn btn-download me-3">
                  <i class="fab fa-apple me-2"></i>
                  <div>
                    <small>Download on the</small>
                    <div>App Store</div>
                  </div>
                </a>
                <a href="#" class="btn btn-download">
                  <i class="fab fa-google-play me-2"></i>
                  <div>
                    <small>Get it on</small>
                    <div>Google Play</div>
                  </div>
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Testimonials Section -->
    <section id="testimonials" class="testimonials-section py-5">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="section-title">What Our Users Say</h2>
          <p class="section-subtitle">
            Join thousands of satisfied learners who have transformed their
            knowledge
          </p>
        </div>

        <div class="row g-4">
          <div class="col-lg-4 col-md-6">
            <div class="testimonial-card">
              <div class="testimonial-rating mb-3">
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
              </div>
              <p class="testimonial-text">
                "QuizMaster has revolutionized my study routine. The interactive
                quizzes make learning enjoyable and effective."
              </p>
              <div class="testimonial-author">
                <div class="author-avatar">
                  <i class="fas fa-user"></i>
                </div>
                <div class="author-info">
                  <h6 class="author-name">Sarah Johnson</h6>
                  <p class="author-role">Medical Student</p>
                </div>
              </div>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="testimonial-card">
              <div class="testimonial-rating mb-3">
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
              </div>
              <p class="testimonial-text">
                "The progress tracking feature helps me identify weak areas and
                focus my learning efforts efficiently."
              </p>
              <div class="testimonial-author">
                <div class="author-avatar">
                  <i class="fas fa-user"></i>
                </div>
                <div class="author-info">
                  <h6 class="author-name">Michael Chen</h6>
                  <p class="author-role">Software Engineer</p>
                </div>
              </div>
            </div>
          </div>

          <div class="col-lg-4 col-md-6">
            <div class="testimonial-card">
              <div class="testimonial-rating mb-3">
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
                <i class="fas fa-star"></i>
              </div>
              <p class="testimonial-text">
                "I use QuizMaster with my students. The variety of topics and
                difficulty levels is impressive."
              </p>
              <div class="testimonial-author">
                <div class="author-avatar">
                  <i class="fas fa-user"></i>
                </div>
                <div class="author-info">
                  <h6 class="author-name">Emma Davis</h6>
                  <p class="author-role">High School Teacher</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section id="signup" class="cta-section py-5">
      <div class="container">
        <div class="row justify-content-center">
          <div class="col-lg-8 text-center">
            <h2 class="cta-title mb-4">Ready to Elevate Your Learning?</h2>
            <p class="cta-subtitle mb-4">
              Join millions of learners who are already mastering their subjects
              with QuizMaster. Start your journey today!
            </p>

            <div class="cta-form">
              <div class="row g-3 justify-content-center">
                <div class="col-md-6">
                  <input
                    type="email"
                    class="form-control form-control-lg"
                    placeholder="Enter your email address"
                  />
                </div>
                <div class="col-md-auto">
                  <button type="submit" class="btn btn-primary btn-lg">
                    Get Started Free
                  </button>
                </div>
              </div>
              <p class="cta-note mt-3">
                No credit card required • 14-day free trial
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="footer-section py-5">
      <div class="container text-dark">
        <div class="row g-4">
          <div class="col-lg-4">
            <div class="footer-brand">
              <a href="#" class="footer-logo">
                <i class="fas fa-brain text-primary me-2"></i>QuizMaster
              </a>
              <p class="footer-description mt-3">
                Empowering learners worldwide with interactive quizzes and
                personalized learning experiences.
              </p>
              <div class="social-links mt-4">
                <a href="#" class="social-link"
                  ><i class="fab fa-facebook-f"></i
                ></a>
                <a href="#" class="social-link"
                  ><i class="fab fa-twitter"></i
                ></a>
                <a href="#" class="social-link"
                  ><i class="fab fa-linkedin-in"></i
                ></a>
                <a href="#" class="social-link"
                  ><i class="fab fa-instagram"></i
                ></a>
              </div>
            </div>
          </div>

          <div class="col-lg-2 col-md-6">
            <h6 class="footer-title">Product</h6>
            <ul class="footer-links">
              <li><a href="#">Features</a></li>
              <li><a href="#">Pricing</a></li>
              <li><a href="#">Mobile App</a></li>
              <li><a href="#">API</a></li>
            </ul>
          </div>

          <div class="col-lg-2 col-md-6">
            <h6 class="footer-title">Company</h6>
            <ul class="footer-links">
              <li><a href="#">About Us</a></li>
              <li><a href="#">Careers</a></li>
              <li><a href="#">Blog</a></li>
              <li><a href="#">Press</a></li>
            </ul>
          </div>

          <div class="col-lg-2 col-md-6">
            <h6 class="footer-title">Support</h6>
            <ul class="footer-links">
              <li><a href="#">Help Center</a></li>
              <li><a href="#">Contact Us</a></li>
              <li><a href="#">Privacy</a></li>
              <li><a href="#">Terms</a></li>
            </ul>
          </div>

          <div class="col-lg-2 col-md-6">
            <h6 class="footer-title">Resources</h6>
            <ul class="footer-links">
              <li><a href="#">Documentation</a></li>
              <li><a href="#">Tutorials</a></li>
              <li><a href="#">Community</a></li>
              <li><a href="#">FAQ</a></li>
            </ul>
          </div>
        </div>

        <hr class="footer-divider my-4" />

        <div class="row align-items-center">
          <div class="col-md-6">
            <p class="footer-copyright">
              &copy; 2025 QuizMaster. All rights reserved.
            </p>
          </div>
          <div class="col-md-6 text-md-end">
            <div class="footer-legal">
              <a href="#">Privacy Policy</a>
              <span class="mx-2">•</span>
              <a href="#">Terms of Service</a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  </div>
</template>

<script>
/* eslint-disable */
export default {
  name: "LandingPage",
};
</script>

<style scoped>
@import url("https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css");
@import url("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css");
@import url("https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap");
@import "@/assets/style.css";
</style>
