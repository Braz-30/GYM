import os
from app import create_app, db
from app.models import User, Gym, Favorite, Review

# Create Flask app
app = create_app('development')

# Add CLI command to initialize database with sample data
@app.cli.command()
def init_db():
    """Initialize database with sample gym data"""
    db.create_all()
    
    # Check if data already exists
    if Gym.query.first():
        print("Database already initialized!")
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
            'price_per_month': 3500,
            'opening_hours': '6:00 AM - 10:00 PM',
            'facilities': 'Free Weights, Cardio Equipment, Swimming Pool, Sauna, Personal Training, Group Classes',
            'description': 'Premium fitness center with state-of-the-art equipment and experienced trainers.',
            'website': 'https://www.goldgym.com.np'
        },
        {
            'name': 'Muscle House Gym',
            'location': 'Lazimpat',
            'district': 'Kathmandu',
            'address': 'Near Bhatbhateni, Lazimpat, Kathmandu',
            'phone': '+977-1-4412567',
            'email': 'contact@musclehouse.com.np',
            'price_per_month': 2800,
            'opening_hours': '5:30 AM - 11:00 PM',
            'facilities': 'Free Weights, Dumbbells, Barbells, CrossFit Equipment, Yoga Studio, Strength Training',
            'description': 'Dedicated strength training facility with expert coaches and modern equipment.',
            'website': 'https://www.musclehouse.com.np'
        },
        {
            'name': 'Fitness First Nepal',
            'location': 'New Road',
            'district': 'Kathmandu',
            'address': 'New Road Junction, Kathmandu',
            'phone': '+977-1-4222345',
            'email': 'hello@fitnessfirst.np',
            'price_per_month': 4000,
            'opening_hours': '6:00 AM - 10:00 PM',
            'facilities': 'Cardio Machines, Free Weights, Gym Classes, Personal Training, Nutrition Counseling',
            'description': 'Complete fitness solution with professional trainers and comprehensive facilities.',
            'website': 'https://www.fitnessfirst.np'
        },
        {
            'name': 'Iron Pit Training Center',
            'location': 'Patan',
            'district': 'Lalitpur',
            'address': 'Mangal Bazar, Patan',
            'phone': '+977-1-5545678',
            'email': 'info@ironpit.com.np',
            'price_per_month': 2500,
            'opening_hours': '6:00 AM - 9:00 PM',
            'facilities': 'Heavy Weights, Olympic Lifting, CrossFit, Boxing Ring, Training Programs',
            'description': 'Serious training gym for bodybuilding and strength sports enthusiasts.',
            'website': None
        },
        {
            'name': 'Yoga & Wellness Studio',
            'location': 'Bauddha',
            'district': 'Kathmandu',
            'address': 'Baudhanath Circle, Kathmandu',
            'phone': '+977-1-4661234',
            'email': 'wellness@yogastudio.np',
            'price_per_month': 2000,
            'opening_hours': '6:00 AM - 8:00 PM',
            'facilities': 'Yoga Classes, Meditation, Pilates, Stretching, Wellness Coaching',
            'description': 'Holistic wellness center focusing on yoga, pilates, and mindfulness.',
            'website': 'https://www.yogastudio.np'
        },
        {
            'name': 'Power Gym Bhaktapur',
            'location': 'Bhaktapur',
            'district': 'Bhaktapur',
            'address': 'Durbar Square Area, Bhaktapur',
            'phone': '+977-6-661234',
            'email': 'power@gym.com.np',
            'price_per_month': 1800,
            'opening_hours': '5:30 AM - 9:00 PM',
            'facilities': 'Weight Equipment, Cardio, Free Weights, Basic Amenities',
            'description': 'Community gym offering affordable fitness options in Bhaktapur.',
            'website': None
        },
        {
            'name': 'Elite Sports Club',
            'location': 'Boudha',
            'district': 'Kathmandu',
            'address': 'Near Blouha Ring Road, Kathmandu',
            'phone': '+977-1-4444999',
            'email': 'elite@sportsclub.com.np',
            'price_per_month': 4500,
            'opening_hours': '6:00 AM - 11:00 PM',
            'facilities': 'Swimming Pool, Tennis Court, Basketball Court, Gym, Sauna, Spa Services',
            'description': 'Full-service sports club with multiple facilities and premium services.',
            'website': 'https://www.elitesports.com.np'
        },
        {
            'name': 'CrossFit Kathmandu',
            'location': 'Naxal',
            'district': 'Kathmandu',
            'address': 'Naxal, Near Police Station, Kathmandu',
            'phone': '+977-1-4333456',
            'email': 'crossfit@kathmandu.np',
            'price_per_month': 3200,
            'opening_hours': '5:00 AM - 10:00 PM',
            'facilities': 'CrossFit Equipment, Rig, Weights, Classes, Competition Training',
            'description': 'Specialized CrossFit facility with certified coaches and community training.',
            'website': 'https://www.crossfitktm.np'
        },
        {
            'name': 'Strength Lab',
            'location': 'Kamaladi',
            'district': 'Kathmandu',
            'address': 'Kamaladi, Kathmandu',
            'phone': '+977-1-4455678',
            'email': 'lab@strength.com.np',
            'price_per_month': 3000,
            'opening_hours': '6:00 AM - 10:00 PM',
            'facilities': 'Powerlifting Platform, Olympic Weights, Barbells, Personalized Training',
            'description': 'High-performance training facility focused on strength and power development.',
            'website': 'https://www.strengthlab.np'
        },
        {
            'name': 'Fitness Hub Kathmandu',
            'location': 'Baneshwor',
            'district': 'Kathmandu',
            'address': 'Baneshwor, Near Baneshwor Temple, Kathmandu',
            'phone': '+977-1-4777777',
            'email': 'hub@fitness.com.np',
            'price_per_month': 2600,
            'opening_hours': '6:00 AM - 9:30 PM',
            'facilities': 'Cardio, Free Weights, Weight Machines, TRX, Classes, PT Services',
            'description': 'Modern gym offering comprehensive fitness programs for all levels.',
            'website': 'https://www.fitnesshub.np'
        }
    ]
    
    # Create gym records
    for gym_data in gyms_data:
        gym = Gym(**gym_data)
        db.session.add(gym)
    
    db.session.commit()
    print(f"Successfully created {len(gyms_data)} gym records!")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
