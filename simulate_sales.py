import random
import time
from datetime import datetime
from sqlalchemy import create_engine

# Connect to PostgreSQL
engine = create_engine('postgresql://postgres:@localhost:5432/sales_dashboard')

# Sample data
regions = ['North', 'South', 'East', 'West']
products = ['Product A', 'Product B', 'Product C', 'Product D']

print("Sales simulator started... Press Ctrl+C to stop.")

while True:
    #Generate Multiple Records per iterations
    for i in range(10): #Insert 10 records at a time
        region = random.choice(regions)
        product = random.choice(products)
        quantity = random.randint(1, 10)
        total_sales = round(random.uniform(50, 500), 2)
        
        insert_query = f"""
        INSERT INTO sales_data (region, product, quantity, total_sales, sale_time)
        VALUES ('{region}', '{product}', {quantity}, {total_sales}, '{datetime.now()}');
        """

        with engine.connect() as conn:
            conn.execute(insert_query)
            print(f"Inserted: {region}, {product}, {quantity}, ${total_sales}")

    print(f"Batch of 10 inserted at {datetime.now()}")
    time.sleep(10)  # Wait 10 seconds before next insert