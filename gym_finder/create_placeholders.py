"""
Generate placeholder images for gyms
This creates simple colored placeholder images locally
"""

import os
from PIL import Image, ImageDraw, ImageFont

# Create images directory if it doesn't exist
img_dir = os.path.join(os.path.dirname(__file__), 'app', 'static', 'images')
os.makedirs(img_dir, exist_ok=True)

# Color scheme for different gym types
gym_colors = {
    'Gold Gym Kathmandu': '#FFD700',
    'Muscle House Gym': '#8B0000',
    'Fitness First Nepal': '#00008B',
    'Iron Pit Training Center': '#2F4F4F',
    'Yoga & Wellness Studio': '#9370DB',
    'Power Gym Bhaktapur': '#DC143C',
    'Elite Sports Club': '#4169E1',
    'CrossFit Kathmandu': '#FF6347',
    'Strength Lab': '#1C1C1C',
    'Fitness Hub Kathmandu': '#20B2AA'
}

def create_placeholder_images():
    """Create placeholder images for each gym"""
    for gym_name, color in gym_colors.items():
        # Create image
        img = Image.new('RGB', (400, 300), color=color)
        draw = ImageDraw.Draw(img)
        
        # Add dumbbell emoji/symbol using text
        try:
            font = ImageFont.load_default()
        except:
            font = None
        
        # Draw text
        text = "💪 GYM"
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        x = (400 - text_width) // 2
        y = (300 - text_height) // 2
        
        # Draw semi-transparent white background for text
        draw.rectangle([x-20, y-20, x+text_width+20, y+text_height+20], 
                      fill=(255, 255, 255, 128))
        draw.text((x, y), text, fill=(0, 0, 0), font=font)
        
        # Save image
        filename = gym_name.lower().replace(' ', '_').replace('&', 'and') + '.png'
        filepath = os.path.join(img_dir, filename)
        img.save(filepath)
        print(f"✓ Created: {filename}")

if __name__ == '__main__':
    print("Creating local placeholder images...")
    try:
        create_placeholder_images()
        print(f"\n✓ Successfully created placeholder images in app/static/images/")
    except ImportError:
        print("Note: PIL (Pillow) not installed. Using online images instead.")
        print("Images will be loaded from Unsplash CDN.")
