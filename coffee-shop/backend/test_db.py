import pyodbc

connection_string = (
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost\\SQLEXPRESS;'
    'DATABASE=CoffeeShopDB;'
    'Trusted_Connection=yes;'
)

print("Testing SQL Server Connection...")
print("Connection String:", connection_string)

try:
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()
    cursor.execute("SELECT @@VERSION")
    row = cursor.fetchone()
    print("\n[SUCCESS] Connected Successfully!")
    print("SQL Server Version:", row[0])
    
    # Query categories count
    cursor.execute("SELECT COUNT(*) FROM Categories")
    cat_count = cursor.fetchone()[0]
    print(f"Number of categories in DB: {cat_count}")
    
    # Query products count
    cursor.execute("SELECT COUNT(*) FROM Products")
    prod_count = cursor.fetchone()[0]
    print(f"Number of products in DB: {prod_count}")
    
    conn.close()
except Exception as e:
    print("\n[FAILURE] Connection failed!")
    print("Error details:", str(e))
    print("\nSuggestions:")
    print("1. Verify that SQL Server Local Service is running.")
    print("2. Verify that 'CoffeeShopDB' database exists. (Create it via SQL Server Management Studio using 'CREATE DATABASE CoffeeShopDB;')")
    print("3. Ensure that 'ODBC Driver 17 for SQL Server' is installed on your Windows system.")
    print("4. If using a custom SQL Server instance (e.g. SQLEXPRESS), modify SERVER=localhost to SERVER=localhost\\SQLEXPRESS.")
