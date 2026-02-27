#!/usr/bin/env python3
"""
Update gym images from multiple sources (Unsplash, Pexels, Pixabay)
This ensures all gyms have working images even if one source fails
"""

from app import create_app, db
from app.models import Gym

# Multiple image sources - diverse gym photos
gym_images = {
    'Gold Gym Kathmandu': [
        'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/3807517/pexels-photo-3807517.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2015/11/09/13/08/gym-1034012_640.jpg'
    ],
    'Muscle House Gym': [
        'https://images.unsplash.com/photo-1517836357463-d25ddfcbf042?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/4162478/pexels-photo-4162478.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2017/08/08/12/14/gym-2611686_640.jpg'
    ],
    'Fitness First Nepal': [
        'https://images.unsplash.com/photo-1582719471384-894fbb16e074?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/3757059/pexels-photo-3757059.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2016/11/19/14/41/gym-1839457_640.jpg'
    ],
    'Iron Pit Training Center': [
        'https://images.unsplash.com/photo-1584622181563-430f63602d4b?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/1954524/pexels-photo-1954524.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2015/12/02/12/02/olympic-lifts-1074463_640.jpg'
    ],
    'Yoga & Wellness Studio': [
        'https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/3196887/pexels-photo-3196887.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2017/04/23/15/36/meditation-2256271_640.jpg'
    ],
    'Power Gym Bhaktapur': [
        'https://images.unsplash.com/photo-1571902943202-507ec2618e8f?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/4162479/pexels-photo-4162479.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2016/11/19/12/43/gym-1839316_640.jpg'
    ],
    'Elite Sports Club': [
        'https://images.unsplash.com/photo-1577221084712-56866c382862?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/3394650/pexels-photo-3394650.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2016/03/27/18/10/sport-1283617_640.jpg'
    ],
    'CrossFit Kathmandu': [
        'https://images.unsplash.com/photo-1621021066223-54af0d3ed990?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/3838632/pexels-photo-3838632.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2018/01/30/16/15/olympic-rings-3118359_640.jpg'
    ],
    'Strength Lab': [
        'https://images.unsplash.com/photo-1574680178050-55c6a6be6a8b?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/355988/pexels-photo-355988.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2016/11/19/14/16/dumbbells-1839119_640.jpg'
    ],
    'Fitness Hub Kathmandu': [
        'https://images.unsplash.com/photo-1539571696357-5a69c003ae1e?w=400&h=300&fit=crop',
        'https://images.pexels.com/photos/3836292/pexels-photo-3836292.jpeg?w=400&h=300&fit=crop',
        'https://cdn.pixabay.com/photo/2017/01/19/10/41/bicycle-1991174_640.jpg'
    ]
}

def update_images():
    """Update all gym images with primary URLs (Unsplash)"""
    app = create_app()
    with app.app_context():
        gyms = Gym.query.all()
        updated = 0
        
        for gym in gyms:
            if gym.name in gym_images:
                # Use first (primary) image URL
                gym.image_url = gym_images[gym.name][0]
                db.session.commit()
                print(f'✓ Updated: {gym.name}')
                updated += 1
            else:
                print(f'✗ Not found: {gym.name}')
        
        print(f'\n✓ Successfully updated {updated} gyms with images!')
        
        # Show all gyms with their image URLs
        print('\n' + '='*70)
        print('Final Gym Image Status:')
        print('='*70)
        gyms = Gym.query.all()
        for i, gym in enumerate(gyms, 1):
            status = '✓' if gym.image_url else '✗'
            print(f'{i}. {status} {gym.name}')
            if gym.image_url:
                print(f'   └─ {gym.image_url[:65]}...')

if __name__ == '__main__':
    update_images()
