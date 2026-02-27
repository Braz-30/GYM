# Gym Finder Kathmandu

A comprehensive Flask-based web application for discovering and reviewing gyms in Kathmandu.

## Features

### Backend (Flask Application)
✅ **Proper MVC Architecture**
- Clean separation of concerns with models, routes, and templates
- Blueprint-based modular routing system
- Configuration management for different environments

✅ **User Authentication**
- User registration with validation
- Login/logout functionality with session management
- Password hashing using Werkzeug security utilities
- Protected routes with Flask-Login

✅ **Database Models**
- User model with authentication support
- Gym model with detailed information
- Review model for user ratings and comments
- Favorite model for saving preferred gyms

✅ **Clean Route Definitions**
- Organized routes in separate blueprints (main, auth, gym)
- RESTful URL naming conventions
- Proper HTTP method handling
- URL redirects after actions

✅ **Flash Messages**
- Success, error, and info messages
- Automatic message dismissal in templates
- Category-based styling

### Frontend
✅ **Responsive Design**
- Bootstrap 5 responsive framework
- Mobile-first approach
- Bootstrap icons for better UX

✅ **Pages Included**
- Home page with gym listings
- Gym detail page with reviews and facilities
- User registration and login pages
- User profile page
- Favorites management page
- Search functionality
- About page

✅ **User Features**
- Add/remove favorite gyms
- Leave reviews with ratings (1-5 stars)
- View gym details and facilities
- Search gyms by name or location
- User profile with statistics

## Setup and Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation Steps

1. **Create a virtual environment**
```bash
python -m venv venv
```

2. **Activate virtual environment**
```bash
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Initialize the database with sample data**
```bash
python -c "from run import app, db; app.app_context().push(); exec(open('gym_init.py').read())"
```

Or run using Flask CLI:
```bash
export FLASK_APP=run.py  # On Windows: set FLASK_APP=run.py
flask init-db
```

5. **Run the application**
```bash
python run.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
gym_finder/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── models.py                # Database models
│   ├── routes.py                # Route handlers
│   ├── templates/               # HTML templates
│   │   ├── base.html            # Base template
│   │   ├── index.html           # Home page
│   │   ├── gym_detail.html      # Gym details page
│   │   ├── login.html           # Login page
│   │   ├── register.html        # Registration page
│   │   ├── profile.html         # User profile
│   │   ├── favorites.html       # Favorites page
│   │   ├── search.html          # Search results
│   │   └── about.html           # About page
│   └── static/
│       └── css/
│           └── style.css        # Custom CSS
├── config.py                    # Configuration settings
├── run.py                       # Application entry point
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## Key Features Breakdown

### Authentication System
- **Registration**: Validates username, email, password strength
- **Login**: Secure password verification with hashing
- **Session Management**: Persistent sessions with "Remember Me" option
- **Password Hashing**: Werkzeug security for secure password storage

### MVC Architecture
- **Models** (models.py): Database schema and business logic
- **Views** (templates/): HTML presentation layer
- **Controllers** (routes.py): Request handling and logic orchestration

### Database
- SQLAlchemy ORM for database operations
- SQLite for development database
- Relationships between User, Gym, Review, and Favorite models

### Gyms Data
10 featured gyms in Kathmandu with details:
- Gold Gym Kathmandu (Thamel)
- Muscle House Gym (Lazimpat)
- Fitness First Nepal (New Road)
- Iron Pit Training Center (Patan)
- Yoga & Wellness Studio (Bauddha)
- Power Gym Bhaktapur (Bhaktapur)
- Elite Sports Club (Boudha)
- CrossFit Kathmandu (Naxal)
- Strength Lab (Kamaladi)
- Fitness Hub Kathmandu (Baneshwor)

## Usage

### For Users
1. **Browse Gyms**: Visit home page to see all gyms
2. **Search**: Use search bar to find gyms by name or location
3. **Create Account**: Register and log in to access full features
4. **Add Favorites**: Save favorite gyms for quick access
5. **Leave Reviews**: Rate gyms and share your experience
6. **View Profile**: Check your profile with statistics

### Sample Test Accounts
After initializing the database, you can create test accounts through the registration page.

## Technologies Used

### Backend
- **Flask**: Web framework
- **Flask-SQLAlchemy**: ORM for database
- **Flask-Login**: User session management
- **Werkzeug**: Security utilities for password hashing
- **SQLite**: Lightweight database

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Styling and animations
- **Bootstrap 5**: Responsive UI framework
- **Bootstrap Icons**: Icon library
- **Jinja2**: Template engine (via Flask)

## Security Features
- ✅ Password hashing with Werkzeug
- ✅ Session management with Flask-Login
- ✅ CSRF protection with Flask-Session
- ✅ SQL injection prevention with SQLAlchemy ORM
- ✅ Secure password validation on registration
- ✅ Protected routes requiring authentication

## Future Enhancements
- Add gym rating and review system
- Email verification for registration
- Password reset functionality
- Admin panel for gym management
- Payment integration for membership
- Mobile app version
- Map integration for gym locations
- Real-time gym occupancy
- Booking system for trainers

## License
This project is created for educational purposes.

## Author
Created as an assignment for Web Technology course at BIT Texas Nepal.

---

For support or issues, please refer to the application dashboard.
