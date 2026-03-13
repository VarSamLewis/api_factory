import sqlite3
from faker import Faker
import random

fake = Faker()
conn = sqlite3.connect('sales_data.db')
cursor = conn.cursor()

cursor.execute('DROP TABLE IF EXISTS Sales')
cursor.execute('DROP TABLE IF EXISTS Products')
cursor.execute('DROP TABLE IF EXISTS Customers')
cursor.execute('DROP TABLE IF EXISTS Categories')

cursor.execute('''
    CREATE TABLE Categories (
        category_id INTEGER PRIMARY KEY,
        category_name TEXT UNIQUE NOT NULL
    )
''')

cursor.execute('''
    CREATE TABLE Products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        unit_price REAL NOT NULL,
        category_id INTEGER,
        FOREIGN KEY (category_id) REFERENCES Categories (category_id)
    )
''')

cursor.execute('''
    CREATE TABLE Customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT NOT NULL,
        loyalty_discount REAL DEFAULT 0.0
    )
''')

cursor.execute('''
    CREATE TABLE Sales (
        sale_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product_id INTEGER,
        quantity INTEGER NOT NULL,
        sale_date DATE,
        FOREIGN KEY (customer_id) REFERENCES Customers (customer_id),
        FOREIGN KEY (product_id) REFERENCES Products (product_id)
    )
''')

categories = ['Electronics', 'Home Office', 'Software', 'Accessories']
for cat in categories:
    cursor.execute('INSERT INTO Categories (category_name) VALUES (?)', (cat,))

for _ in range(20):
    cursor.execute('INSERT INTO Products (product_name, unit_price, category_id) VALUES (?, ?, ?)',
                   (fake.ecommerce_name() if hasattr(fake, 'ecommerce_name') else fake.word().title(), 
                    round(random.uniform(10.0, 500.0), 2), 
                    random.randint(1, 4)))

for _ in range(30):
    cursor.execute('INSERT INTO Customers (customer_name, loyalty_discount) VALUES (?, ?)',
                   (fake.name(), round(random.uniform(0.0, 0.15), 2)))

for _ in range(100):
    cursor.execute('INSERT INTO Sales (customer_id, product_id, quantity, sale_date) VALUES (?, ?, ?, ?)',
                   (random.randint(1, 30), 
                    random.randint(1, 20), 
                    random.randint(1, 10), 
                    fake.date_this_year()))

conn.commit()

cursor.execute('''
    SELECT 
        s.sale_id, 
        c.customer_name, 
        p.product_name, 
        cat.category_name,
        s.quantity, 
        p.unit_price,
        (s.quantity * p.unit_price * (1 - c.loyalty_discount)) AS total_price
    FROM Sales s
    JOIN Customers c ON s.customer_id = c.customer_id
    JOIN Products p ON s.product_id = p.product_id
    JOIN Categories cat ON p.category_id = cat.category_id
    LIMIT 10
''')

for row in cursor.fetchall():
    print(row)

conn.close()

