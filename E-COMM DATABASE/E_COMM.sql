-- CREATE DATABASE IF NOT EXISTS ecommerce_db;
USE ecommerce_db;
-- SHOW DATABASES;

-- CREATE TABLE customers (
-- customer_id INT AUTO_INCREMENT PRIMARY KEY , 
-- name VARCHAR (50) NOT NULL , 
-- email VARCHAR(50) UNIQUE NOT NULL ,
-- phone VARCHAR(50)
-- );

-- SELECT * FROM customers;

-- INSERT INTO customers (name , email , phone)
-- VALUES 
-- ('Rahul Sharma', 'rahul@gmail.com', '9876543210'),
-- ('Ayesha Khan', 'ayesha@gmail.com', '9876543211'),
-- ('Amit Patil', 'amit@gmail.com', '9876543212');

-- CREATE TABLE products (
-- product_id INT AUTO_INCREMENT PRIMARY KEY ,
-- product_name VARCHAR(50) NOT NULL ,
-- category VARCHAR(50) , 
-- price DECIMAL(12,2) NOT NULL ,
-- stock INT DEFAULT 0
-- );

-- INSERT INTO products (product_name, category, price, stock)
-- VALUES
-- ('Laptop', 'Electronics', 55000.00, 10),
-- ('Wireless Mouse', 'Electronics', 800.00, 25),
-- ('Keyboard', 'Electronics', 1500.00, 20),
-- ('Headphones', 'Accessories', 2500.00, 15),
-- ('Backpack', 'Bags', 1800.00, 30);

-- SELECT * FROM products;

-- CREATE TABLE orders (
-- order_id INT AUTO_INCREMENT PRIMARY KEY ,
-- customer_id INT NOT NULL , 
-- customer_date DATE NOT NULL ,
-- total_amount DECIMAL (12, 2) DEFAULT 0 ,
-- status VARCHAR(50) DEFAULT 'Pending' ,
--  FOREIGN KEY (customer_id)
--         REFERENCES customers(customer_id)
-- );

-- CREATE TABLE order_items (
--     order_item_id INT AUTO_INCREMENT PRIMARY KEY,
--     order_id INT NOT NULL,
--     product_id INT NOT NULL,
--     quantity INT NOT NULL,
--     price DECIMAL(10,2) NOT NULL,

--     FOREIGN KEY (order_id)
--         REFERENCES orders(order_id),

--     FOREIGN KEY (product_id)
--         REFERENCES products(product_id)
-- );

-- INSERT INTO order_items (order_id, product_id, quantity, price)
-- VALUES
-- (1, 1, 1, 55000.00),
-- (1, 2, 1, 800.00),
-- (1, 3, 1, 1500.00);

-- SELECT
--     o.order_id,
--     c.name AS customer_name,
--     p.product_name,
--     oi.quantity,
--     oi.price,
--     (oi.quantity * oi.price) AS item_total,
--     o.status
-- FROM orders o
-- JOIN customers c
--     ON o.customer_id = c.customer_id
-- JOIN order_items oi
--     ON o.order_id = oi.order_id
-- JOIN products p
--     ON oi.product_id = p.product_id
-- WHERE o.order_id = 1;

