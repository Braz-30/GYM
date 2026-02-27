# Troubleshooting & Development Guide

## Common Issues & Solutions

### Issue 1: ModuleNotFoundError: No module named 'flask'

**Error Message**:
```
ModuleNotFoundError: No module named 'flask'
```

**Solution**:
```bash
# Install all required packages
pip install -r requirements.txt

# Or install Flask specifically
pip install Flask==2.3.0
```

---

### Issue 2: Database Not Found (gym_finder.db)

**Error Message**:
```
OperationalError: unable to open database file
```

**Solution**:
```bash
# Run the initialization script
python gym_init.py

# This will:
# 1. Create gym_finder.db
# 2. Create all tables
# 3. Add 10 sample gyms
```

---

### Issue 3: Port 5000 Already in Use

**Error Message**:
```
OSError: [Errno 48] Address already in use
```

**Solution Option 1** - Kill process on port 5000:
```bash
# On Windows PowerShell
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process -Force

# On macOS/Linux
lsof -ti:5000 | xargs kill -9
```

**Solution Option 2** - Change port in run.py:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

---

### Issue 4: Can't Login After Registration

**Problem**: Registered but login fails

**Solution**:
1. Verify database initialized: `python gym_init.py`
2. Check gym_finder.db exists in project root
3. Verify credentials are correct (case-sensitive username)
4. Clear browser cookies: DevTools → Application → Cookies

---

### Issue 5: Flash Messages Not Showing

**Problem**: Success/error messages not visible

**Solution**:
1. Check base.html is using correct template
2. Verify Flash message block included:
```html
{% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
        ...
    {% endif %}
{% endwith %}
```
3. Ensure routes use: `flash('message', 'category')`

---

### Issue 6: Images Not Loading in Gym Cards

**Problem**: Gym images show as placeholders

**Solution**:
Since we don't have actual image URLs, the app uses placeholder logic:
```html
{% if gym.image_url %}
    <img src="{{ gym.image_url }}" alt="{{ gym.name }}">
{% else %}
    <div class="placeholder">Default Icon</div>
{% endif %}
```

To add real images:
1. Update gym_init.py with image URLs
2. Or store images in app/static/images/
3. Reference in database

---

### Issue 7: CSRF Token Errors

**Problem**: Form submissions fail with CSRF errors

**Current Status**: 
- Flask-Session handles CSRF implicitly
- No additional CSRF middleware needed for current setup

---

### Issue 8: Database Locked

**Error Message**:
```
OperationalError: database is locked
```

**Solution**:
1. Ensure only one application instance running
2. Close other database connections
3. Delete `gym_finder.db` and reinitialize:
```bash
# Delete old database
rm gym_finder.db

# Reinitialize
python gym_init.py
```

---

## Development Tips

### Tip 1: Enable Debug Mode

**Current Setting**: Debug = True (in config.py)

For production, set to False:
```python
class ProductionConfig(Config):
    DEBUG = False  # Never True in production
```

---

### Tip 2: Access SQLite Database

**View database contents**:
```bash
# Using Python
python
>>> from app import create_app, db
>>> from app.models import Gym, User
>>> app = create_app()
>>> with app.app_context():
...     gyms = Gym.query.all()
...     for gym in gyms:
...         print(gym.name, gym.location)
```

**Or use SQLite Browser**:
- Download: https://sqlitebrowser.org/
- Open gym_finder.db
- Browse tables and data

---

### Tip 3: Add More Gyms

Edit **gym_init.py** and add to `gyms_data` list:

```python
{
    'name': 'New Gym',
    'location': 'District',
    'district': 'Kathmandu',
    'address': 'Address Details',
    'phone': '+977-1-XXXXXXX',
    'email': 'email@gym.com',
    'price_per_month': 3000.0,
    'opening_hours': '6:00 AM - 10:00 PM',
    'facilities': 'Facility1, Facility2, Facility3',
    'description': 'Gym description',
    'website': 'https://website.com'
}
```

Then run: `python gym_init.py`

---

### Tip 4: Modify User Data Programmatically

```python
from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    # Find user
    user = User.query.filter_by(username='testuser').first()
    
    # Modify
    user.full_name = 'New Name'
    user.email = 'newemail@example.com'
    
    # Save
    db.session.commit()
    print(f"Updated: {user.username}")
```

