import os

class Config:
    # SQL Server connection string using Windows Authentication (trusted_connection=yes)
    # Default is localhost with ODBC Driver 17 for SQL Server.
    # Note: If you encounter SSL handshake error with newer drivers, you can append: &trustServerCertificate=yes
    # SQL Server connection string pointing to SQLEXPRESS instance
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "mssql+pyodbc://@localhost\\SQLEXPRESS/CoffeeShopDB?"
        "driver=ODBC+Driver+17+for+SQL+Server"
        "&trusted_connection=yes"
    )
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "coffee-shop-secret-key-12345")
