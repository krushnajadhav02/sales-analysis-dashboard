import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_retail_dataset(output_path, num_rows=2000, start_date='2022-01-01', end_date='2023-12-31'):
    """
    Generates a realistic retail dataset with trends and regional variations.
    """
    np.random.seed(42) # For reproducibility
    
    # Define realistic dimensions
    regions = ['North', 'South', 'East', 'West']
    regional_weights = [0.2, 0.3, 0.25, 0.25]
    
    categories = {
        'Technology': ['Phones', 'Laptops', 'Accessories', 'Copiers'],
        'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
        'Office Supplies': ['Pens', 'Paper', 'Binders', 'Storage', 'Art']
    }
    
    cat_props = {'Technology': 0.2, 'Furniture': 0.25, 'Office Supplies': 0.55}
    
    # Generate dates with seasonality (more sales near end of year)
    s_date = datetime.strptime(start_date, '%Y-%m-%d')
    e_date = datetime.strptime(end_date, '%Y-%m-%d')
    date_range = (e_date - s_date).days
    
    # Create random dates, heavily weighted towards end of year (Q4)
    dates = []
    for _ in range(num_rows):
        random_day = np.random.randint(0, date_range)
        current_date = s_date + timedelta(days=random_day)
        # 30% chance to move a random date to Nov/Dec for holiday season effect
        if np.random.rand() < 0.3:
            target_month = np.random.choice([11, 12])
            target_day = current_date.day
            # Handle days out of range for November
            if target_month == 11 and target_day == 31:
                target_day = 30
            current_date = current_date.replace(month=target_month, day=target_day)
        dates.append(current_date)
        
    dates.sort() # Sort dates to simulate chronological order
    
    # Generate data
    data = []
    for i in range(num_rows):
        order_id = f"ORD-{dates[i].strftime('%Y')}-{10000 + i}"
        date = dates[i]
        
        # Region selection
        region = np.random.choice(regions, p=regional_weights)
        
        # Category & Sub-Category
        category = np.random.choice(list(cat_props.keys()), p=list(cat_props.values()))
        sub_category = np.random.choice(categories[category])
        
        # Product Name
        product = f"{category[:3].upper()}-{sub_category[:3].upper()}-{np.random.randint(100, 999)}"
        
        # Quantity
        quantity = np.random.randint(1, 15)
        
        # Base price depends on category
        if category == 'Technology':
            base_price = np.random.uniform(100, 1500)
            margin = np.random.uniform(0.1, 0.4)
        elif category == 'Furniture':
            base_price = np.random.uniform(50, 800)
            margin = np.random.uniform(0.05, 0.25)
        else:
            base_price = np.random.uniform(5, 100)
            margin = np.random.uniform(0.2, 0.6)
            
        # Regional Variation: West region performs 15% better, South has 10% lower profit margin
        if region == 'West':
            base_price *= 1.15
        if region == 'South':
            margin *= 0.9
            
        # Add trends: prices slightly increase over time (inflation)
        days_passed = (date - s_date).days
        inflation_factor = 1 + (days_passed / 365.0) * 0.05
        base_price *= inflation_factor
        
        sales = round(base_price * quantity, 2)
        
        # Introduce some random negative profits (discounts/returns)
        if np.random.rand() < 0.1: # 10% chance
            margin = np.random.uniform(-0.3, 0.05)
            
        profit = round(sales * margin, 2)
        
        data.append([
            order_id, date.strftime('%Y-%m-%d'), region, category, sub_category, 
            product, quantity, sales, profit
        ])
        
    df = pd.DataFrame(data, columns=[
        'Order ID', 'Date', 'Region', 'Category', 'Sub-Category', 
        'Product Name', 'Quantity', 'Sales', 'Profit'
    ])
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Dataset generated with {num_rows} rows at {output_path}")
    return df

if __name__ == "__main__":
    output_csv = os.path.join(os.path.dirname(__file__), "..", "data", "retail_sales.csv")
    generate_retail_dataset(output_csv)
