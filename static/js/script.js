// ============================================
// MOVIE MAGIC - Frontend JavaScript
// ============================================

const districts = {
  "Dindigul": ["PVR Cinemas", "INOX Theater", "Sathyam Cinemas"],
  "Erode": ["Fun Cinema", "Escape Cinemas", "Vijay Theater"],
  "Chennai": ["Sathyam Cinemas", "Escape Theater", "Devi Theatre"],
  "Coimbatore": ["KG Cinemas", "Fun Republic", "SPI Cinemas"],
  "Madurai": ["Karpagam Cinema", "Natraj Theater", "Meera Cinemas"],
  "Tiruppur": ["Sri Sai Cinema", "Abirami Theater", "Deepam Cinema"],
};

// Initialize on DOM load
document.addEventListener("DOMContentLoaded", function() {
  initializeDistrictSelect();
  initializeThemeToggle();
  initializeNotificationCenter();
  initializeSearchFunctionality();
  initializeShowTimeSelect();
  initializeSeatSelection();
  initializePriceCalculation();
  initializeFormValidation();
  initializeHamburgerMenu();
  initializeUserAvatar();
});

// ============================================
// DISTRICT & THEATER SELECTION
// ============================================

function initializeDistrictSelect() {
  const districtSelect = document.getElementById("district");
  const theaterSelect = document.getElementById("theater");

  if (!districtSelect || !theaterSelect) return;

  districtSelect.addEventListener("change", function() {
    const selectedDistrict = districtSelect.value;
    theaterSelect.innerHTML = '<option value="">Select Theater</option>';
    
    if (districts[selectedDistrict]) {
      districts[selectedDistrict].forEach(theater => {
        const option = document.createElement("option");
        option.value = theater;
        option.textContent = theater;
        theaterSelect.appendChild(option);
      });
    }
  });

  // Trigger change if district is already selected
  if (districtSelect.value) {
    districtSelect.dispatchEvent(new Event("change"));
  }
}

// ============================================
// SHOW TIME SELECTION
// ============================================

function initializeShowTimeSelect() {
  const showTimeContainer = document.getElementById("show-times");
  if (!showTimeContainer) return;

  const showTimes = ["10:00 AM", "01:30 PM", "05:00 PM", "08:30 PM"];
  
  showTimes.forEach(time => {
    const label = document.createElement("label");
    label.innerHTML = `
      <input type="radio" name="show_time" value="${time}" class="show-time-radio" />
      <span>${time}</span>
    `;
    label.style.display = "flex";
    label.style.gap = "0.5rem";
    label.style.padding = "0.5rem";
    label.style.cursor = "pointer";
    label.style.borderRadius = "5px";
    label.style.transition = "background 0.3s ease";
    
    label.addEventListener("change", function() {
      document.querySelectorAll(".show-time-label").forEach(l => {
        l.style.background = "transparent";
      });
      if (this.querySelector("input").checked) {
        this.style.background = "rgba(0, 212, 255, 0.2)";
      }
    });
    
    label.className = "show-time-label";
    showTimeContainer.appendChild(label);
  });
}

// ============================================
// SEAT SELECTION
// ============================================

function initializeSeatSelection() {
  const seatsContainer = document.getElementById("seats");
  if (!seatsContainer) return;

  const rows = 6;
  const cols = 10;
  
  for (let i = 0; i < rows * cols; i++) {
    const seatNum = i + 1;
    const row = String.fromCharCode(65 + Math.floor(i / cols));
    const col = (i % cols) + 1;
    const seatId = `${row}${col}`;
    
    const seat = document.createElement("div");
    seat.className = "seat";
    seat.textContent = seatId;
    seat.dataset.seatId = seatId;
    
    // Random booked seats
    if (Math.random() < 0.2) {
      seat.classList.add("booked");
      seat.style.pointerEvents = "none";
    }
    
    seat.addEventListener("click", function() {
      if (!this.classList.contains("booked")) {
        this.classList.toggle("selected");
        updateSeatCount();
        updatePrice();
      }
    });
    
    seatsContainer.appendChild(seat);
  }
}

