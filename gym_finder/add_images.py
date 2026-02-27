"""
Add images to gyms in the database
Run this after initializing the database
"""

from app import create_app, db
from app.models import Gym

app = create_app('development')

gym_images = {
    'Gold Gym Kathmandu': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400&h=300&fit=crop',
    'Muscle House Gym': 'https://images.unsplash.com/photo-1517836357463-d25ddfcbf042?w=400&h=300&fit=crop',
    'Fitness First Nepal': 'https://images.unsplash.com/photo-1582719471384-894fbb16e074?w=400&h=300&fit=crop',
    'Iron Pit Training Center': 'https://images.unsplash.com/photo-1584622181563-430f63602d4b?w=400&h=300&fit=crop',
    'Yoga & Wellness Studio': 'https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=400&h=300&fit=crop',
    'Power Gym Bhaktapur': 'https://images.unsplash.com/photo-1571902943202-507ec2618e8f?w=400&h=300&fit=crop',
    'Elite Sports Club': 'https://images.unsplash.com/photo-1577221084712-56866c382862?w=400&h=300&fit=crop',
    'CrossFit Kathmandu': 'https://images.unsplash.com/photo-1621021066223-54af0d3ed990?w=400&h=300&fit=crop',
    'Strength Lab': 'https://images.unsplash.com/photo-1574680178050-55c6a6be6a8b?w=400&h=300&fit=crop',
    'Fitness Hub Kathmandu': 'https://images.unsplash.com/photo-1539571696357-5a69c003ae1e?w=400&h=300&fit=crop'
}

def add_images():
    """Add images to existing gyms in database"""
    with app.app_context():
        count = 0
        for gym_name, image_url in gym_images.items():
            gym = Gym.query.filter_by(name=gym_name).first()
            if gym:
                gym.image_url = image_url
                count += 1
                print(f"✓ Added image to {gym_name}")
        
        db.session.commit()
        print(f"\n✓ Successfully updated {count} gyms with images!")

if __name__ == '__main__':
    add_images()
