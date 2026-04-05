import json
import random
import uuid

categories = [
    "Wireless Headphones",
    "Mechanical Keyboards",
    "Running Shoes",
    "Skincare Serums",
    "Protein Supplements",
    "Laptop Bags",
    "Smart Watches",
    "Yoga Mats",
    "Coffee Makers",
    "Desk Lamps"
]

brands_map = {
    "Wireless Headphones": ["Sony", "Bose", "Sennheiser", "Apple", "Jabra"],
    "Mechanical Keyboards": ["Keychron", "Logitech", "Corsair", "Razer", "Ducky"],
    "Running Shoes": ["Nike", "Adidas", "Brooks", "Asics", "Hoka"],
    "Skincare Serums": ["The Ordinary", "CeraVe", "Neutrogena", "Olay", "Paula's Choice"],
    "Protein Supplements": ["Optimum Nutrition", "MyProtein", "Ghost", "Dymatize", "MuscleTech"],
    "Laptop Bags": ["Targus", "Samsonite", "Incase", "Tomtoc", "SwissGear"],
    "Smart Watches": ["Apple", "Samsung", "Garmin", "Fitbit", "Amazfit"],
    "Yoga Mats": ["Manduka", "Liforme", "Gaiam", "JadeYoga", "Alo Yoga"],
    "Coffee Makers": ["Keurig", "Nespresso", "Breville", "Mr. Coffee", "Ninja"],
    "Desk Lamps": ["BenQ", "TaoTronics", "Xiaomi", "Philips", "Dyson"]
}

adjectives = ["Premium", "Elite", "Pro", "Advanced", "Ultra", "Essential", "Classic", "Modern", "Smart", "Eco"]

def generate_description(title, category):
    sentences = [
        f"Experience the next level of quality with the {title}.",
        f"This {category.lower()[:-1]} is designed for those who demand the best in their daily routine.", 
        f"Built with high-quality materials to ensure durability and long-lasting performance.",
        f"Featuring the latest technology, it integrates seamlessly into your lifestyle.",
        f"A perfect blend of aesthetics and functionality that you will absolutely love."
    ]
    return " ".join(random.sample(sentences, 3))

def generate_features(category):
    feats = {
        "Wireless Headphones": ["Active Noise Cancelling", "40-hour battery life", "Bluetooth 5.3", "Built-in microphone"],
        "Mechanical Keyboards": ["Hot-swappable switches", "RGB backlight", "PBT keycaps", "Ergonomic design"],
        "Running Shoes": ["Breathable mesh upper", "Responsive cushioning", "Durable rubber outsole", "Lightweight design"],
        "Skincare Serums": ["Hydrating formula", "Vitamin C enriched", "Dermatologist tested", "Fragrance-free"],
        "Protein Supplements": ["25g protein per serving", "Zero added sugar", "Fast digesting", "Mixes easily"],
        "Laptop Bags": ["Water-resistant material", "Padded laptop compartment", "Multiple storage pockets", "Adjustable straps"],
        "Smart Watches": ["Heart rate monitoring", "Built-in GPS", "Waterproof up to 50m", "Always-on display"],
        "Yoga Mats": ["Non-slip surface", "Eco-friendly material", "5mm thickness for joint support", "Easy to clean"],
        "Coffee Makers": ["Programmable timer", "Thermal carafe included", "BPA-free parts", "Auto shut-off"],
        "Desk Lamps": ["Adjustable color temperature", "Flicker-free LED", "USB charging port", "Flexible gooseneck"]
    }
    return random.sample(feats[category], 3)

products = []

for category in categories:
    for i in range(10):
        brand_list = brands_map.get(category, ["Generic"])
        brand = random.choice(brand_list)
        adj = random.choice(adjectives)
        title = f"{brand} {adj} {category.removesuffix('s')} {i+1}00"
        
        product_id = str(uuid.uuid4())
        price = float(f"{random.uniform(20.0, 300.0):.2f}")
        rating = float(f"{random.uniform(3.5, 5.0):.1f}")
        review_count = random.randint(10, 5000)
        
        products.append({
            "product_id": product_id,
            "title": title,
            "category": category,
            "brand": brand,
            "price": price,
            "rating": rating,
            "review_count": review_count,
            "description": generate_description(title, category),
            "features": generate_features(category),
            "image_url": f"https://picsum.photos/seed/{product_id}/500/500"
        })

with open("submission/dataset/products.json", "w") as f:
    json.dump(products, f, indent=4)

print("Generated 100 products successfully.")