function updateSeatCount() {
  const selectedSeats = document.querySelectorAll(".seat.selected");
  const selectedSeatIds = Array.from(selectedSeats).map(seat => seat.dataset.seatId);
  
  const seatCountInput = document.querySelector("input[name='seats']");
  if (seatCountInput) {
    seatCountInput.value = selectedSeats.length || 1;
  }
  
  // Store selected seat IDs in hidden input
  const seatIdsInput = document.querySelector("input[name='selected_seat_ids']");
  if (seatIdsInput) {
    seatIdsInput.value = selectedSeatIds.join(",");
  }
}

// ============================================
// PRICE CALCULATION
// ============================================

function initializePriceCalculation() {
  const seatTypeSelect = document.querySelector("select[name='seat_type']");
  if (!seatTypeSelect) return;

  seatTypeSelect.addEventListener("change", updatePrice);
}

function updatePrice() {
  const prices = {
    "standard": 150,
    "premium": 250,
    "recliner": 350
  };
  
  const seatType = document.querySelector("select[name='seat_type']")?.value || "standard";
  const seats = parseInt(document.querySelector("input[name='seats']")?.value || 1);
  
  const pricePerSeat = prices[seatType] || prices["standard"];
  const total = pricePerSeat * seats;
  
  const totalElement = document.querySelector(".total-price");
  if (totalElement) {
    totalElement.textContent = `₹${total}`;
  }
}

// ============================================
// SEARCH FUNCTIONALITY
// ============================================

function initializeSearchFunctionality() {
  const searchInput = document.querySelector("input[data-search-input]");
  if (!searchInput) return;

  searchInput.addEventListener("input", function() {
    const query = this.value.toLowerCase();
    const movieCards = document.querySelectorAll(".movie-card");
    
    movieCards.forEach(card => {
      const title = card.querySelector(".movie-title")?.textContent.toLowerCase() || "";
      const genre = card.querySelector(".movie-genre")?.textContent.toLowerCase() || "";
      
      if (title.includes(query) || genre.includes(query)) {
        card.style.display = "";
        card.style.animation = "fadeIn 0.3s ease";
      } else {
        card.style.display = "none";
      }
    });
  });
}

// ============================================
// THEME TOGGLE
// ============================================

function initializeThemeToggle() {
  const themeToggle = document.querySelector(".theme-toggle");
  if (!themeToggle) return;

  const savedTheme = localStorage.getItem("theme") || "dark";
  applyTheme(savedTheme);

  themeToggle.addEventListener("click", function() {
    const currentTheme = document.documentElement.getAttribute("data-theme") || "dark";
    const newTheme = currentTheme === "dark" ? "light" : "dark";
    applyTheme(newTheme);
    localStorage.setItem("theme", newTheme);
  });
}

function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  
  if (theme === "light") {
    document.documentElement.style.setProperty("--dark-bg", "#f5f5f5");
    document.documentElement.style.setProperty("--darker-bg", "#ffffff");
    document.documentElement.style.setProperty("--card-bg", "rgba(240, 240, 240, 0.9)");
    document.documentElement.style.setProperty("--text-light", "#1a1a1a");
    document.documentElement.style.setProperty("--text-muted", "#666666");
  } else {
    // Dark theme (default)
    document.documentElement.style.setProperty("--dark-bg", "#0a0e27");
    document.documentElement.style.setProperty("--darker-bg", "#050810");
    document.documentElement.style.setProperty("--card-bg", "rgba(15, 25, 50, 0.8)");
    document.documentElement.style.setProperty("--text-light", "#e0e0e0");
    document.documentElement.style.setProperty("--text-muted", "#a0a0a0");
  }
}

// ============================================
// NOTIFICATION CENTER
// ============================================

