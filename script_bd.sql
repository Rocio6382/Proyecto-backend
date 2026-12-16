-- Script de Creación de Base de Datos, Usuario y Permisos
-- Proyecto: Sistema de Inventario para PYMEs

CREATE DATABASE IF NOT EXISTS pyme_inventario_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'pyme_admin'@'localhost' IDENTIFIED BY 'Pyme_SecurePass_2026!';
CREATE USER IF NOT EXISTS 'pyme_admin'@'%' IDENTIFIED BY 'Pyme_SecurePass_2026!';

GRANT ALL PRIVILEGES ON pyme_inventario_db.* TO 'pyme_admin'@'localhost';
GRANT ALL PRIVILEGES ON pyme_inventario_db.* TO 'pyme_admin'@'%';

FLUSH PRIVILEGES;