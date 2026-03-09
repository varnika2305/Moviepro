# 🎬 Movie Magic - System Architecture & Flow

## 📊 Application Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         MOVIE MAGIC                              │
│                    Movie Booking System                          │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                      FRONTEND LAYER                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   HTML5      │  │    CSS3      │  │  JavaScript  │          │
│  │  Templates   │  │   Styling    │  │   Scripts    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│                                                                   │
│  • Jinja2 Templating    • CSS Variables    • DOM Manipulation   │
│  • Dynamic Content      • Animations       • Form Validation     │
│  • Template Inheritance • Responsive       • Event Handling      │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────────┐
│                       BACKEND LAYER                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Flask Application                       │  │
│  │                      (app.py)                             │  │
│  ├──────────────────────────────────────────────────────────┤  │
│  │                                                            │  │
│  │  Authentication     │  Booking        │  Payment          │  │
│  │  • Sign Up          │  • Browse       │  • QR Code        │  │
│  │  • Login            │  • Book         │  • UPI ID         │  │
│  │  • Logout           │  • Confirm      │  • Process        │  │
│  │  • Session          │  • Review       │  • Track          │  │
│  │                                                            │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────────┐
│                      DATABASE LAYER                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                     MongoDB                               │  │
│  ├──────────────────────────────────────────────────────────┤  │
│  │                                                            │  │
│  │  ┌─────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐  │  │
│  │  │  users  │  │ bookings │  │ payments │  │ reviews │  │  │
│  │  └─────────┘  └──────────┘  └──────────┘  └─────────┘  │  │
│  │                                                            │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SERVICES                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────┐         ┌──────────────┐                      │
│  │  Email SMTP  │         │   TMDB API   │                      │
│  │  (Optional)  │         │  (Optional)  │                      │
│  └──────────────┘         └──────────────┘                      │
│                                                                   │
│  • Confirmation Emails    • Movie Data                           │
│  • Payment Receipts       • Poster Images                        │
│  • Notifications          • Movie Details                        │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Complete User Flow

### 1. Guest User Flow
```
START
  ↓
[Home Page]
  ↓
[Sign Up] ──→ [Create Account] ──→ [Login]
  ↓
[Movies Page]
  ↓
(Continue as Logged In User)
```

### 2. Movie Browsing & Booking Flow
```
[Movies Page]
  ↓
[Search/Filter] ──→ [Movie List]
  ↓
[Select Movie]
  ↓
[Movie Detail Page]
  ├─→ [Read Reviews]
  ├─→ [Add Review]
  └─→ [Book Now]
        ↓
[Booking Form]
  ├─→ Select District
  ├─→ Select Theater
  ├─→ Select Show Time
  ├─→ Select Seats
  └─→ Select Seat Type
        ↓
[Submit Booking]
  ↓
(Continue to Payment)
```

### 3. Payment & Confirmation Flow
```
[Payment Page]
  ↓
┌─────────────────────────────┐
│  Choose Payment Method:     │
│  ○ UPI QR Code (Recommended)│
│  ○ UPI ID Transfer          │
└─────────────────────────────┘
  ↓
┌─────────────────────┐    ┌──────────────────────┐
│  UPI QR Code        │ OR │  UPI ID Transfer     │
│  • Scan QR          │    │  • Copy UPI ID       │
│  • Pay with any UPI │    │  • Enter TXN ID      │
└─────────────────────┘    └──────────────────────┘
  ↓
[Confirm Payment]
  ↓
[Process Payment]
  ├─→ Create Payment Record
  ├─→ Update Booking Status
  ├─→ Update User Stats
  └─→ Send Email Confirmation
        ↓
[Confirmation Page]
  ├─→ Display Booking Details
  ├─→ Display Payment Details
  └─→ Show Success Message
        ↓
[Profile] or [Browse More]
```

### 4. Profile & History Flow
```
[Profile Page]
  ↓
┌──────────────────────────────┐
│  User Dashboard              │
│  • User Info & Avatar        │
│  • Statistics                │
│  • Edit Profile Button       │
└──────────────────────────────┘
  ↓
┌──────────────────────────────┐
│  Booking History             │
│  • List of all bookings      │
│  • Status badges             │
│  • Download Tickets          │
│  • Cancel Bookings           │
└──────────────────────────────┘
  ↓
┌──────────────────────────────┐
│  Payment History (NEW)       │
│  • List of all payments      │
│  • Transaction details       │
│  • Payment method            │
│  • Download Receipts         │
└──────────────────────────────┘
```

## 🔐 Authentication Flow

