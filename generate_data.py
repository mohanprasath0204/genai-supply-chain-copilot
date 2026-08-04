import pandas as pd
import random

# Core EV components and assembly line stations
categories = [
    {"prefix": "BAT", "name": "Lithium Battery Module", "station": "Station 3 - Battery Assembly"},
    {"prefix": "HAR", "name": "Main Wiring Harness", "station": "Station 2 - Sub-Assembly"},
    {"prefix": "FAS", "name": "Industrial Fastener M6", "station": "Station 4 - Body Fitment"},
    {"prefix": "MCU", "name": "Motor Control Unit", "station": "Station 5 - Powertrain"},
    {"prefix": "CAS", "name": "Chassis Cast Frame", "station": "Station 1 - Frame Assembly"},
    {"prefix": "SUS", "name": "Front Suspension Strut", "station": "Station 1 - Frame Assembly"}
]

suppliers = ["VoltCharge India", "DynoWires Ltd", "Apex Components", "AutoCast Tech", "ElecDrive Systems"]

data = []

# Generate 350 highly realistic SKUs
for i in range(1, 351):
    cat = random.choice(categories)
    sku_id = f"ATH-{cat['prefix']}-{str(i).zfill(4)}"
    description = f"{cat['name']} - Ver {random.choice(['A', 'B', 'C'])}"
    station = cat['station']
    
    # Establish lean safety metrics
    safety_stock = random.randint(40, 150)
    reorder_point = safety_stock + random.randint(30, 100)
    
    # Introduce critical inventory shortages in roughly 15% of the data 
    is_bottleneck = random.random() < 0.15 
    if is_bottleneck:
        inventory_level = random.randint(5, safety_stock - 5)  # Critical stock level
    else:
        inventory_level = random.randint(reorder_point, reorder_point + 250)
        
    supplier = random.choice(suppliers)
    lead_time = random.randint(3, 12)
    
    data.append([sku_id, description, station, inventory_level, reorder_point, safety_stock, supplier, lead_time])

# Build the final dataframe
df = pd.DataFrame(data, columns=[
    "sku_id", "description", "station", "inventory_level", 
    "reorder_point", "safety_stock", "supplier_name", "lead_time_days"
])

# Save out to a clean CSV
df.to_csv("ev_inventory_data.csv", index=False)
print("SUCCESS: ev_inventory_data.csv generated successfully with 350 active SKUs!")