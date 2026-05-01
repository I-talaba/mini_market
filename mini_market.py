"""mini market loyihasi"""

import sqlite3
conn = sqlite3.connect('market.db')
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS products (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL UNIQUE,
price REAL NOT NULL,
stock_quantity INTEGER NOT NULL)""")

conn.commit()
# print("\n'poducts' Jadvali yaratildi!📋")
# # # ## Insert
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('shakar',12000,5)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('moy',23000,15)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('un',8000,10)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('gosht',135000,3)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('kartoshka',6000,7)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('olma',14000,4)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('piyoz',1500,11)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('suv',2000,1)")
# cur.execute("INSERT OR REPLACE INTO products (name,price,stock_quantity) VALUES ('baliq',35000,9)")
# conn.commit()
# print("Maxsulotlar qo'shildi!🛒")

cur.execute("SELECT * FROM products")
result = cur.fetchall()
print('\nMaxsulotlar ro\'yxati:')
for row in result:
    print(f"ID: {row[0]},name: {row[1]},price: {row[2]}-so'm,miqdor: {row[3]}-dona")


cur.execute("SELECT  name,price FROM products WHERE price <= 8000 ")
result = cur.fetchall()
print("Narxi 5000 so'mdan kam maxsulotlar ro'yxati:")
for row in result:
    print(f"name: {row[0]} - price: {row[1]}-so'm")

def update_product_price(p_name,new_price):
    conn = sqlite3.connect('market.db')
    cur = conn.cursor()
    cur.execute("UPDATE products SET price = ? WHERE name = ?",(new_price,p_name))
    conn.commit()
    conn.close()
    print(f"{p_name} narxi yangilandi")

update_product_price("shakar",13000)
cur.execute("SELECT * FROM products")
result = cur.fetchall()
print('\nMaxsulotlar ro\'yxati:')
for row in result:
    print(f"ID: {row[0]},name: {row[1]},price: {row[2]}-so'm,miqdor: {row[3]}-dona")


cur.execute("SELECT MAX(price) FROM products")
result = cur.fetchall()
print('\nMaxsulotlar ro\'yxati:')
if result:
    print(f"MAX {result[0]}")

new_price = 135000*0.9

cur.execute("UPDATE products SET price = ? WHERE price =  ?",(new_price,135000))
cur.execute("SELECT * FROM products")
result = cur.fetchall()
print('\nMaxsulotlar ro\'yxati:')
for row in result:
    print(f"ID: {row[0]},name: {row[1]},price: {row[2]}-so'm,miqdor: {row[3]}-dona")
conn.close()