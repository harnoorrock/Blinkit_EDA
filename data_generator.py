import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_blinkit_data(num_records=1000):
    """
    Generate synthetic Blinkit grocery delivery data
    """
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Product categories
    categories = [
        'Fruits & Vegetables', 'Dairy & Eggs', 'Beverages', 
        'Snacks & Branded Foods', 'Bakery & Biscuits', 
        'Personal Care', 'Home Care', 'Kitchen & Garden',
        'Meat & Fish', 'Frozen Foods'
    ]
    
    # Popular products by category
    products_by_category = {
        'Fruits & Vegetables': ['Apples', 'Bananas', 'Tomatoes', 'Potatoes', 'Onions', 'Spinach'],
        'Dairy & Eggs': ['Milk', 'Eggs', 'Cheese', 'Yogurt', 'Butter', 'Paneer'],
        'Beverages': ['Coca Cola', 'Pepsi', 'Orange Juice', 'Tea', 'Coffee', 'Mineral Water'],
        'Snacks & Branded Foods': ['Lays Chips', 'Biscuits', 'Chocolates', 'Noodles', 'Cookies'],
        'Bakery & Biscuits': ['Bread', 'Cake', 'Croissant', 'Muffins', 'Rusk'],
        'Personal Care': ['Shampoo', 'Soap', 'Toothpaste', 'Deodorant', 'Face Wash'],
        'Home Care': ['Detergent', 'Floor Cleaner', 'Dish Wash', 'Air Freshener', 'Tissue Paper'],
        'Kitchen & Garden': ['Cooking Oil', 'Rice', 'Flour', 'Spices', 'Salt'],
        'Meat & Fish': ['Chicken', 'Fish', 'Mutton', 'Eggs', 'Prawns'],
        'Frozen Foods': ['Ice Cream', 'Frozen Peas', 'Frozen Chicken', 'Frozen Pizza']
    }
    
    # Cities
    cities = ['Delhi', 'Mumbai', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata', 'Pune']
    
    # Payment methods
    payment_methods = ['Credit Card', 'Debit Card', 'UPI', 'Cash on Delivery', 'Wallet']
    
    # Customer ratings
    ratings = [1, 2, 3, 4, 5]
    
    # Generate data
    data = []
    
    for i in range(num_records):
        order_id = f'BLK{1000 + i}'
        category = random.choice(categories)
        product = random.choice(products_by_category[category])
        quantity = random.randint(1, 5)
        price = round(random.uniform(10, 500), 2)
        total_amount = round(price * quantity, 2)
        
        # Generate random date in the last 30 days
        order_date = datetime.now() - timedelta(days=random.randint(0, 30))
        
        customer_city = random.choice(cities)
        payment_method = random.choice(payment_methods)
        delivery_time = random.randint(15, 45)  # minutes
        customer_rating = random.choice(ratings)
        
        # Weekend or weekday
        is_weekend = 1 if order_date.weekday() >= 5 else 0
        
        # Time of day
        hour = random.randint(6, 23)  # 6 AM to 11 PM
        if hour < 12:
            time_of_day = 'Morning'
        elif hour < 17:
            time_of_day = 'Afternoon'
        else:
            time_of_day = 'Evening'
        
        data.append({
            'order_id': order_id,
            'order_date': order_date,
            'category': category,
            'product_name': product,
            'quantity': quantity,
            'price': price,
            'total_amount': total_amount,
            'customer_city': customer_city,
            'payment_method': payment_method,
            'delivery_time': delivery_time,
            'customer_rating': customer_rating,
            'is_weekend': is_weekend,
            'time_of_day': time_of_day,
            'hour': hour
        })
    
    df = pd.DataFrame(data)
    return df

def save_data_to_csv(filename='blinkit_data.csv'):
    """
    Generate and save data to CSV file
    """
    df = generate_blinkit_data(2000)  # Generate 2000 records
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")
    print(f"Dataset shape: {df.shape}")
    print("\nSample data:")
    print(df.head())
    
    return df

if __name__ == "__main__":
    # Generate and save data when script is run directly
    df = save_data_to_csv('blinkit_data.csv')