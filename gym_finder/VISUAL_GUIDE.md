# Gym Finder - Visual Site Map & Navigation Guide

## Website Structure

```
┌─────────────────────────────────────────────────────────────────┐
│                    GYM FINDER KATHMANDU                          │
│              Find Your Perfect Gym in Kathmandu                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ NAVIGATION BAR                                                   │
├─────────────────────────────────────────────────────────────────┤
│ [Logo] | Home | Search | About | Favorites* | Login/Register*   │
│ * Only when logged in                                            │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ PAGE STRUCTURE                                                   │
├─────────────────────────────────────────────────────────────────┤
│ [Flash Messages / Alerts]                                       │
│ [Main Content Area]                                             │
│ [Footer]                                                        │
└─────────────────────────────────────────────────────────────────┘
```

---

## Site Map

```
APP HOME (/)
├── PUBLIC PAGES
│   ├── Home (/)
│   │   ├── Hero Section
│   │   ├── 6 Gym Cards
│   │   └── Pagination
│   ├── Search (/search)
│   │   ├── Search Bar
│   │   └── Results
│   ├── About (/about)
│   └── Gym Detail (/gym/<id>)
│       ├── Gym Info
│       ├── Reviews Section
│       └── Review Form (if logged in)
│
├── AUTHENTICATION PAGES
│   ├── Login (/auth/login)
│   ├── Register (/auth/register)
│   ├── Logout (/auth/logout) [Protected]
│   ├── Profile (/auth/profile) [Protected]
│   └── Favorites (/gym/favorites) [Protected]
│
└── PROTECTED FEATURES
    ├── Add to Favorites [POST /gym/<id>/favorite]
    ├── Leave Review [POST /gym/<id>/review]
    └── Delete Review [POST /gym/<id>/review/delete]
```

---

## User Journey Maps

### For New Users
```
Landing Page
    ↓
Browse Gyms (Home/Search)
    ↓
View Gym Details
    ↓
Decide to Register
    ↓
Registration Form
    ↓
Login Page
    ↓
Add to Favorites ✓
    ↓
Leave Review ✓
    ↓
View Profile
```

### For Returning Users
```
Home Page
    ↓
Login
    ↓
Search for Gym
    ↓
View Details
    ↓
Manage Favorites (View/Add/Remove)
    ↓
View Reviews
    ↓
Leave/Edit Review
```

---

## Page Wireframes

### HOME PAGE
```
┌────────────────────────────────────────────────────────────┐
│ HERO SECTION                                               │
│ Find Your Perfect Gym in Kathmandu                          │
│ [Search Bar] [Search Button]                               │
├────────────────────────────────────────────────────────────┤
│ FEATURED GYMS                                              │
│ ┌──────────┐  ┌──────────┐  ┌──────────┐                   │
│ │ [Image]  │  │ [Image]  │  │ [Image]  │                   │
│ │ Gym Name │  │ Gym Name │  │ Gym Name │                   │
│ │ Location │  │ Location │  │ Location │                   │
│ │ ⭐⭐⭐⭐⭐  │  │ ⭐⭐⭐⭐⭐  │  │ ⭐⭐⭐⭐⭐  │                   │
│ │ Price    │  │ Price    │  │ Price    │                   │
│ │ [Details]│  │ [Details]│  │ [Details]│                   │
│ └──────────┘  └──────────┘  └──────────┘                   │
│ ... (more gyms in grid)                                    │
├────────────────────────────────────────────────────────────┤
│ PAGINATION: [Prev] 1 2 3 [Next]                            │
└────────────────────────────────────────────────────────────┘
```

