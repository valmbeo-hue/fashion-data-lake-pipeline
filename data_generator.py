import json 
import random 
from datetime import datetime

def generate_sample_data(filename="raw_data.json", count=100): 
""" 
This function creates a file called 'raw_data.json' filled with fake fashion shopping events.
""" 
categories = ['Shoes', 'Clothing', 'Accessories', 'Beauty']
actions = ['view', 'add_to_cart', 'purchase'] 

data = [] 

# We are creating 100 fake 'clicks' or 'purchases'
for i in range(count): 
event = { 
"event_id": f"evt_{random.randint(1000, 9999)}",
"timestamp": datetime.now().isoformat(), 
"user_id": f"user_{random.randint(1, 500)}", # This is the sensitive data! 
"action": random.choice(actions),
"product_id": f"SKU-{random.randint(100, 200)}",
"category":random.choice(categories), 
"price": round(random.uniform(15.0, 350.0), 2),
"currency": "EUR" 
} 
data.append(event) 

# This part saves the list into a file
with open(filename, "w") as f: 
json.dump(data, f, indent=4) 

print(f"Done! Created {count} fake events in {filename}")

if __name__ == "__main__": 
generate_sample_data()