```
┌────────────────────────────────────────────────────────────┐
│                    AUTHENTICATION                          │
└────────────────────────────────────────────────────────────┘

NEW USER                                EXISTING USER
    ↓                                          ↓
[Sign Up Page]                           [Login Page]
    ↓                                          ↓
Enter Details                            Enter Credentials
• Name                                   • Email
• Email                                  • Password
• Password                                     ↓
    ↓                                    Verify Password
Hash Password ──→ Store in DB ──→ [Login Page]
    ↓                                          ↓
[Login]                                  Create Session
    ↓                                          ↓
Verify Credentials                       Store User Info
    ↓                                    • Email
Create Session                           • Name
    ↓                                          ↓
[Welcome] ──────────────────────────→ [Movies Page]
```

## 💳 Payment Processing Flow

```
┌────────────────────────────────────────────────────────────┐
│                   PAYMENT PROCESSING                       │
└────────────────────────────────────────────────────────────┘

[Booking Submitted]
    ↓
Status: "pending_payment"
    ↓
[Generate Payment Page]
    ├─→ Create UPI QR Code
    │   • UPI ID: moviemagic@upi
    │   • Amount: ₹[total]
    │   • Description: Movie Booking
    ↓
[Display Payment Options]
    ├─→ QR Code Display
    ├─→ UPI ID Display
    └─→ Transaction ID Input
        ↓
[User Makes Payment]
    ↓
[User Confirms Payment]
    ↓
[Backend Processing]
    ├─→ Create Payment Record
    │   • booking_id
    │   • amount
    │   • payment_method
    │   • transaction_id
    │   • status: "completed"
    │   • payment_date
    ├─→ Update Booking
    │   • status: "confirmed"
    ├─→ Update User
    │   • bookings_count++
    └─→ Send Email
        • Payment Details
        • Booking Details
        • Thank You Message
            ↓
[Confirmation Page]
    ├─→ Booking Info
    ├─→ Payment Info
    └─→ Next Actions
```

## 📧 Email Notification Flow

```
[Trigger: Payment Successful]
    ↓
[Fetch Booking & Payment Data]
    ├─→ Booking Details
    ├─→ Payment Details
    └─→ User Email
        ↓
[Generate HTML Email]
    ├─→ Subject: "🎬 Payment Confirmed & Ticket Booking"
    ├─→ Header: "Payment Confirmed! ✅"
    ├─→ Booking Section
    │   • Booking ID
    │   • Movie Title
    │   • Theater & Location
    │   • Show Time
    │   • Seats & Type
    ├─→ Payment Section
    │   • Amount Paid
    │   • Payment Method
    │   • Transaction ID
    │   • Payment Date/Time
    └─→ Footer
        • Thank You Message
        • Instructions
            ↓
[Send via SMTP]
    ↓
[User Receives Email]
```

## 🗄️ Database Relationships

```
┌────────────────────────────────────────────────────────────┐
│                  DATABASE RELATIONSHIPS                    │
└────────────────────────────────────────────────────────────┘

┌────────────┐
│   users    │
│────────────│
│ _id        │──┐
│ name       │  │
│ email      │  │ 1:N
│ password   │  │
│ ...        │  │
└────────────┘  │
                │
                ├──→ ┌──────────────┐
                │    │   bookings   │
                │    │──────────────│
                │    │ _id          │──┐
                │    │ email        │  │
                │    │ movie_title  │  │ 1:1
                │    │ theater      │  │
                │    │ status       │  │
                │    │ ...          │  │
                │    └──────────────┘  │
                │                      │
                │                      ├──→ ┌──────────────┐
                │                      │    │  payments    │
                │                      │    │──────────────│
                │                      └──→ │ _id          │
                │                           │ booking_id   │
                │                           │ amount       │
                │                           │ method       │
                │                           │ txn_id       │
                │                           │ ...          │
                │                           └──────────────┘
                │
                └──→ ┌──────────────┐
                     │   reviews    │
                     │──────────────│
                     │ _id          │
                     │ user_email   │
                     │ movie_title  │
                     │ rating       │
                     │ comment      │
                     │ ...          │
                     └──────────────┘
```

## 🎨 UI Component Hierarchy

```
┌────────────────────────────────────────────────────────────┐
│                     BASE TEMPLATE                          │
│  ┌──────────────────────────────────────────────────────┐ │
│  │                    NAVBAR                            │ │
│  │  • Logo                                              │ │
│  │  • Navigation Menu                                   │ │
│  │  • Notification Center                               │ │
│  │  • Theme Toggle                                      │ │
│  │  • User Info/Auth                                    │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │                 FLASH MESSAGES                       │ │
│  │  • Success                                           │ │
│  │  • Error                                             │ │
│  │  • Info                                              │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │                 MAIN CONTENT                         │ │
│  │  (Extends by child templates)                       │ │
│  │                                                       │ │
│  │  • Login/Signup Page                                 │ │
│  │  • Movies List Page                                  │ │
│  │  • Movie Detail Page                                 │ │
│  │  • Booking Form Page                                 │ │
│  │  • Payment Page                                      │ │
│  │  • Confirmation Page                                 │ │
│  │  • Profile Page                                      │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │                     FOOTER                           │ │
│  │  • About                                             │ │
│  │  • Quick Links                                       │ │
│  │  • Contact                                           │ │
│  │  • Copyright                                         │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                            │
│  ┌──────────────────────────────────────────────────────┐ │
│  │                    SCRIPTS                           │ │
│  │  • Menu Toggle                                       │ │
│  │  • Theme Toggle                                      │ │
│  │  • Notifications                                     │ │
│  │  • Form Validation                                   │ │
│  └──────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────┘
```