### GYM DETAIL PAGE
```
┌────────────────────────────────────────────────────────────┐
│ GYM NAME                                                   │
│ ⭐⭐⭐⭐⭐ (4.5/5 - 12 reviews)                               │
├────────────────────────────────────────────────────────────┤
│ [Gym Image]  │  LOCATION SECTION                           │
│              │  📍 Thamel, Kathmandu                        │
│              │  Address: [Full Address]                    │
│              │                                             │
│              │  CONTACT SECTION                            │
│              │  📞 +977-1-4700123                          │
│              │  ✉️  info@goldgym.com.np                     │
│              │                                             │
│              │  HOURS & PRICE                              │
│              │  🕐 6:00 AM - 10:00 PM                       │
│              │  💰 Rs. 3500/month                          │
│              │                                             │
│              │  [❤️ Add to Favorites] [🌐 Website]         │
├────────────────────────────────────────────────────────────┤
│ ABOUT                                                      │
│ Premium fitness center with state-of-the-art equipment...  │
├────────────────────────────────────────────────────────────┤
│ FACILITIES                                                 │
│ [Free Weights] [Cardio] [Pool] [Sauna] [Personal Training]│
├────────────────────────────────────────────────────────────┤
│ REVIEWS (12 reviews)                                       │
│                                                             │
│ [Rating Form] (if logged in)                              │
│ Rate: ⭐⭐⭐⭐☆                                               │
│ Comment: [Text Area]                                       │
│ [Submit]                                                   │
│                                                             │
│ john_doe: ⭐⭐⭐⭐⭐                                            │
│ "Great equipment and friendly staff!"                      │
│ Feb 20, 2026                                               │
│                                                             │
│ jane_smith: ⭐⭐⭐⭐☆                                           │
│ "Good facility but a bit crowded"                          │
│ Feb 15, 2026                                               │
└────────────────────────────────────────────────────────────┘
```

### PROFILE PAGE
```
┌────────────────────────────────────────────────────────────┐
│ MY PROFILE                                                 │
├────────────────────────────────────────────────────────────┤
│ USERNAME          │  john_doe                              │
│ EMAIL             │  john@example.com                      │
│ FULL NAME         │  John Doe                              │
│ MEMBER SINCE      │  February 20, 2026                     │
│ ACCOUNT STATUS    │  Active ✓                              │
├────────────────────────────────────────────────────────────┤
│ QUICK STATS                                                │
│ ┌──────────┐  ┌──────────┐                                 │
│ │    5     │  │    3     │                                 │
│ │Favorites │  │ Reviews  │                                 │
│ └──────────┘  └──────────┘                                 │
├────────────────────────────────────────────────────────────┤
│ [View My Favorites] [Logout]                               │
└────────────────────────────────────────────────────────────┘
```

---

## User Actions Flow

### Registration Flow
```
Click "Register"
    ↓
Fill Form:
  - Username (min 3 chars, unique)
  - Email (valid format, unique)
  - Password (min 6 chars)
  - Confirm Password (must match)
  - Full Name (optional)
    ↓
Validation:
  ✓ All fields required except Full Name
  ✓ Username unique
  ✓ Email valid and unique
  ✓ Passwords match
    ↓
Create Account
    ↓
Success Message
    ↓
Redirect to Login
```

### Login Flow
```
Click "Login"
    ↓
Enter Credentials:
  - Username
  - Password
  - ☐ Remember Me
    ↓
Verify:
  ✓ Account exists
  ✓ Password correct
    ↓
Create Session
    ↓
Success Message
    ↓
Redirect to Home
```

### Add to Favorites Flow
```
View Gym Details
    ↓
(If logged in):
  Click "❤️ Add to Favorites"
    ↓
    Add to database
    ↓
    Success message
    ↓
    Button changes to "Remove from Favorites"
    
(If NOT logged in):
  Click "❤️ Login to Add Favorites"
    ↓
    Redirect to login page
```

### Leave Review Flow
```
View Gym Details
    ↓
(If logged in):
  Rate gym (1-5 stars)
    ↓
  Add comment (optional)
    ↓
  Click "Submit Review"
    ↓
  Save to database
    ↓
  Success message
    ↓
  Review appears in list
    ↓
  Can edit or delete later
    
(If NOT logged in):
  See message: "Login to leave a review"
    ↓
  Click login link
```

