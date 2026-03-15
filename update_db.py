"""
Database Update Script
Run this script to add new columns to your existing database.
"""
import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'instance', 'malpani.db')

if not os.path.exists(db_path):
    print("Database not found. The app will create a new one when run.")
    exit()

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Add columns to TravelExpense
try:
    cursor.execute("ALTER TABLE travel_expense ADD COLUMN travel_mode VARCHAR(50)")
    print("Added travel_mode to travel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE travel_expense ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to travel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE travel_expense ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to travel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE travel_expense ADD COLUMN approved_date DATETIME")
    print("Added approved_date to travel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE travel_expense ADD COLUMN remarks TEXT")
    print("Added remarks to travel_expense")
except:
    pass

# Add columns to FuelExpense
try:
    cursor.execute("ALTER TABLE fuel_expense ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to fuel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE fuel_expense ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to fuel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE fuel_expense ADD COLUMN approved_date DATETIME")
    print("Added approved_date to fuel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE fuel_expense ADD COLUMN remarks TEXT")
    print("Added remarks to fuel_expense")
except:
    pass

# Add columns to FoodExpense
try:
    cursor.execute("ALTER TABLE food_expense ADD COLUMN meal_type VARCHAR(50)")
    print("Added meal_type to food_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE food_expense ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to food_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE food_expense ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to food_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE food_expense ADD COLUMN approved_date DATETIME")
    print("Added approved_date to food_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE food_expense ADD COLUMN remarks TEXT")
    print("Added remarks to food_expense")
except:
    pass

# Add columns to StationaryExpense
try:
    cursor.execute("ALTER TABLE stationary_expense ADD COLUMN item_category VARCHAR(50)")
    print("Added item_category to stationary_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE stationary_expense ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to stationary_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE stationary_expense ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to stationary_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE stationary_expense ADD COLUMN approved_date DATETIME")
    print("Added approved_date to stationary_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE stationary_expense ADD COLUMN remarks TEXT")
    print("Added remarks to stationary_expense")
except:
    pass

# Add columns to HotelExpense
try:
    cursor.execute("ALTER TABLE hotel_expense ADD COLUMN room_type VARCHAR(50)")
    print("Added room_type to hotel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE hotel_expense ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to hotel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE hotel_expense ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to hotel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE hotel_expense ADD COLUMN approved_date DATETIME")
    print("Added approved_date to hotel_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE hotel_expense ADD COLUMN remarks TEXT")
    print("Added remarks to hotel_expense")
except:
    pass

# Add columns to MedicalExpense
try:
    cursor.execute("ALTER TABLE medical_expense ADD COLUMN expense_type VARCHAR(50)")
    print("Added expense_type to medical_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE medical_expense ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to medical_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE medical_expense ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to medical_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE medical_expense ADD COLUMN approved_date DATETIME")
    print("Added approved_date to medical_expense")
except:
    pass

try:
    cursor.execute("ALTER TABLE medical_expense ADD COLUMN remarks TEXT")
    print("Added remarks to medical_expense")
except:
    pass

# Add columns to Purchase
try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN material_type VARCHAR(50)")
    print("Added material_type to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN item_category VARCHAR(50)")
    print("Added item_category to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN gift_type VARCHAR(50)")
    print("Added gift_type to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN holiday_type VARCHAR(50)")
    print("Added holiday_type to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN purchase_type VARCHAR(50)")
    print("Added purchase_type to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN status VARCHAR(20) DEFAULT 'Pending'")
    print("Added status to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN approved_by VARCHAR(200)")
    print("Added approved_by to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN approved_date DATETIME")
    print("Added approved_date to purchase")
except:
    pass

try:
    cursor.execute("ALTER TABLE purchase ADD COLUMN remarks TEXT")
    print("Added remarks to purchase")
except:
    pass

conn.commit()
conn.close()

print("\nDatabase update completed successfully!")
print("You can now run your Flask app.")

