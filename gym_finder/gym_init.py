"""
Database Initialization Script
Run this to populate the database with sample gym data
"""

from app import create_app, db
from app.models import Gym

app = create_app('development')

def init_db():
    """Initialize database with sample gym data"""
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if data already exists
        if Gym.query.first():
            print("Database already initialized with gyms!")
            return
        
        # Sample gyms in Kathmandu
        gyms_data = [
            {
                'name': 'Gold Gym Kathmandu',
                'location': 'Thamel',
                'district': 'Kathmandu',
                'address': 'Thamel, Kathmandu 44600',
                'phone': '+977-1-4700123',
                'email': 'info@goldgym.com.np',
                'price_per_month': 3500.0,
                'opening_hours': '6:00 AM - 10:00 PM',
                'facilities': 'Free Weights, Cardio Equipment, Swimming Pool, Sauna, Personal Training, Group Classes',
                'description': 'Premium fitness center with state-of-the-art equipment and experienced trainers. We offer professional guidance and modern facilities for all fitness levels.',
                'website': 'https://www.goldgym.com.np'
            },
            {
                'name': 'Fitness First Nepal',
                'location': 'New Road',
                'district': 'Kathmandu',
                'address': 'New Road Junction, Kathmandu',
                'phone': '+977-1-4222345',
                'email': 'hello@fitnessfirst.np',
                'price_per_month': 4000.0,
                'opening_hours': '6:00 AM - 10:00 PM',
                'facilities': 'Cardio Machines, Free Weights, Gym Classes, Personal Training, Nutrition Counseling',
                'description': 'Complete fitness solution with professional trainers and comprehensive facilities. We provide personalized training programs.',
                'website': 'https://www.fitnessfirst.np'
            },
            {
                'name': 'Yoga & Wellness Studio',
                'location': 'Bauddha',
                'district': 'Kathmandu',
                'address': 'Baudhanath Circle, Kathmandu',
                'phone': '+977-1-4661234',
                'email': 'wellness@yogastudio.np',
                'price_per_month': 2000.0,
                'opening_hours': '6:00 AM - 8:00 PM',
                'facilities': 'Yoga Classes, Meditation, Pilates, Stretching, Wellness Coaching',
                'description': 'Holistic wellness center focusing on yoga, pilates, and mindfulness. Join our community for complete mind-body wellness.',
                'website': 'https://www.yogastudio.np'
            },
            {
                'name': 'Power Gym Bhaktapur',
                'location': 'Bhaktapur',
                'district': 'Bhaktapur',
                'address': 'Durbar Square Area, Bhaktapur',
                'phone': '+977-6-661234',
                'email': 'power@gym.com.np',
                'price_per_month': 1800.0,
                'opening_hours': '5:30 AM - 9:00 PM',
                'facilities': 'Weight Equipment, Cardio, Free Weights, Basic Amenities',
                'description': 'Community gym offering affordable fitness options in Bhaktapur. Great for beginners and casual fitness enthusiasts.',
                'website': None
            }
        ]
        
        # Create gym records
        for gym_data in gyms_data:
            gym = Gym(**gym_data)
            db.session.add(gym)
        
        try:
            db.session.commit()
            print(f"✓ Successfully created {len(gyms_data)} gym records!")
            print("\nGyms added:")
            for i, gym_data in enumerate(gyms_data, 1):
                print(f"  {i}. {gym_data['name']} - {gym_data['location']}")
        except Exception as e:
            print(f"✗ Error: {e}")
            db.session.rollback()

if __name__ == '__main__':
    init_db()
