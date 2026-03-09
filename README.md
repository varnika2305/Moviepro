# 🎬 Movie Magic - Online Movie Booking System

A modern, futuristic movie booking application built with Flask and MongoDB. Experience seamless cinematic booking with stunning UI, complete payment integration, and comprehensive features!

## ✨ Features

### Core Features
- 🔐 **User Authentication** - Secure login and registration with password hashing
- 🎬 **Browse Movies** - Discover a curated collection of movies with ratings and descriptions
- 🎫 **Book Tickets** - Easy ticket booking with seat selection and pricing
- 💺 **Seat Selection** - Visual seat map with different seat types (Standard, Premium, Recliner)
- 💰 **Dynamic Pricing** - Different prices based on seat types
- 📧 **Email Notifications** - Automatic booking confirmation emails
- 👤 **User Profile** - View booking history and manage bookings
- ⭐ **Movie Reviews** - Read and write reviews with ratings
- 🔍 **Search & Filter** - Find movies by title or genre

### 🆕 New Payment Features
- 💳 **UPI Payment Integration** - Complete UPI payment system
- 📱 **QR Code Payments** - Auto-generated UPI QR codes for instant payments
- 🏦 **UPI ID Transfer** - Direct UPI ID payment option
- 🧾 **Payment History** - Track all transactions with detailed receipts
- ✅ **Payment Confirmation** - Real-time payment status and email confirmations
- 🔒 **Secure Processing** - Safe and encrypted payment handling
- 📊 **Transaction Tracking** - Complete payment audit trail

### UI/UX Enhancements
- 🌌 **Futuristic Design** - Modern glassmorphism effect with gradient backgrounds
- 🎨 **Dark/Light Theme** - Toggle between themes with smooth transitions
- 🔔 **Notification Center** - Real-time notifications with elegant dropdown
- 🎯 **Enhanced Navigation** - Icon-based navbar with smooth animations and hover effects
- 📱 **Fully Responsive** - Works seamlessly on desktop, tablet, and mobile
- ✨ **Smooth Animations** - Elegant transitions and hover effects
- ⚡ **Interactive Elements** - Real-time form validation and price calculation
- 🎭 **Movie Details Page** - Comprehensive movie information with reviews
- 📊 **Profile Dashboard** - User statistics, booking management, and payment history

## 🛠️ Tech Stack

- **Backend**: Flask (Python 3.8+)
- **Database**: MongoDB
- **Frontend**: HTML5, CSS3, JavaScript
- **Email**: Flask-Mail with SMTP
- **Security**: Werkzeug password hashing
- **Payment**: QR Code generation with qrcode library
- **Styling**: Modern CSS with CSS Variables, Gradients, and Animations

## 📋 Requirements

```
Flask==3.0.0
Flask-Mail==0.9.1
pymongo==4.6.1
Werkzeug==3.0.1
qrcode==7.4.2
pillow==10.0.0
requests==2.31.0
```

## 🚀 Installation & Setup

### 1. Prerequisites
- Python 3.8 or higher
- MongoDB running locally or cloud connection
- Git

### 2. Clone Repository
```bash
git clone <repository-url>
cd movie_magic
```

### 3. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment

Update `config.py`:
```python
MONGO_URI = "mongodb://localhost:27017/"
EMAIL_USER = "your-email@gmail.com"
EMAIL_PASS = "your-app-password"  # Use app-specific password for Gmail
```

### 6. Run Application
```bash
python app.py
```

Visit: `http://localhost:5000`

## 📁 Project Structure

```
movie_magic/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── models/
│   └── user_model.py    # User database model
├── static/
│   ├── css/
│   │   └── style.css     # Main stylesheet (futuristic UI)
│   ├── js/
│   │   └── script.js     # Frontend JavaScript
│   └── images/
│       └── (placeholders)
└── templates/
    ├── base.html         # Base template with navbar/footer
    ├── login.html        # Login page
    ├── signup.html       # Registration page
    ├── movies.html       # Movie listing page
    ├── movie_detail.html # Movie details & reviews
    ├── booking.html      # Seat selection & checkout
    ├── confirmation.html # Booking confirmation
    └── profile.html      # User profile & history
```

## 🎯 Key Endpoints

### Authentication
- `GET /signup` - Sign up page
- `POST /signup` - Create new account
- `GET /login` - Login page
- `POST /login` - Authenticate user
- `POST /logout` - Logout user

### Movies & Browsing
- `GET /` - Redirect to login/movies
- `GET /movies` - Browse all movies (with search)
- `GET /movie/<title>` - View movie details & reviews

### Booking
- `GET /booking/<movie_title>` - Booking page with seat selection
- `POST /booking` - Confirm and create booking
- `POST /review/<movie_title>` - Add movie review

### User
- `GET /profile` - User profile & booking history
- `GET /api/theaters/<district>` - Get theaters for district (API)

## 💡 Usage Guide

### 1. Sign Up
- Click "Sign Up" link on login page
- Fill in name, email, and password
- Create account and login

### 2. Browse Movies
- View all available movies in grid layout
- Use search to filter by title or genre
- Click "View Details" to see full movie information
- Read and write reviews

### 3. Book Tickets
- Click "Book Now" on any movie
- Select district and theater
- Choose show time
- Select seats from visual seat map
- Choose seat type (pricing varies)
- Review total price
- Confirm booking

### 4. Manage Bookings
- Go to your profile
- View all past and upcoming bookings
- Cancel bookings (within 24 hours)
- Download ticket confirmation

## 🎨 Color Scheme

- **Primary**: Cyan (#00d4ff) - Main accent
- **Secondary**: Pink (#ff006e) - Alternative accent
- **Tertiary**: Purple (#8338ec) - Gradients
- **Success**: Green (#00ff88) - Confirmations
- **Error**: Red (#ff3366) - Errors
- **Dark BG**: #0a0e27 - Main background

## 🔒 Security Features

- Password hashing with Werkzeug
- Session management
- CSRF protection ready
- MongoDB injection prevention
- Secure email handling

## 📧 Email Configuration

### Gmail Setup (Recommended)
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use app password in config.py
4. Update `EMAIL_USER` and `EMAIL_PASS`

### Gmail SMTP Settings
- Server: smtp.gmail.com
- Port: 587
- TLS: Enabled

## 🐛 Troubleshooting

### MongoDB Connection Error
```
Error: Could not connect to MongoDB
Solution: Ensure MongoDB is running
Command: mongod
```

### Email Not Sending
```
Error: SMTPAuthenticationError
Solution: 
- Check email credentials in config.py
- Use app-specific password for Gmail
- Enable "Less secure apps" if using regular password
```

### Template Not Found
```
Error: TemplateNotFound
Solution: Ensure all .html files are in templates/ folder
```

## 🚀 Future Enhancements

- [ ] Payment gateway integration (Stripe/Razorpay)
- [ ] Admin dashboard for movie management
- [ ] Seat hold functionality
- [ ] Referral system
- [ ] Wishlist feature
- [ ] SMS notifications
- [ ] Mobile app (React Native)
- [ ] Live theater availability
- [ ] Coupon/discount codes
- [ ] Multi-language support

## 👥 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to branch
5. Submit pull request

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created with ❤️ for cinema enthusiasts

## 📞 Support

For issues and questions:
- Email: support@moviemagic.com
- GitHub Issues: [Project Issues]

---

**Enjoy booking your favorite movies with Movie Magic! 🎬🍿**

Made with ❤️ in 2026
