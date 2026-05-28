-- SQL Script to initialize CoffeeShopDB database and tables
-- Target Database: CoffeeShopDB (Please create this database in your SQL Server first)
-- Run: CREATE DATABASE CoffeeShopDB; and then execute this script.

-- Drop existing tables in reverse dependency order
IF OBJECT_ID('dbo.Products', 'U') IS NOT NULL DROP TABLE dbo.Products;
IF OBJECT_ID('dbo.Categories', 'U') IS NOT NULL DROP TABLE dbo.Categories;

-- Create Categories Table
CREATE TABLE Categories (
    Id INT PRIMARY KEY IDENTITY(1,1),
    Name NVARCHAR(100) NOT NULL
);

-- Create Products Table
CREATE TABLE Products (
    Id INT PRIMARY KEY IDENTITY(1,1),
    Name NVARCHAR(255) NOT NULL,
    Price DECIMAL(18,2) NOT NULL,
    Description NVARCHAR(MAX) NULL,
    Image_URL NVARCHAR(500) NULL,
    Category_Id INT NULL,
    Status NVARCHAR(50) NOT NULL DEFAULT N'Còn hàng',
    Created_At DATETIME DEFAULT GETDATE(),

    FOREIGN KEY (Category_Id)
    REFERENCES Categories(Id) ON DELETE SET NULL
);

-- Seed Categories
INSERT INTO Categories (Name) VALUES 
(N'Cà phê pha máy'),
(N'Cà phê truyền thống'),
(N'Trà trái cây');

-- Seed Products (at least 10 products matching the categories)
-- Category_Id 1: Cà phê pha máy
-- Category_Id 2: Cà phê truyền thống
-- Category_Id 3: Trà trái cây

INSERT INTO Products (Name, Price, Description, Image_URL, Category_Id, Status) VALUES
(N'Espresso Đậm Đà', 35000.00, N'Hương vị espresso nguyên chất đậm vị, đắng nhẹ hậu ngọt sâu lắng kéo dài.', 'https://images.unsplash.com/photo-1510707577719-ee7c213af59b?w=600&auto=format&fit=crop&q=60', 1, N'Còn hàng'),
(N'Cafe Latte Mịn Màng', 45000.00, N'Sự kết hợp hoàn hảo giữa espresso đậm đà cùng sữa nóng đánh bọt mịn màng nghệ thuật.', 'https://images.unsplash.com/photo-1570968915860-54d5c301fc9f?w=600&auto=format&fit=crop&q=60', 1, N'Còn hàng'),
(N'Cappuccino Thơm Ngon', 45000.00, N'Tỷ lệ cân bằng giữa espresso, sữa nóng và lớp bọt sữa dày bồng bềnh rắc bột cacao.', 'https://images.unsplash.com/photo-1534778101976-62847782c213?w=600&auto=format&fit=crop&q=60', 1, N'Còn hàng'),
(N'Americano Đá', 39000.00, N'Ly espresso pha loãng với nước tinh khiết lạnh mang lại trải nghiệm thanh mát sảng khoái.', 'https://images.unsplash.com/photo-1551046713-2d2c1c69b1a0?w=600&auto=format&fit=crop&q=60', 1, N'Còn hàng'),
(N'Cà Phê Đen Đá', 25000.00, N'Hương vị cà phê phin Việt Nam đậm đà truyền thống khó phai, chuẩn vị mộc mạc.', 'https://images.unsplash.com/photo-1485808191679-5f86510681a2?w=600&auto=format&fit=crop&q=60', 2, N'Còn hàng'),
(N'Cà Phê Sữa Đá', 29000.00, N'Sự hòa quyện hoàn hảo giữa nước cốt cà phê phin đậm đà cùng sữa đặc béo ngậy.', 'https://images.unsplash.com/photo-1541167760496-1628856ab772?w=600&auto=format&fit=crop&q=60', 2, N'Còn hàng'),
(N'Bạc Xỉu Sài Gòn', 32000.00, N'Dành cho những người thích uống ngọt thơm đậm đà vị sữa béo ngậy xen lẫn hương vị cafe nhẹ.', 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=600&auto=format&fit=crop&q=60', 2, N'Còn hàng'),
(N'Trà Đào Cam Sả', 42000.00, N'Trà đào thanh mát quyện cùng cam tươi thơm dịu và sả đập dập thơm nồng nàn.', 'https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=600&auto=format&fit=crop&q=60', 3, N'Còn hàng'),
(N'Trà Vải Sen Vàng', 45000.00, N'Trà thanh ngọt vị vải kết hợp với hạt sen bùi bùi giòn dai rất vui miệng.', 'https://images.unsplash.com/photo-1497534446932-c925b458314e?w=600&auto=format&fit=crop&q=60', 3, N'Còn hàng'),
(N'Trà Dâu Tây Thanh Mát', 45000.00, N'Trà trái cây thơm nồng vị dâu tây tươi mọng, ngọt ngào mát lạnh ngày hè.', 'https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?w=600&auto=format&fit=crop&q=60', 3, N'Hết hàng');
