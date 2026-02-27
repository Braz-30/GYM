from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from sqlalchemy import or_
from app import db
from app.models import User, Gym, Favorite, Review

# Create blueprints
main_bp = Blueprint('main', __name__)
auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
gym_bp = Blueprint('gym', __name__, url_prefix='/gym')

# ==================== MAIN ROUTES ====================

@main_bp.route('/')
def index():
    """Home page with list of all gyms"""
    page = request.args.get('page', 1, type=int)
    gyms = Gym.query.paginate(page=page, per_page=6)
    
    # Get user's favorite gym IDs if logged in
    user_favorites = []
    if current_user.is_authenticated:
        user_favorites = [fav.gym_id for fav in current_user.favorites]
    
    return render_template('index.html', gyms=gyms, user_favorites=user_favorites)

@main_bp.route('/search')
def search():
    """Search gyms by name or location"""
    query = request.args.get('query', '').strip()
    page = request.args.get('page', 1, type=int)
    
    if query:
        gyms = Gym.query.filter(
            or_(
                Gym.name.ilike(f'%{query}%'),
                Gym.location.ilike(f'%{query}%'),
                Gym.address.ilike(f'%{query}%')
            )
        ).paginate(page=page, per_page=6)
    else:
        gyms = Gym.query.paginate(page=page, per_page=6)
    
    user_favorites = []
    if current_user.is_authenticated:
        user_favorites = [fav.gym_id for fav in current_user.favorites]
    
    return render_template('search.html', gyms=gyms, query=query, user_favorites=user_favorites)

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')

# ==================== AUTHENTICATION ROUTES ====================

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        password_confirm = request.form.get('password_confirm', '')
        full_name = request.form.get('full_name', '').strip()
        
        # Validation
        errors = []
        
        if not username or len(username) < 3:
            errors.append('Username must be at least 3 characters long.')
        
        if User.query.filter_by(username=username).first():
            errors.append('Username already exists.')
        
        if not email or '@' not in email:
            errors.append('Please provide a valid email address.')
        
        if User.query.filter_by(email=email).first():
            errors.append('Email already registered.')
        
        if not password or len(password) < 6:
            errors.append('Password must be at least 6 characters long.')
        
        if password != password_confirm:
            errors.append('Passwords do not match.')
        
        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('register.html')
        
        # Create user
        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        remember = request.form.get('remember', False)
        
        # Validation
        if not username or not password:
            flash('Please provide both username and password.', 'danger')
            return render_template('login.html')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user, remember=remember)
            session.permanent = True
            
            next_page = request.args.get('next')
            if next_page and next_page.startswith('/'):
                return redirect(next_page)
            
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(url_for('main.index'))
        else:
            flash('Invalid username or password.', 'danger')
    
    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.index'))

@auth_bp.route('/profile')
@login_required
def profile():
    """User profile page"""
    return render_template('profile.html', user=current_user)

# ==================== GYM ROUTES ====================

@gym_bp.route('/<int:gym_id>', methods=['GET'])
def gym_detail(gym_id):
    """Gym detail page"""
    gym = Gym.query.get_or_404(gym_id)
    reviews = Review.query.filter_by(gym_id=gym_id).order_by(Review.created_at.desc()).all()
    avg_rating = gym.get_average_rating()
    
    user_review = None
    is_favorite = False
    
    if current_user.is_authenticated:
        user_review = Review.query.filter_by(user_id=current_user.id, gym_id=gym_id).first()
        is_favorite = Favorite.query.filter_by(user_id=current_user.id, gym_id=gym_id).first() is not None
    
    return render_template('gym_detail.html', gym=gym, reviews=reviews, avg_rating=avg_rating, 
                          user_review=user_review, is_favorite=is_favorite)

@gym_bp.route('/<int:gym_id>/favorite', methods=['POST'])
@login_required
def toggle_favorite(gym_id):
    """Toggle favorite gym"""
    gym = Gym.query.get_or_404(gym_id)
    
    existing_favorite = Favorite.query.filter_by(user_id=current_user.id, gym_id=gym_id).first()
    
    if existing_favorite:
        db.session.delete(existing_favorite)
        db.session.commit()
        flash(f'Removed {gym.name} from favorites.', 'info')
    else:
        favorite = Favorite(user_id=current_user.id, gym_id=gym_id)
        db.session.add(favorite)
        db.session.commit()
        flash(f'Added {gym.name} to favorites!', 'success')
    
    return redirect(url_for('gym.gym_detail', gym_id=gym_id))

@gym_bp.route('/<int:gym_id>/review', methods=['POST'])
@login_required
def add_review(gym_id):
    """Add or update gym review"""
    gym = Gym.query.get_or_404(gym_id)
    
    rating = request.form.get('rating', 0, type=int)
    comment = request.form.get('comment', '').strip()
    
    if not 1 <= rating <= 5:
        flash('Rating must be between 1 and 5.', 'danger')
        return redirect(url_for('gym.gym_detail', gym_id=gym_id))
    
    existing_review = Review.query.filter_by(user_id=current_user.id, gym_id=gym_id).first()
    
    if existing_review:
        existing_review.rating = rating
        existing_review.comment = comment
        flash('Review updated!', 'success')
    else:
        review = Review(user_id=current_user.id, gym_id=gym_id, rating=rating, comment=comment)
        db.session.add(review)
        flash('Review added! Thank you for your feedback.', 'success')
    
    db.session.commit()
    return redirect(url_for('gym.gym_detail', gym_id=gym_id))

@gym_bp.route('/<int:gym_id>/review/delete', methods=['POST'])
@login_required
def delete_review(gym_id):
    """Delete user's review"""
    review = Review.query.filter_by(user_id=current_user.id, gym_id=gym_id).first_or_404()
    
    db.session.delete(review)
    db.session.commit()
    
    flash('Review deleted.', 'info')
    return redirect(url_for('gym.gym_detail', gym_id=gym_id))

@gym_bp.route('/favorites')
@login_required
def favorites():
    """View user's favorite gyms"""
    page = request.args.get('page', 1, type=int)
    user_favorites = current_user.favorites
    favorite_ids = [fav.gym_id for fav in user_favorites]
    
    gyms = Gym.query.filter(Gym.id.in_(favorite_ids)).paginate(page=page, per_page=6)
    
    return render_template('favorites.html', gyms=gyms, user_favorites=favorite_ids)
