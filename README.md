# E-Commerce Product Management System

A simple E-Commerce Product Management System built using Python and MySQL.

## Features

- Add new products
- View all products
- Update product details
- Delete products
- Search products
- Count total products
- Check low-stock products

## Technologies Used

- Python
- MySQL
- mysql-connector-python

## Project Files

- `DataBase.py` - Database connection
- `CreateProducts.py` - Add new product
- `ShowProducts.py` - Display products
- `UpdateProducts.py` - Update product
- `DeleteProducts.py` - Delete product
- `SearchProducts.py` - Search product
- `ProductCount.py` - Count products
- `LowStockProducts.py` - Show low-stock products

## Database

Database Name:

`ecommerce_db`

Main Table:

`products`

Table Columns:

- `product_id`
- `product_name`
- `category`
- `price`
- `stock`

## How to Run

1. Start MySQL Server.
2. Create the `ecommerce_db` database.
3. Install MySQL Connector:

```bash
pip install mysql-connector-python