function initializeNotificationCenter() {
  const notificationBtn = document.getElementById("notification-toggle");
  const notificationBtnGuest = document.getElementById("notification-toggle-guest");
  const mobileNotificationBtn = document.getElementById("mobile-notification-toggle");
  const mobileNotificationBtnGuest = document.getElementById("mobile-notification-toggle-guest");
  const notificationPanel = document.getElementById("notification-panel");
  
  // Desktop notification toggle
  if (notificationBtn) {
    notificationBtn.addEventListener("click", function(e) {
      e.stopPropagation();
      toggleNotificationPanel();
    });
  }
  
  if (notificationBtnGuest) {
    notificationBtnGuest.addEventListener("click", function(e) {
      e.stopPropagation();
      toggleNotificationPanel();
    });
  }
  
  // Mobile notification toggle
  if (mobileNotificationBtn) {
    mobileNotificationBtn.addEventListener("click", function(e) {
      e.stopPropagation();
      toggleNotificationPanel();
    });
  }
  
  if (mobileNotificationBtnGuest) {
    mobileNotificationBtnGuest.addEventListener("click", function(e) {
      e.stopPropagation();
      toggleNotificationPanel();
    });
  }
  
  // Close notification panel when clicking outside
  document.addEventListener("click", function(e) {
    if (notificationPanel && !notificationPanel.contains(e.target)) {
      notificationPanel.classList.remove("active");
    }
  });
  
  // Prevent closing when clicking inside panel
  if (notificationPanel) {
    notificationPanel.addEventListener("click", function(e) {
      e.stopPropagation();
    });
  }
  
  // Update notification badge count
  updateNotificationBadge();
}

function toggleNotificationPanel() {
  const notificationPanel = document.getElementById("notification-panel");
  if (notificationPanel) {
    notificationPanel.classList.toggle("active");
  }
}

function dismissNotification(button) {
  const notificationItem = button.closest(".notification-item");
  if (notificationItem) {
    notificationItem.classList.add("dismissed");
    setTimeout(() => {
      notificationItem.remove();
      updateNotificationBadge();
      
      // Check if no notifications left
      const notificationList = document.getElementById("notification-list");
      if (notificationList && notificationList.children.length === 0) {
        showEmptyNotificationState();
      }
    }, 300);
  }
}

function clearAllNotifications() {
  const notificationList = document.getElementById("notification-list");
  if (notificationList) {
    const items = notificationList.querySelectorAll(".notification-item");
    items.forEach((item, index) => {
      setTimeout(() => {
        item.classList.add("dismissed");
        setTimeout(() => {
          item.remove();
          if (index === items.length - 1) {
            updateNotificationBadge();
            showEmptyNotificationState();
          }
        }, 300);
      }, index * 50);
    });
  }
}

function updateNotificationBadge() {
  const notificationList = document.getElementById("notification-list");
  const badges = document.querySelectorAll(".notification-badge");
  
  if (notificationList) {
    const count = notificationList.querySelectorAll(".notification-item").length;
    badges.forEach(badge => {
      if (count > 0) {
        badge.textContent = count;
        badge.style.display = "block";
      } else {
        badge.style.display = "none";
      }
    });
  }
}

function showEmptyNotificationState() {
  const notificationList = document.getElementById("notification-list");
  if (notificationList) {
    notificationList.innerHTML = `
      <div class="notification-empty">
        <i class="fas fa-bell-slash"></i>
        <p style="margin-top: 1rem; font-weight: 600;">No Notifications</p>
        <p style="font-size: 0.9rem; opacity: 0.8;">You're all caught up!</p>
      </div>
    `;
  }
}

// Add new notification (can be called from anywhere)
function addNotification(type, title, message) {
  const notificationList = document.getElementById("notification-list");
  if (!notificationList) return;
  
  // Remove empty state if exists
  const emptyState = notificationList.querySelector(".notification-empty");
  if (emptyState) {
    emptyState.remove();
  }
  
  const iconMap = {
    booking: "fa-ticket-alt",
    offer: "fa-tag",
    new: "fa-star",
    info: "fa-info-circle"
  };
  
  const notificationHTML = `
    <div class="notification-item" data-type="${type}">
      <div class="notification-icon ${type}-icon">
        <i class="fas ${iconMap[type] || 'fa-bell'}"></i>
      </div>
      <div class="notification-content">
        <div class="notification-title">${title}</div>
        <p class="notification-message">${message}</p>
        <span class="notification-time">Just now</span>
      </div>
      <button class="dismiss-btn" onclick="dismissNotification(this)">
        <i class="fas fa-times"></i>
      </button>
    </div>
  `;
  
  notificationList.insertAdjacentHTML("afterbegin", notificationHTML);
  updateNotificationBadge();
  
  // Show a brief animation
  const newItem = notificationList.firstElementChild;
  newItem.style.animation = "slideDown 0.3s ease-out";
}

// ============================================
// FORM VALIDATION
// ============================================

