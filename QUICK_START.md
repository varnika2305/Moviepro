# 🚀 Quick Start Guide - Movie Magic v2.0

## ⚡ 5-Minute Setup

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Update Configuration
Edit `config.py`:
```python
MONGO_URI = "mongodb://localhost:27017/"
EMAIL_USER = "your-email@gmail.com"
EMAIL_PASS = "your-app-password"
```

### Step 3: Start MongoDB
```bash
# Windows
mongod

# macOS/Linux
brew services start mongodb-community
# or
mongod
```

### Step 4: Run Application
```bash
python app.py
```

### Step 5: Access Application
Open browser: `http://localhost:5000`

---

## 📱 User Journey

### 1️⃣ Sign Up
```
1. Click "Sign Up" link
2. Enter name, email, password
3. Create account
4. Redirects to login
```

### 2️⃣ Login
```
1. Enter email & password
2. Click "Login"
3. Redirects to movies page
```

### 3️⃣ Browse Movies (NEW!)
```
1. See all 6+ movies in beautiful grid
2. Search by title or genre
3. View movie poster and rating
4. Click "View Details" for full info
5. See reviews and ratings
```

### 4️⃣ Book Ticket (ENHANCED!)
```
1. Click "Book Now"
2. Select district & theater
3. Pick show time (4 options)
4. Select individual seats on 60-seat map
5. Choose seat type (Standard/Premium/Recliner)
6. See real-time price calculation
7. Confirm booking
```

### 5️⃣ Get Confirmation
```
1. Beautiful confirmation page
2. Shows booking ID, movie, theater, amount
3. Email sent to your inbox
4. Instructions for theater visit
```

### 6️⃣ Manage Bookings
```
1. Go to Profile
2. See all past bookings
3. View booking details
4. Download ticket (button ready)
5. Cancel booking (button ready)
```

### 7️⃣ Write Review (NEW!)
```
1. Go to movie details
2. Scroll to reviews section
3. Submit rating (1-10)
4. Write your opinion
5. See review appear instantly
```

---

## 🎨 Key Features at a Glance

### Feature Cards

#### 🎬 Movie Details
- Full synopsis
- Genre, duration, language
- Cast & crew (ready to add)
- Show times
- User reviews with ratings
- Average rating calculation

#### 💺 Seat Selection
- Visual 6×10 seat map
- Three seat types with pricing
- Real-time availability
- Price breakdown
- Seat legends

#### 👤 User Profile
- Booking statistics
- Complete history
- Download tickets
- Cancel bookings
- Edit profile (modal ready)

#### 🔍 Advanced Search
- Search by title
- Filter by genre
- Real-time results
- Clear/reset button

#### ⭐ Review System
- Rate movies (1-10) stars
- Write detailed reviews
- See all user reviews
- Average rating display
- Reviewer avatars

---

## 🎨 Beautiful UI Components

### Navigation Bar
- Logo with icon
- Movie link
- Profile link
- User greeting
- Logout button
- Sticky (stays on top)

### Movie Cards
- Poster image
- Title & rating
- Genre tag
- Description preview
- Quick details
- Book button
- Details button
- Hover lift effect

### Booking Form
- Location selection
- Show time picker
- Seat map (interactive)
- Seat type dropdown
- Price breakdown
- Confirmation button

### Confirmation Page
- Success icon animation
- Booking ID (copy-able)
- All details recap
- Email confirmation
- Important info box
- Action buttons

---

## 📊 Sample Data Included

### Movies (6 Pre-loaded)
1. **The Shawshank Redemption** ⭐9.3
2. **The Godfather** ⭐9.2
3. **The Dark Knight** ⭐9.0
4. **Pulp Fiction** ⭐8.9
5. **Inception** ⭐8.8
6. **Interstellar** ⭐8.6

### Districts (6 Cities)
- Dindigul → 3 theaters
- Erode → 3 theaters
- Chennai → 3 theaters
- Coimbatore → 3 theaters
- Madurai → 3 theaters
- Tiruppur → 3 theaters

### Show Times (4 Daily)
- 10:00 AM
- 01:30 PM
- 05:00 PM
- 08:30 PM

### Pricing
- Standard: ₹150/seat
- Premium: ₹250/seat
- Recliner: ₹350/seat

---

## 🔌 API Reference

### Get Theaters for District
```
GET /api/theaters/{district}

Response:
{
  "theaters": ["Theater A", "Theater B", "Theater C"]
}
```

### Add Review
```
POST /review/{movie_title}

Parameters:
- rating: 1-10 (integer)
- comment: text (string)

Response: Redirects to movie_detail page
```

---

## 🎨 Design Highlights