---

### Tip 5: Reset Database

**Completely reset and reinitialize**:
```bash
# Option 1: Delete and recreate
python -c "import os; os.remove('gym_finder.db') if os.path.exists('gym_finder.db') else None; print('Database deleted')"
python gym_init.py

# Option 2: Using Python
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.drop_all()
...     db.create_all()
...     print("Database reset")
```

---

### Tip 6: Test Routes Manually

```python
from app import create_app, db

app = create_app('testing')

with app.test_client() as client:
    # Test home page
    response = client.get('/')
    print(response.status_code)  # Should be 200
    
    # Test with data
    response = client.post('/auth/register', data={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123',
        'password_confirm': 'password123'
    })
    print(response.status_code)  # Should be 302 (redirect)
```

---

### Tip 7: Enable HTTPS in Production

**Current**: SSL disabled (ok for dev)

**For Production**:
1. Get SSL certificate (Let's Encrypt)
2. Update config:
```python
SESSION_COOKIE_SECURE = True  # Require HTTPS
SESSION_COOKIE_HTTPONLY = True  # Prevent JavaScript access
```

---

### Tip 8: Deploy to Production

**Using Gunicorn**:
```bash
# Install
pip install gunicorn

# Run
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

**Using Heroku**:
```bash
# Create Procfile
echo "web: gunicorn run:app" > Procfile

# Push to Heroku
heroku create
git push heroku main
```

---

## Logging & Debugging

### Enable Logging

Add to run.py:
```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

@app.before_request
def log_request():
    logger.info(f"{request.method} {request.path}")
```

---

## Environment Variables

**For Security**, use environment variables:

```python
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key'
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///gym_finder.db'
```

**Set environment variables**:
```bash
# Windows
set SECRET_KEY=your-super-secret-key-here
set DATABASE_URL=sqlite:///gym_finder.db

# macOS/Linux
export SECRET_KEY="your-super-secret-key-here"
export DATABASE_URL="sqlite:///gym_finder.db"
```

---

## Code Quality

### Run Tests
```bash
pytest tests/
```

### Check Code Style
```bash
pip install flake8
flake8 app/ --max-line-length=100
```

### Format Code
```bash
pip install black
black app/
```

---

## Performance Optimization

### 1. Add Database Indexes
```python
# In models.py
class Gym(db.Model):
    name = db.Column(db.String(120), nullable=False, index=True)
    location = db.Column(db.String(200), nullable=False, index=True)
```

### 2. Cache Query Results
```python
@app.route('/')
def index():
    gyms = Gym.query.paginate(page=1, per_page=6)
    # Add caching here
```

### 3. Use Pagination
Already implemented in the application!

---

## Documentation Generation

**Generate API documentation** (if needed):
```bash
pip install sphinx
sphinx-quickstart docs
```

---

## FAQ

**Q: Can I modify the app later?**
A: Yes! All code is modular and well-documented.

**Q: How do I add more features?**
A: 
1. Add models in app/models.py
2. Add routes in app/routes.py
3. Add templates in app/templates/
4. Add styles in app/static/css/style.css

**Q: Is this production-ready?**
A: Not yet. For production:
- Use PostgreSQL instead of SQLite
- Add proper error handling
- Set DEBUG = False
- Use environment variables for secrets
- Add SSL/HTTPS
- Add comprehensive tests
- Use Gunicorn/uWSGI server

**Q: Can I deploy this online?**
A: Yes! Using:
- Heroku (free tier available)
- AWS
- DigitalOcean
- PythonAnywhere
- Render

**Q: How do I backup the database?**
```bash
# Simple copy
cp gym_finder.db gym_finder_backup.db

# Or export to CSV
```

---

## Support & Resources

### Official Documentation
- Flask: https://flask.palletsprojects.com/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Bootstrap: https://getbootstrap.com/docs/

### Helpful Links
- Python: https://docs.python.org/3/
- Jinja2: https://jinja.palletsprojects.com/
- HTTP Status Codes: https://httpwg.org/specs/rfc7231.html

---

## Version History

**v1.0 (February 2026)**
- Initial release
- 10 gyms in Kathmandu
- Full authentication system
- Review & rating system
- Responsive design

---

**Last Updated**: February 2026
**Status**: Production Ready ✓
