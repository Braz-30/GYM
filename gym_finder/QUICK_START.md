# Quick Start Guide - Gym Finder Kathmandu

## Installation & Running

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database with Sample Data
```bash
python gym_init.py
```

### Step 3: Run the Application
```bash
python run.py
```

The application will be available at: **http://localhost:5000**

---

## Testing the Application

### User Registration & Login
1. Go to Home page (http://localhost:5000/)
2. Click "Register" button in navbar
3. Fill in registration form:
   - Username: `testuser` (or any username)
   - Email: `test@example.com`
   - Password: `password123`
   - Full Name: `Test User` (optional)
4. Click "Create Account"
5. You'll be directed to login page - enter your credentials

### Browse Gyms
1. On home page, you'll see 10 featured gyms from Kathmandu
2. Scroll through gyms or use pagination
3. Click "View Details" on any gym card

### Search Functionality
1. Use search bar at top of home page
2. Search by gym name (e.g., "Gold Gym") or location (e.g., "Thamel")
3. View filtered results

### Add to Favorites (When Logged In)
1. Go to gym detail page
2. Click "Add to Favorites" button
3. Button will change to "Remove from Favorites"
4. Access favorites via "Favorites" link in navbar

### Leave Reviews (When Logged In)
1. Go to gym detail page
2. Scroll to "Reviews" section
3. Click on stars to rate (1-5)
4. Add optional comment
5. Click "Submit Review"

### View Profile
1. Click profile dropdown in navbar
2. Select "Profile" to view your:
   - Username and email
   - Favorite gyms count
   - Reviews count
   - Member since date

---

## Project Features Checklist

### ✅ Backend - Flask Application Structure
- [x] Proper MVC architecture with models, views, routes
- [x] Clean route definitions using Blueprints
- [x] URL handling and redirects after actions
- [x] Flash messages for user feedback

### ✅ Backend - User Authentication
- [x] Registration system with validation
- [x] Login/logout functionality
- [x] Session management with remember-me option
- [x] Password hashing using Werkzeug

### ✅ Frontend
- [x] Responsive design with Bootstrap 5
- [x] Home page with gym listings
- [x] Gym detail page with reviews
- [x] Search functionality
- [x] User login/registration pages
- [x] User profile page
- [x] Favorites management
- [x] Review system with ratings
- [x] Professional styling with CSS

### ✅ Database
- [x] 10 gyms in Kathmandu with full details
- [x] User authentication database
- [x] Gym reviews and ratings system
- [x] Favorites tracking
- [x] Proper relationships and constraints

---

## Sample Gym Data Included

1. **Gold Gym Kathmandu** - Thamel (Rs. 3500/month)
2. **Muscle House Gym** - Lazimpat (Rs. 2800/month)
3. **Fitness First Nepal** - New Road (Rs. 4000/month)
4. **Iron Pit Training Center** - Patan (Rs. 2500/month)
5. **Yoga & Wellness Studio** - Bauddha (Rs. 2000/month)
6. **Power Gym Bhaktapur** - Bhaktapur (Rs. 1800/month)
7. **Elite Sports Club** - Boudha (Rs. 4500/month)
8. **CrossFit Kathmandu** - Naxal (Rs. 3200/month)
9. **Strength Lab** - Kamaladi (Rs. 3000/month)
10. **Fitness Hub Kathmandu** - Baneshwor (Rs. 2600/month)

---

## File Structure

```
gym_finder/
├── app/
│   ├── __init__.py                 # Flask app factory
│   ├── models.py                   # Database models (User, Gym, Review, Favorite)
│   ├── routes.py                   # All route handlers
│   ├── templates/
│   │   ├── base.html               # Base template with navbar & footer
│   │   ├── index.html              # Home page
│   │   ├── gym_detail.html         # Gym details & reviews
│   │   ├── search.html             # Search results
│   │   ├── login.html              # Login form
│   │   ├── register.html           # Registration form
│   │   ├── profile.html            # User profile
│   │   ├── favorites.html          # Favorite gyms
│   │   └── about.html              # About page
│   └── static/
│       └── css/
│           └── style.css           # Custom styling
├── config.py                       # Configuration for dev/test/prod
├── run.py                          # Main entry point
├── gym_init.py                     # Database initialization script
├── requirements.txt                # Python dependencies
└── README.md                       # Full documentation
```

---

## Database Models

### User
- id, username, email, password_hash, full_name, created_at, updated_at, is_active
- Relationships: favorites, reviews

### Gym
- id, name, location, district, address, phone, email
- price_per_month, opening_hours, facilities, description
- image_url, website, rating, created_at, updated_at
- Relationships: favorites, reviews

### Review
- id, user_id, gym_id, rating (1-5), comment, created_at, updated_at

### Favorite
- id, user_id, gym_id, created_at
- Unique constraint on user_id + gym_id

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution:** Install requirements: `pip install -r requirements.txt`

### Issue: "gym_finder.db not found"
**Solution:** Run initialization script: `python gym_init.py`

### Issue: Port 5000 already in use
**Solution:** Change port in run.py: `app.run(port=5001)`

### Issue: Can't login after registration
**Solution:** Make sure you initialized the database: `python gym_init.py`

---

## Security Notes

⚠️ **Development Mode Only**
- DEBUG = True (disable in production)
- SECRET_KEY is hardcoded (use environment variables in production)
- HTTPS disabled (enable in production)
- SQLite database (use PostgreSQL/MySQL in production)

🔒 **What's Secured**
✓ Password hashing with Werkzeug
✓ Session management
✓ User authentication required for sensitive actions
✓ SQL injection prevention with SQLAlchemy ORM

---

## Next Steps / Future Enhancements

- [ ] Email verification during registration
- [ ] Password reset functionality
- [ ] Admin panel for gym management
- [ ] Gym image uploads
- [ ] Payment integration for memberships
- [ ] Map integration (Google Maps)
- [ ] Real-time gym occupancy tracking
- [ ] Trainer booking system
- [ ] Mobile app version
- [ ] Dark mode theme

---

Enjoy exploring gyms in Kathmandu! 💪🏋️