---

## Database Relationship Diagram

```
┌──────────────┐
│    USERS     │
├──────────────┤
│ id (PK)      │
│ username     │
│ email        │
│ password_hash│
│ full_name    │
│ created_at   │
└──────────────┘
       │
       ├────→ 1:N ──→ ┌──────────────┐
       │               │  REVIEWS     │
       │               ├──────────────┤
       │               │ id (PK)      │
       │               │ user_id (FK) │
       │               │ gym_id (FK)  │
       │               │ rating       │
       │               │ comment      │
       │               │ created_at   │
       │               └──────────────┘
       │                      │
       │                      └────→ N:1 ──→ ┌─────────────┐
       │                                     │   GYMS      │
       │                                     ├─────────────┤
       │                                     │ id (PK)     │
       │                                     │ name        │
       │                                     │ location    │
       │                                     │ address     │
       │                                     │ price       │
       │                                     │ facilities  │
       │                                     │ phone       │
       │                                     │ email       │
       │                                     │ hours       │
       │                                     └─────────────┘
       │
       └────→ 1:N ──→ ┌──────────────┐
                      │  FAVORITES   │
                      ├──────────────┤
                      │ id (PK)      │
                      │ user_id (FK) │
                      │ gym_id (FK)  │
                      │ created_at   │
                      └──────────────┘
                             │
                             └────→ N:1 ──→ (GYMS)
```

---

## URL Routes Reference

### Public Routes
```
GET  /                    → Home page (list gyms)
GET  /search?query=      → Search results
GET  /about              → About page
GET  /gym/<id>           → Gym details page
```

### Authentication Routes
```
GET  /auth/register      → Registration form
POST /auth/register      → Process registration
GET  /auth/login         → Login form
POST /auth/login         → Process login
GET  /auth/logout        → Logout (redirect)
GET  /auth/profile       → User profile [Protected]
```

### Gym Routes (Protected)
```
GET  /gym/favorites                    → Favorites page
POST /gym/<id>/favorite                → Add/remove favorite
POST /gym/<id>/review                  → Add/update review
POST /gym/<id>/review/delete           → Delete review
```

---

## Color Scheme

```
Primary Blue:    #667eea  (buttons, links, accents)
Secondary Blue:  #5568d3  (hover states)
Dark Gray:       #212529  (navbar, headings)
Light Gray:      #f8f9fa  (background)
Gold/Yellow:     #ffc107  (star ratings)
Success Green:   #28a745  (success messages)
Danger Red:      #dc3545  (danger/delete)
Info Cyan:       #17a2b8  (info messages)
```

---

## Responsive Breakpoints

```
Mobile (< 576px)
├── 1 column gym cards
├── Full-width search
└── Hamburger menu

Tablet (576px - 992px)
├── 2 column gym cards
├── Adjusted padding
└── Standard navbar

Desktop (> 992px)
├── 3 column gym cards
├── Full width optimal
└── Complete navbar
```

---

## Component Status

### Pages Status
- ✅ Home - Complete
- ✅ Search - Complete
- ✅ Gym Detail - Complete
- ✅ Login - Complete
- ✅ Register - Complete
- ✅ Profile - Complete
- ✅ Favorites - Complete
- ✅ About - Complete

### Features Status
- ✅ Search functionality
- ✅ Pagination
- ✅ User authentication
- ✅ Favorites system
- ✅ Review system
- ✅ Rating system
- ✅ Flash messages
- ✅ Responsive design

---

## Navigation Tips

1. **Always use navbar** for primary navigation
2. **Logo** returns to home from any page
3. **Gym cards** show essential info at a glance
4. **"View Details"** button for full information
5. **Search bar** available on home page
6. **Profile dropdown** when logged in
7. **Favorites link** appears when logged in
8. **Protected pages** redirect to login if needed

---

**End of Visual Guide**

Happy exploring! 🏋️
