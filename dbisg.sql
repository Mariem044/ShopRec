-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: May 07, 2025 at 06:37 PM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `database`
--

-- --------------------------------------------------------

--
-- Table structure for table `notes`
--

CREATE TABLE `notes` (
  `id` int(11) NOT NULL,
  `id_user` int(11) NOT NULL,
  `id_produit` int(11) NOT NULL,
  `note` int(11) NOT NULL CHECK (`note` between 1 and 5),
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `notes`
--

INSERT INTO `notes` (`id`, `id_user`, `id_produit`, `note`, `created_at`) VALUES
(6, 2, 1, 5, '2025-05-07 15:43:05'),
(7, 2, 10, 5, '2025-05-07 15:50:28'),
(8, 2, 2, 2, '2025-05-07 16:21:49'),
(9, 2, 8, 1, '2025-05-07 16:22:03'),
(10, 2, 15, 3, '2025-05-07 16:22:14'),
(11, 3, 2, 5, '2025-05-07 16:22:54');

-- --------------------------------------------------------

--
-- Table structure for table `produit`
--

CREATE TABLE `produit` (
  `id` int(11) NOT NULL,
  `nom` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `produit`
--

INSERT INTO `produit` (`id`, `nom`, `description`, `created_at`) VALUES
(1, 'Smartphone X', 'Latest smartphone with advanced camera features and long battery life', '2025-05-07 13:50:54'),
(2, 'Wireless Earbuds', 'Noise cancelling wireless earbuds with 24h battery', '2025-05-07 13:50:54'),
(3, 'Smart Watch', 'Fitness tracker with heart rate monitor and GPS', '2025-05-07 13:50:54'),
(4, 'Laptop Pro', 'High performance laptop with 16GB RAM and 1TB SSD', '2025-05-07 13:50:54'),
(5, 'Bluetooth Speaker', 'Portable speaker with 20h playtime and waterproof design', '2025-05-07 13:50:54'),
(6, '4K TV', '55 inch 4K smart TV with HDR support', '2025-05-07 13:50:54'),
(7, 'Gaming Console', 'Next-gen gaming console with 1TB storage', '2025-05-07 13:50:54'),
(8, 'Digital Camera', 'Mirrorless camera with 4K video recording', '2025-05-07 13:50:54'),
(9, 'Tablet', '10 inch tablet with stylus support', '2025-05-07 13:50:54'),
(10, 'Headphones', 'Over-ear headphones with active noise cancellation', '2025-05-07 13:50:54'),
(11, 'External SSD', '1TB portable SSD with USB-C connection', '2025-05-07 13:50:54'),
(12, 'Monitor', '27 inch QHD monitor with 144Hz refresh rate', '2025-05-07 13:50:54'),
(13, 'Keyboard', 'Mechanical keyboard with RGB lighting', '2025-05-07 13:50:54'),
(14, 'Mouse', 'Wireless gaming mouse with 16000 DPI', '2025-05-07 13:50:54'),
(15, 'Router', 'WiFi 6 router with mesh support', '2025-05-07 13:50:54'),
(16, 'Printer', 'All-in-one wireless printer with scanner', '2025-05-07 13:50:54'),
(17, 'Projector', 'Full HD projector with 3000 lumens', '2025-05-07 13:50:54'),
(18, 'Smart Bulb', 'RGB smart bulb with voice control', '2025-05-07 13:50:54'),
(19, 'Fitness Band', 'Waterproof fitness tracker with sleep monitoring', '2025-05-07 13:50:54'),
(20, 'Power Bank', '20000mAh power bank with fast charging', '2025-05-07 13:50:54');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE `user` (
  `id` int(11) NOT NULL,
  `nom` varchar(100) NOT NULL,
  `login` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `adresse` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`id`, `nom`, `login`, `password`, `adresse`, `created_at`) VALUES
(1, 'John Doe', 'johndoe', 'password123', '123 Main St, Anytown', '2025-05-07 13:50:54'),
(2, 'amouna ben ali', 'amoun ', 'amoun$', 'amouna.benali@gmail.com', '2025-05-07 14:12:18'),
(3, 'Mariem Ben Ali', 'marieeeeem', 'marieeeeem$', 'marieeeeem@gmail.com', '2025-05-07 16:22:44');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `notes`
--
ALTER TABLE `notes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_rating` (`id_user`,`id_produit`),
  ADD KEY `id_produit` (`id_produit`);

--
-- Indexes for table `produit`
--
ALTER TABLE `produit`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `user`
--
ALTER TABLE `user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `login` (`login`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `notes`
--
ALTER TABLE `notes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `produit`
--
ALTER TABLE `produit`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT for table `user`
--
ALTER TABLE `user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `notes`
--
ALTER TABLE `notes`
  ADD CONSTRAINT `notes_ibfk_1` FOREIGN KEY (`id_user`) REFERENCES `user` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `notes_ibfk_2` FOREIGN KEY (`id_produit`) REFERENCES `produit` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
