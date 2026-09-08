-- Active: 1777398680923@@127.0.0.1@3306@mysql
CREATE DATABASE MedicalDB;

USE MedicalDB;

CREATE TABLE Patients (
    patient_id INT PRIMARY KEY AUTO_INCREMENT,
name VARCHAR(50),
age INT,
gender ENUM('Male', 'Female', 'Other'),
diagnosis VARCHAR(100),
treatment VARCHAR(100),
admission_date DATE );

USE MedicalDB;

Select*from patients;

INSERT INTO patients (patient_id, name, age, gender, diagnosis, treatment, admission date) VALUES  
    (1, 'Ram', 20, 'Male', 'Mental health', 'Take care of your physical health', '2024-06-06'),  
    (2, 'Mohammed', 50, 'Male', 'cardiovascular disease', 'Control blood pressure', '2024-06-07'),  
    (3, 'Sunita', 45, 'Female', 'Lower respiratory disease', 'drinking plenty of fluids', '2024-06-08'),  
    (4, 'Sri', 65, 'Female', 'heart disease', 'Statins', '2024-06-09'),  
    (5, 'Sumit', 30, 'Male', 'Diabetes', 'Control sugar level', '2024-06-10');