## 📱 Responsive Breakpoints

```
┌────────────────────────────────────────────────────────────┐
│               RESPONSIVE DESIGN                            │
└────────────────────────────────────────────────────────────┘

DESKTOP (> 1024px)
┌────────────────────────────────────────────┐
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐  │
│  │     │ │     │ │     │ │     │ │     │  │
│  │  1  │ │  2  │ │  3  │ │  4  │ │  5  │  │
│  │     │ │     │ │     │ │     │ │     │  │
│  └─────┘ └─────┘ └─────┘ └─────┘ └─────┘  │
└────────────────────────────────────────────┘
• Full navigation bar
• Multi-column grids
• Side-by-side layouts
• All features visible

TABLET (768px - 1024px)
┌───────────────────────────────┐
│  ┌─────┐ ┌─────┐ ┌─────┐     │
│  │     │ │     │ │     │     │
│  │  1  │ │  2  │ │  3  │     │
│  │     │ │     │ │     │     │
│  └─────┘ └─────┘ └─────┘     │
│  ┌─────┐ ┌─────┐             │
│  │     │ │     │             │
│  │  4  │ │  5  │             │
│  │     │ │     │             │
│  └─────┘ └─────┘             │
└───────────────────────────────┘
• Adjusted navigation
• 2-3 column grids
• Responsive spacing
• Optimized for touch

MOBILE (< 768px)
┌──────────────┐
│  ┌────────┐  │
│  │   1    │  │
│  └────────┘  │
│  ┌────────┐  │
│  │   2    │  │
│  └────────┘  │
│  ┌────────┐  │
│  │   3    │  │
│  └────────┘  │
│  ┌────────┐  │
│  │   4    │  │
│  └────────┘  │
│  ┌────────┐  │
│  │   5    │  │
│  └────────┘  │
└──────────────┘
• Hamburger menu
• Single column
• Stacked layouts
• Large touch targets
```

## 🔄 State Management

```
┌────────────────────────────────────────────────────────────┐
│                    STATE MANAGEMENT                        │
└────────────────────────────────────────────────────────────┘

SESSION STATE                           UI STATE
┌─────────────────┐                    ┌─────────────────┐
│ • user (email)  │                    │ • Theme         │
│ • name          │                    │ • Menu open     │
│ • Logged in?    │                    │ • Modal open    │
└─────────────────┘                    │ • Form valid    │
        ↓                               │ • Loading       │
  ┌─────────────────────────┐          └─────────────────┘
  │   ROUTE PROTECTION      │                   ↓
  │ • Check session         │          ┌─────────────────┐
  │ • Redirect if needed    │          │  CSS CLASSES    │
  │ • Flash messages        │          │ • .active       │
  └─────────────────────────┘          │ • .disabled     │
        ↓                               │ • .loading      │
  ┌─────────────────────────┐          │ • .error        │
  │   DATABASE STATE        │          └─────────────────┘
  │ • Users                 │
  │ • Bookings              │
  │ • Payments              │
  │ • Reviews               │
  └─────────────────────────┘
```

---

## 🎯 Key Technologies

```
┌────────────────────────────────────────────────────────────┐
│                    TECHNOLOGY STACK                        │
└────────────────────────────────────────────────────────────┘

BACKEND                  FRONTEND                 DATABASE
┌──────────┐           ┌──────────┐            ┌──────────┐
│ Python   │           │  HTML5   │            │ MongoDB  │
│ Flask    │           │  CSS3    │            │ PyMongo  │
│ Jinja2   │           │  JS ES6  │            │ NoSQL    │
│          │           │          │            │          │
└──────────┘           └──────────┘            └──────────┘

LIBRARIES                SERVICES                TOOLS
┌──────────┐           ┌──────────┐            ┌──────────┐
│ Werkzeug │           │ SMTP     │            │ Git      │
│ QRCode   │           │ Email    │            │ VSCode   │
│ Pillow   │           │ TMDB API │            │ Chrome   │
│ Requests │           │ (Optional)            │          │
└──────────┘           └──────────┘            └──────────┘
```

---

**🎬 Movie Magic - Complete System Architecture**  
**Version**: 2.0.0  
**Last Updated**: March 2026  
**Architecture**: Monolithic with Modular Components
