# Movie Magic - Payment System Setup Guide

## 🎉 New Features Added

### 1. **Enhanced Navigation Bar**
- Attractive icons for all navigation items
- Improved hover effects with smooth animations
- Enhanced gradient border and backdrop blur
- Better mobile responsiveness
- Clean, modern design with Font Awesome icons

### 2. **Complete UPI Payment System**
- **UPI QR Code Payment**: Auto-generated QR codes for quick payments
- **UPI ID Payment**: Direct UPI ID transfer option
- **Payment Tracking**: Full payment history with transaction IDs
- **Multiple Payment Methods**: Support for various UPI apps

### 3. **Payment Features**
- Real-time QR code generation using qrcode library
- Secure payment processing
- Transaction ID tracking
- Payment confirmation emails
- Payment receipt download option

### 4. **Enhanced User Profile**
- Payment history section with detailed transaction info
- Booking status tracking (pending/confirmed)
- Visual payment status badges
- Download receipts functionality
- Improved layout with grid system

## 🚀 Setup Instructions

### 1. Install Required Packages
```bash
pip install -r requirements.txt
```

### 2. Configure UPI Payment
Edit `app.py` and update the UPI ID on line 280:
```python
upi_id = "yourname@upi"  # Replace with your actual UPI ID
```

### 3. Start MongoDB
Ensure MongoDB is running on `localhost:27017`

### 4. Run the Application
```bash
python app.py
```

### 5. Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

## 💳 Payment Flow

1. **Select Movie**: Browse movies and click "Book Now"
2. **Choose Details**: Select district, theater, show time, and seats
3. **Payment Page**: 
   - Scan QR code with any UPI app (GPay, PhonePe, Paytm, etc.)
   - OR use UPI ID for direct transfer
   - Enter transaction ID (optional but recommended)
4. **Confirm Payment**: Click "Confirm Payment" button
5. **Booking Confirmed**: Receive confirmation email with ticket details

## 📱 UPI Payment Methods Supported

- **Google Pay (GPay)**
- **PhonePe**
- **Paytm**
- **BHIM**
- **Amazon Pay**
- Any UPI-enabled app

## 🔒 Security Features

- Secure payment data handling
- Transaction ID verification
- Email confirmation for all payments
- Payment status tracking
- Encrypted data transmission

## 📧 Email Notifications

Users receive detailed emails for:
- Payment confirmation
- Booking details
- Transaction ID
- Payment date and time

## 🎨 UI Enhancements

### Navigation Bar
- Modern gradient design
- Icon-based navigation
- Smooth hover animations
- Theme toggle with sliding indicator
- Notification center

### Payment Page
- Split-screen layout
- Booking summary on left
- Payment options on right
- Visual payment method cards
- QR code display
- Copy-to-clipboard functionality

### Profile Page
- User statistics dashboard
- Tabbed booking history
- Payment transaction list
- Status badges (confirmed/pending)
- Download options

## 📝 Database Collections

### 1. **bookings**
```javascript
{
  email: String,
  name: String,
  movie_title: String,
  district: String,
  theater: String,
  show_time: String,
  seats: Number,
  seat_type: String,
  total_amount: Number,
  booking_date: Date,
  status: String  // "pending_payment" or "confirmed"
}
```

### 2. **payments**
```javascript
{
  booking_id: String,
  email: String,
  amount: Number,
  payment_method: String,
  transaction_id: String,
  status: String,  // "completed"
  payment_date: Date
}
```

## 🛠️ Customization

### Change UPI ID
File: `app.py` (line 280)
```python
upi_id = "moviemagic@upi"  # Change this to your UPI ID
```

### Modify Ticket Prices
File: `app.py` (lines 123-127)
```python
PRICES = {
    "standard": 150,
    "premium": 250,
    "recliner": 350
}
```

### Update Color Theme
File: `static/css/style.css` (lines 6-20)
```css
:root {
  --primary-color: #00d4ff;    /* Customize colors */
  --secondary-color: #ff006e;
  --tertiary-color: #8338ec;
  /* ... more variables ... */
}
```

## 🐛 Troubleshooting

### QR Code Not Displaying
- Ensure `qrcode` and `pillow` packages are installed
- Check if the UPI ID is properly configured

### Payment Not Processing
- Verify MongoDB is running
- Check if `payments` collection exists
- Ensure email credentials are configured in `config.py`

### Styles Not Loading
- Clear browser cache
- Check if CSS files are in `static/css/` folder
- Verify both `style.css` and `payment-profile.css` are present

## 📞 Support

For issues or questions, check:
- MongoDB connection in `config.py`
- Email configuration in `config.py`
- Python dependencies in `requirements.txt`

## ✅ Testing Checklist

- [ ] User can view movies list
- [ ] Booking form accepts all inputs
- [ ] Payment page displays correctly
- [ ] QR code generates properly
- [ ] Payment confirmation works
- [ ] Email notifications sent
- [ ] Profile shows booking history
- [ ] Payment history displays
- [ ] Theme toggle works
- [ ] Mobile responsive design

## 🎯 Next Steps

Consider adding:
- Razorpay/Stripe integration for card payments
- Booking cancellation with refunds
- Seat selection grid
- Movie recommendations
- User reviews and ratings
- Admin dashboard
- Analytics and reports

---

**Note**: This is a demonstration project. For production use, implement proper payment gateway integration (Razorpay, Stripe, PayU, etc.) and security measures.

**UPI Payment**: The QR code and UPI ID payment methods are for demonstration. In production, integrate with a certified payment gateway that handles UPI payments securely.

---

## 🌟 Features Summary

✅ Complete end-to-end movie booking system
✅ UPI payment integration with QR code
✅ Payment history tracking
✅ Email confirmations
✅ Enhanced UI/UX with modern design
✅ Dark/Light theme support
✅ Mobile-responsive layout
✅ Notification system
✅ User profile dashboard

**Enjoy your Movie Magic experience! 🎬🍿**
