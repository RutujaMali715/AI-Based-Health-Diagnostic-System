CREATE DATABASE IF NOT EXISTS ai_health;

USE ai_health;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);


ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
ALTER USER 'root'@'localhost' IDENTIFIED BY 'Rutuja@10'


CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    symptoms TEXT,
    predicted_disease VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

ALTER TABLE predictions
ADD COLUMN description TEXT,
ADD COLUMN precautions TEXT,
ADD COLUMN medications TEXT,
ADD COLUMN diets TEXT,
ADD COLUMN workouts TEXT;

ALTER TABLE users ADD COLUMN email VARCHAR(255);

SELECT id, username, email FROM users WHERE id = 2;

SELECT * from users;

CREATE TABLE available_medicines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    image_url TEXT,
    price DECIMAL(8,2)
);

INSERT INTO available_medicines (name, image_url, price) VALUES
('Paracetamol', 'https://cdn-icons-png.flaticon.com/512/1043/1043923.png', 25.00),
('Ibuprofen', 'https://cdn-icons-png.flaticon.com/512/3186/3186709.png', 30.50),
('Metformin', 'https://cdn-icons-png.flaticon.com/512/2750/2750670.png', 40.00);

CREATE TABLE orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    ordered_meds TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

ALTER TABLE orders ADD COLUMN full_name VARCHAR(100);
ALTER TABLE orders ADD COLUMN address TEXT;
ALTER TABLE orders ADD COLUMN phone VARCHAR(15);
ALTER TABLE orders ADD COLUMN total_amount DECIMAL(10, 2);

CREATE TABLE medicine_orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    full_name VARCHAR(100),
    email VARCHAR(100),
    address TEXT,
    medicines TEXT,
    total_amount FLOAT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE medicine_orders ADD COLUMN phone VARCHAR(20);

SHOW TABLES;
SELECT * from users;

CREATE TABLE medicine_orders (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  full_name VARCHAR(100),
  email VARCHAR(100),
  address TEXT,
  cart_summary TEXT,
  order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE medicine_orders ADD COLUMN total_amount DECIMAL(10,2) DEFAULT 0;

DROP TABLE medicine_orders;

CREATE TABLE medicine_orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100),
    email VARCHAR(100),
    address TEXT,
    medicines TEXT,
    total_amount FLOAT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE medicine_orders ADD COLUMN user_id INT;

CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    gender VARCHAR(10),
    age INT,
    phone VARCHAR(15),
    email VARCHAR(100),
    address TEXT,
    medical_history TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE patients ADD COLUMN user_id INT;

Select * from patients;

ALTER TABLE patients
ADD CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES users(id);

SHOW COLUMNS FROM patients LIKE 'user_id';

ALTER TABLE patients ADD COLUMN assigned_doctor VARCHAR(100);

ALTER TABLE appointments ADD COLUMN assigned_doctor VARCHAR(100);
