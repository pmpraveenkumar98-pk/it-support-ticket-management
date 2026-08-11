CREATE DATABASE IF NOT EXISTS supportdb;

USE supportdb;

CREATE TABLE IF NOT EXISTS tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_name VARCHAR(100),
    employee_id VARCHAR(30),
    email VARCHAR(100),
    phone VARCHAR(20),
    department VARCHAR(50),
    priority VARCHAR(20),
    category VARCHAR(50),
    title VARCHAR(150),
    description TEXT,
    status VARCHAR(20) DEFAULT 'Open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