function initializeFormValidation() {
  const forms = document.querySelectorAll("form");
  
  forms.forEach(form => {
    form.addEventListener("submit", function(e) {
      const inputs = this.querySelectorAll("input[required], select[required], textarea[required]");
      let isValid = true;

      inputs.forEach(input => {
        if (!input.value.trim()) {
          isValid = false;
          input.style.borderColor = "var(--error)";
          input.addEventListener("focus", function() {
            this.style.borderColor = "var(--primary-color)";
          });
        }
      });

      if (!isValid) {
        e.preventDefault();
        showNotification("Please fill all required fields", "error");
      }
    });
  });
}

// ============================================
// NOTIFICATION SYSTEM
// ============================================

function showNotification(message, type = "info") {
  const notification = document.createElement("div");
  notification.className = `alert alert-${type}`;
  notification.innerHTML = `
    <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'}"></i>
    <span>${message}</span>
    <button class="close-btn">&times;</button>
  `;
  
  const container = document.querySelector(".main-content") || document.body;
  container.insertBefore(notification, container.firstChild);
  
  const closeBtn = notification.querySelector(".close-btn");
  closeBtn.addEventListener("click", () => {
    notification.style.animation = "slideUp 0.3s ease";
    setTimeout(() => notification.remove(), 300);
  });
  
  setTimeout(() => {
    notification.style.animation = "slideUp 0.3s ease";
    setTimeout(() => notification.remove(), 300);
  }, 5000);
}

// ============================================
// ANIMATIONS
// ============================================

const style = document.createElement("style");
style.textContent = `
  @keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
  }
  @keyframes slideUp {
    to { 
      opacity: 0; 
      transform: translateY(-20px); 
    }
  }
`;
document.head.appendChild(style);

// ============================================
// LAZY LOAD IMAGES
// ============================================

document.addEventListener("DOMContentLoaded", function() {
  const images = document.querySelectorAll("img[data-src]");
  
  const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const img = entry.target;
        img.src = img.dataset.src;
        img.removeAttribute("data-src");
        observer.unobserve(img);
      }
    });
  });
  
  images.forEach(img => imageObserver.observe(img));
});

// ============================================
// HAMBURGER MENU TOGGLE
// ============================================

function initializeHamburgerMenu() {
  const hamburgerToggle = document.getElementById("hamburger-toggle");
  const mobileMenu = document.getElementById("mobile-menu");
  
  if (hamburgerToggle && mobileMenu) {
    hamburgerToggle.addEventListener("click", function(e) {
      e.stopPropagation();
      mobileMenu.classList.toggle("active");
      hamburgerToggle.classList.toggle("active");
    });
    
    // Close mobile menu when clicking outside
    document.addEventListener("click", function(e) {
      if (!mobileMenu.contains(e.target) && !hamburgerToggle.contains(e.target)) {
        mobileMenu.classList.remove("active");
        hamburgerToggle.classList.remove("active");
      }
    });
    
    // Close mobile menu when clicking on a link
    const mobileMenuItems = mobileMenu.querySelectorAll(".mobile-menu-item");
    mobileMenuItems.forEach(item => {
      item.addEventListener("click", function() {
        mobileMenu.classList.remove("active");
        hamburgerToggle.classList.remove("active");
      });
    });
  }
}

/* ============================================
   USER AVATAR DROPDOWN (MOBILE)
   ============================================ */

function initializeUserAvatar() {
  const userAvatarBtn = document.getElementById("user-avatar-toggle");
  const userAvatarDropdown = document.getElementById("user-avatar-dropdown");
  
  if (!userAvatarBtn || !userAvatarDropdown) return;
  
  // Toggle dropdown on button click
  userAvatarBtn.addEventListener("click", function(e) {
    e.stopPropagation();
    userAvatarDropdown.classList.toggle("active");
  });
  
  // Close dropdown when clicking outside
  document.addEventListener("click", function(e) {
    if (!userAvatarBtn.contains(e.target) && !userAvatarDropdown.contains(e.target)) {
      userAvatarDropdown.classList.remove("active");
    }
  });
  
  // Close dropdown when clicking on a link
  const avatarDropdownItems = userAvatarDropdown.querySelectorAll(".avatar-dropdown-item");
  avatarDropdownItems.forEach(item => {
    item.addEventListener("click", function() {
      userAvatarDropdown.classList.remove("active");
    });
  });
}
