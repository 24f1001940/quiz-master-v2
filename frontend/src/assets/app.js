// QuizMaster Landing Page JavaScript

/*eslint-disable */
document.addEventListener("DOMContentLoaded", function () {
  // Initialize all functionality
  initScrollEffects();
  initNavigation();
  initFormHandling();
  initAnimations();
  initInteractiveElements();
});

// Scroll Effects
function initScrollEffects() {
  const navbar = document.querySelector(".navbar");
  const sections = document.querySelectorAll("section");
  const navLinks = document.querySelectorAll(".nav-link");

  // Navbar background on scroll
  window.addEventListener("scroll", function () {
    if (window.scrollY > 100) {
      navbar.style.background = "rgba(15, 23, 42, 0.98)";
      navbar.style.boxShadow = "0 2px 20px rgba(0, 0, 0, 0.3)";
    } else {
      navbar.style.background = "rgba(15, 23, 42, 0.95)";
      navbar.style.boxShadow = "none";
    }
  });

  // Active navigation highlighting
  window.addEventListener("scroll", function () {
    let current = "";
    sections.forEach((section) => {
      const sectionTop = section.offsetTop;
      const sectionHeight = section.clientHeight;
      if (window.scrollY >= sectionTop - 200) {
        current = section.getAttribute("id");
      }
    });

    navLinks.forEach((link) => {
      link.classList.remove("active");
      if (link.getAttribute("href") === "#" + current) {
        link.classList.add("active");
      }
    });
  });

  // Scroll to top button
  createScrollToTopButton();
}

// Navigation
function initNavigation() {
  // Smooth scroll for navigation links
  const navLinks = document.querySelectorAll('a[href^="#"]');

  navLinks.forEach((link) => {
    link.addEventListener("click", function (e) {
      e.preventDefault();
      const targetId = this.getAttribute("href").substring(1);
      const targetSection = document.getElementById(targetId);

      if (targetSection) {
        const navbarHeight = document.querySelector(".navbar").offsetHeight;
        const targetPosition =
          targetSection.getBoundingClientRect().top +
          window.pageYOffset -
          navbarHeight;

        window.scrollTo({
          top: targetPosition,
          behavior: "smooth",
        });
      }
    });
  });

  // Mobile menu toggle
  const navbarToggler = document.querySelector(".navbar-toggler");
  const navbarCollapse = document.querySelector(".navbar-collapse");

  if (navbarToggler && navbarCollapse) {
    navbarToggler.addEventListener("click", function () {
      navbarCollapse.classList.toggle("show");
    });

    // Close mobile menu when clicking outside
    document.addEventListener("click", function (e) {
      if (
        !navbarToggler.contains(e.target) &&
        !navbarCollapse.contains(e.target)
      ) {
        navbarCollapse.classList.remove("show");
      }
    });
  }
}

// Form Handling
function initFormHandling() {
  const ctaForm = document.querySelector(".cta-form");
  const emailInput = ctaForm?.querySelector('input[type="email"]');
  const submitButton = ctaForm?.querySelector('button[type="submit"]');

  if (ctaForm && emailInput && submitButton) {
    submitButton.addEventListener("click", function (e) {
      e.preventDefault();
      handleFormSubmission(emailInput, submitButton);
    });

    emailInput.addEventListener("keypress", function (e) {
      if (e.key === "Enter") {
        e.preventDefault();
        handleFormSubmission(emailInput, submitButton);
      }
    });

    // Real-time email validation
    emailInput.addEventListener("input", function () {
      validateEmail(this);
    });
  }
}

function handleFormSubmission(emailInput, submitButton) {
  const email = emailInput.value.trim();

  if (!isValidEmail(email)) {
    showFormError(emailInput, "Please enter a valid email address");
    return;
  }

  // Show loading state
  showLoadingState(submitButton);

  // Simulate API call
  setTimeout(() => {
    hideLoadingState(submitButton);
    showSuccessMessage();
    emailInput.value = "";
    emailInput.classList.remove("is-invalid");
  }, 2000);
}

function validateEmail(input) {
  const email = input.value.trim();

  if (email === "") {
    input.classList.remove("is-valid", "is-invalid");
    return;
  }

  if (isValidEmail(email)) {
    input.classList.remove("is-invalid");
    input.classList.add("is-valid");
  } else {
    input.classList.remove("is-valid");
    input.classList.add("is-invalid");
  }
}