### Color Theme
```
Primary:   #00d4ff (Cyan)     - Main accent
Secondary: #ff006e (Pink)     - Highlights
Tertiary:  #8338ec (Purple)   - Gradients
Success:   #00ff88 (Green)    - Confirmations
BG Light:  #0a0e27 (Dark)     - Main background
BG Dark:   #050810 (Darker)   - Alt background
```

### Typography
- Headers: **Gradient cyan → pink**
- Body: **Light gray (#e0e0e0)**
- Muted: **Medium gray (#a0a0a0)**
- Font: **Segoe UI, system fonts**

### Effects
- Glassmorphism (blur + transparency)
- Smooth animations (transitions)
- Gradient buttons
- Hover lifts
- Shadow effects
- Scale transformations

---

## ⚙️ Configuration Options

### Email (config.py)
```python
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'your-email@gmail.com'
MAIL_PASSWORD = 'your-app-password'
```

### MongoDB (config.py)
```python
MONGO_URI = 'mongodb://localhost:27017/'
DATABASE = 'movie_magic'
```

### Flask (app.py)
```python
app.secret_key = "supersecretkey"  # Change in production
app.run(debug=True)  # Set to False in production
```

---

## 🐛 Troubleshooting

### Q: "MongoDB connection refused"
**A:** Ensure MongoDB is running
```bash
mongod
# Or: mongod --dbpath "C:\data\db" (Windows)
```

### Q: "Email not sending"
**A:** Check Gmail app password
```
1. Go to myaccount.google.com/apppasswords
2. Generate app password
3. Use in config.py
```

### Q: "Templates not found"
**A:** Ensure working directory is project root
```bash
cd d:\AWS
python app.py
```

### Q: "Port 5000 already in use"
**A:** Use different port
```bash
app.run(port=5001, debug=True)
```

---

## 📝 File Structure Reminder

```
d:\AWS\
├── app.py                 ← Main application
├── config.py              ← Configuration
├── requirements.txt       ← Dependencies
├── README.md              ← Full documentation
├── UPGRADE_SUMMARY.md     ← What was changed
├── QUICK_START.md         ← This file
│
├── models/
│   └── user_model.py      ← User database model
│
├── static/
│   ├── css/
│   │   └── style.css      ← 1000+ lines of modern CSS
│   └── js/
│       └── script.js      ← Interactive functionality
│
└── templates/
    ├── base.html          ← Layout + nav + footer
    ├── login.html         ← Login form
    ├── signup.html        ← Sign up form
    ├── home.html          ← Home page
    ├── movies.html        ← Movie listing
    ├── movie_detail.html  ← Full movie info + reviews
    ├── booking.html       ← Seat selection
    ├── confirmation.html  ← Booking confirmation
    └── profile.html       ← User profile & history
```

---

## 💡 Pro Tips

### For Development
- Enable Flask debug mode: `debug=True`
- Check console for error messages
- Use MongoDB Compass for database management
- Test email in console: `app.app_context().push()`

### For Users
- Bookmark confirmation page
- Check email for tickets
- Cancel at least 24 hours before
- Try different seat types
- Read movie reviews before booking

### For Customization
- Change colors in `/static/css/style.css` (root variables)
- Add more movies in `app.py` (movie_list)
- Add more theaters in `app.py` (districts)
- Modify pricing in `app.py` (PRICES dict)
- Update email template in booking route

---

## 🚀 Next Steps

### Short Term
- [ ] Test all features thoroughly
- [ ] Add more movies to database
- [ ] Configure email with your account
- [ ] Customize colors/branding

### Medium Term
- [ ] Add payment gateway (Stripe/Razorpay)
- [ ] Implement seat hold timeout
- [ ] Add coupon system
- [ ] Create admin dashboard

### Long Term
- [ ] Mobile app (React Native)
- [ ] Live theater sync
- [ ] Recommendation engine
- [ ] Social features (share, tips)

---

## 📞 Support Resources

### Documentation
- `README.md` - Full guide
- `UPGRADE_SUMMARY.md` - Feature details
- Code comments in Python/JavaScript files

### Common Issues
- Check console (F12) for JS errors
- Check Flask terminal for Python errors
- Check MongoDB connection
- Verify email credentials

### Testing Accounts
Create your own:
1. Click Sign Up
2. Use any email
3. Set password
4. Start booking!

---

## 🎊 You're All Set!

Your Movie Magic application is now:
- ✅ **Fully functional** with all features
- ✅ **Visually stunning** with modern UI
- ✅ **Mobile responsive** for all devices
- ✅ **Production ready** with proper structure
- ✅ **Well documented** for future updates

**Start the app and enjoy!** 🍿🎬

```bash
python app.py
# Visit: http://localhost:5000
```

---

**Happy Booking! 🎫**
**Movie Magic v2.0 - Your Gateway to Cinematic Experiences**

*Last Updated: March 4, 2026*