function isValidEmail(email) {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

function showFormError(input, message) {
  input.classList.add("is-invalid");

  // Remove existing error message
  const existingError = input.parentNode.querySelector(".invalid-feedback");
  if (existingError) {
    existingError.remove();
  }

  // Add new error message
  const errorDiv = document.createElement("div");
  errorDiv.className = "invalid-feedback";
  errorDiv.textContent = message;
  input.parentNode.appendChild(errorDiv);
}

function showLoadingState(button) {
  button.classList.add("loading");
  button.disabled = true;
  button.innerHTML =
    '<span class="spinner-border spinner-border-sm me-2"></span>Getting Started...';
}

function hideLoadingState(button) {
  button.classList.remove("loading");
  button.disabled = false;
  button.innerHTML = "Get Started Free";
}

function showSuccessMessage() {
  // Create success toast
  const toast = document.createElement("div");
  toast.className = "toast-success";
  toast.innerHTML = `
        <div class="toast-content">
            <i class="fas fa-check-circle me-2"></i>
            <span>Welcome to QuizMaster! Check your email for next steps.</span>
        </div>
    `;

  // Add toast styles
  toast.style.cssText = `
        position: fixed;
        top: 100px;
        right: 20px;
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        box-shadow: 0 10px 30px rgba(16, 185, 129, 0.3);
        z-index: 9999;
        transform: translateX(400px);
        transition: transform 0.3s ease;
    `;

  document.body.appendChild(toast);

  // Animate in
  setTimeout(() => {
    toast.style.transform = "translateX(0)";
  }, 100);

  // Remove after 5 seconds
  setTimeout(() => {
    toast.style.transform = "translateX(400px)";
    setTimeout(() => {
      document.body.removeChild(toast);
    }, 300);
  }, 5000);
}

// Animations
function initAnimations() {
  // Intersection Observer for fade-in animations
  const observerOptions = {
    threshold: 0.1,
    rootMargin: "0px 0px -50px 0px",
  };

  const observer = new IntersectionObserver(function (entries) {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  // Observe elements for animation
  const animatedElements = document.querySelectorAll(`
        .feature-card,
        .category-card,
        .testimonial-card,
        .hero-stats,
        .mobile-content,
        .section-title,
        .section-subtitle
    `);

  animatedElements.forEach((el) => {
    el.classList.add("fade-in");
    observer.observe(el);
  });

  // Counter animation for hero stats
  animateCounters();
}

function animateCounters() {
  const counters = document.querySelectorAll(".stat-number");

  const counterObserver = new IntersectionObserver(
    function (entries) {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          animateCounter(entry.target);
          counterObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.5 }
  );

  counters.forEach((counter) => {
    counterObserver.observe(counter);
  });
}

function animateCounter(element) {
  const text = element.textContent;
  const target = parseInt(text.replace(/[^\d]/g, ""));
  const suffix = text.replace(/[\d]/g, "");
  let current = 0;
  const increment = target / 100;
  const duration = 2000;
  const stepTime = duration / 100;

  const updateCounter = () => {
    current += increment;
    if (current < target) {
      element.textContent = Math.floor(current) + suffix;
      setTimeout(updateCounter, stepTime);
    } else {
      element.textContent = text;
    }
  };

  updateCounter();
}

// Interactive Elements
function initInteractiveElements() {
  // Card hover effects
  addCardHoverEffects();

  // Button click effects
  addButtonClickEffects();

  // Download button tracking
  trackDownloadButtons();

  // Mobile app mockup interaction
  initMobileAppInteraction();
}

function addCardHoverEffects() {
  const cards = document.querySelectorAll(
    ".feature-card, .category-card, .testimonial-card"
  );

  cards.forEach((card) => {
    card.addEventListener("mouseenter", function () {
      this.style.transform = "translateY(-10px) scale(1.02)";
    });

    card.addEventListener("mouseleave", function () {
      this.style.transform = "translateY(0) scale(1)";
    });
  });
}

function addButtonClickEffects() {
  const buttons = document.querySelectorAll(".btn");

  buttons.forEach((button) => {
    button.addEventListener("click", function (e) {
      // Create ripple effect
      const ripple = document.createElement("span");
      const rect = this.getBoundingClientRect();
      const size = Math.max(rect.width, rect.height);
      const x = e.clientX - rect.left - size / 2;
      const y = e.clientY - rect.top - size / 2;

      ripple.style.cssText = `
                position: absolute;
                width: ${size}px;
                height: ${size}px;
                left: ${x}px;
                top: ${y}px;
                background: rgba(255, 255, 255, 0.3);
                border-radius: 50%;
                pointer-events: none;
                transform: scale(0);
                animation: ripple 0.6s linear;
            `;

      this.appendChild(ripple);

      setTimeout(() => {
        ripple.remove();
      }, 600);
    });
  });

  // Add ripple animation keyframes
  if (!document.querySelector("#ripple-styles")) {
    const style = document.createElement("style");
    style.id = "ripple-styles";
    style.textContent = `
            @keyframes ripple {
                to {
                    transform: scale(4);
                    opacity: 0;
                }
            }
        `;
    document.head.appendChild(style);
  }
}

function trackDownloadButtons() {
  const downloadButtons = document.querySelectorAll(".btn-download");

  downloadButtons.forEach((button) => {
    button.addEventListener("click", function (e) {
      e.preventDefault();
      const platform = this.textContent.includes("App Store")
        ? "iOS"
        : "Android";
      console.log(`Download clicked: ${platform}`);

      // You can add analytics tracking here
      // gtag('event', 'download_click', { platform: platform });

      // Show coming soon message
      showComingSoonMessage(platform);
    });
  });
}

function showComingSoonMessage(platform) {
  const modal = document.createElement("div");
  modal.className = "coming-soon-modal";
  modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h5 class="modal-title">Coming Soon!</h5>
                <button class="close-modal">&times;</button>
            </div>
            <div class="modal-body">
                <i class="fas fa-mobile-alt mb-3" style="font-size: 3rem; color: #3b82f6;"></i>
                <p>Our ${platform} app is launching soon! Get notified when it's available.</p>
                <div class="notify-form">
                    <input type="email" placeholder="Enter your email" class="form-control mb-3">
                    <button class="btn btn-primary w-100">Notify Me</button>
                </div>
            </div>
        </div>
    `;

  // Add modal styles
  modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 10000;
        opacity: 0;
        transition: opacity 0.3s ease;
    `;

  const modalContent = modal.querySelector(".modal-content");
  modalContent.style.cssText = `
        background: white;
        border-radius: 12px;
        padding: 2rem;
        max-width: 400px;
        width: 90%;
        text-align: center;
        transform: scale(0.8);
        transition: transform 0.3s ease;
    `;

  document.body.appendChild(modal);

  // Animate in
  setTimeout(() => {
    modal.style.opacity = "1";
    modalContent.style.transform = "scale(1)";
  }, 100);

  // Close modal functionality
  const closeModal = () => {
    modal.style.opacity = "0";
    modalContent.style.transform = "scale(0.8)";
    setTimeout(() => {
      document.body.removeChild(modal);
    }, 300);
  };

  modal.querySelector(".close-modal").addEventListener("click", closeModal);
  modal.addEventListener("click", function (e) {
    if (e.target === modal) {
      closeModal();
    }
  });
}

function initMobileAppInteraction() {
  const phoneFrame = document.querySelector(".phone-frame");

  if (phoneFrame) {
    phoneFrame.addEventListener("mouseenter", function () {
      this.style.transform = "scale(1.05) rotateY(5deg)";
    });

    phoneFrame.addEventListener("mouseleave", function () {
      this.style.transform = "scale(1) rotateY(0deg)";
    });
  }
}

function createScrollToTopButton() {
  const scrollButton = document.createElement("button");
  scrollButton.innerHTML = '<i class="fas fa-chevron-up"></i>';
  scrollButton.className = "scroll-to-top";

  scrollButton.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        width: 50px;
        height: 50px;
        background: linear-gradient(135deg, #3b82f6, #8b5cf6);
        color: white;
        border: none;
        border-radius: 50%;
        cursor: pointer;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.3);
        z-index: 1000;
        opacity: 0;
        transform: translateY(100px);
        transition: all 0.3s ease;
    `;

  document.body.appendChild(scrollButton);

  // Show/hide on scroll
  window.addEventListener("scroll", function () {
    if (window.scrollY > 500) {
      scrollButton.style.opacity = "1";
      scrollButton.style.transform = "translateY(0)";
    } else {
      scrollButton.style.opacity = "0";
      scrollButton.style.transform = "translateY(100px)";
    }
  });

  // Scroll to top functionality
  scrollButton.addEventListener("click", function () {
    window.scrollTo({
      top: 0,
      behavior: "smooth",
    });
  });

  // Hover effect
  scrollButton.addEventListener("mouseenter", function () {
    this.style.transform = "translateY(0) scale(1.1)";
  });

  scrollButton.addEventListener("mouseleave", function () {
    this.style.transform = "translateY(0) scale(1)";
  });
}

// Utility functions
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

function throttle(func, limit) {
  let inThrottle;
  return function () {
    const args = arguments;
    const context = this;
    if (!inThrottle) {
      func.apply(context, args);
      inThrottle = true;
      setTimeout(() => (inThrottle = false), limit);
    }
  };
}

// Performance optimization
const debouncedScrollHandler = debounce(function () {
  // Handle scroll events here if needed
}, 16);

window.addEventListener("scroll", debouncedScrollHandler);
