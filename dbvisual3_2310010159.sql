-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Nov 16, 2025 at 09:58 AM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dbvisual3_2310010159`
--

-- --------------------------------------------------------

--
-- Table structure for table `pembayaran_zakat`
--

CREATE TABLE `pembayaran_zakat` (
  `id_pembayaran` int NOT NULL,
  `nm` varchar(50) NOT NULL,
  `tgl_byr` date NOT NULL,
  `jenis_zakat` varchar(50) NOT NULL,
  `no_hp` int NOT NULL,
  `alamat` varchar(50) NOT NULL,
  `jumlah_bayar` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `pembayaran_zakat`
--

INSERT INTO `pembayaran_zakat` (`id_pembayaran`, `nm`, `tgl_byr`, `jenis_zakat`, `no_hp`, `alamat`, `jumlah_bayar`) VALUES
(101, 'Rizki Firmansyah', '2025-03-15', 'Fitrah', 8211, 'Jl. Anggrek No. 2', 75000),
(102, 'Nadiya Putri', '2025-03-16', 'Fitrah', 2222, 'Jl. Teratai No. 7', 37500),
(103, 'Bagas Prayoga', '2025-03-17', 'Fitrah', 82333, 'Jl. Dahlia No. 10', 37500),
(104, 'Doni Saputra', '2025-03-18', 'Fitrah', 84444, 'Jl. Kamboja No. 11', 75000),
(105, 'Siti Aisyah', '2025-03-18', 'Fitrah', 825555, 'Jl. Kenari No. 8', 37500);

-- --------------------------------------------------------

--
-- Table structure for table `penerima_zakat`
--

CREATE TABLE `penerima_zakat` (
  `id_penerima` varchar(50) NOT NULL,
  `nama` varchar(50) NOT NULL,
  `tgl_terima` date NOT NULL,
  `kategori` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `alamat` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `jmlh_terima` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `penerima_zakat`
--

INSERT INTO `penerima_zakat` (`id_penerima`, `nama`, `tgl_terima`, `kategori`, `alamat`, `jmlh_terima`) VALUES
('PNR001', 'Slamet Widodo', '2025-03-20', 'Miskin', 'Jl. Flamboyan No. 4', '37500'),
('PNR002', 'Rahmawati', '2025-03-20', 'Fakir', 'Jl. Cemara No. 1', '37500'),
('PNR003', 'Dedi Kurnia', '2025-03-21', 'Gharim', 'Jl. Kenari No. 11', '37500'),
('PNR004', 'Sulastri', '2025-03-21', 'Amil', 'Jl. Sudirman No. 9', '37500'),
('PNR005', 'Ahmad Jafar', '2025-03-22', 'Ibnu Sabil', 'Jl. Jambu No. 15', '37500');

-- --------------------------------------------------------

--
-- Table structure for table `pengurus_mesjid`
--

CREATE TABLE `pengurus_mesjid` (
  `id_anggota` int NOT NULL,
  `nama` varchar(50) NOT NULL,
  `no_hp` int NOT NULL,
  `alamat` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `pengurus_mesjid`
--

INSERT INTO `pengurus_mesjid` (`id_anggota`, `nama`, `no_hp`, `alamat`) VALUES
(1, 'Ahmad Yusuf', 81234111, 'Jl. Melati No. 12'),
(2, 'Fahri Ramadhan', 2222, 'Jl. Kenanga No. 5'),
(3, 'Ust. Mulyadi', 84333, 'Jl. Mawar No. 9'),
(4, 'Dewi Sari', 812444, 'Jl. Cemara No. 7');

-- --------------------------------------------------------

--
-- Table structure for table `perhitungan_zakat`
--

CREATE TABLE `perhitungan_zakat` (
  `id_hitungan` int NOT NULL,
  `id_anggota` int DEFAULT NULL,
  `id_pembayaran` int DEFAULT NULL,
  `id_penerima` varchar(50) DEFAULT NULL,
  `tgl_hitung` date DEFAULT NULL,
  `jumlah` int DEFAULT NULL,
  `jumlah_orang` int DEFAULT NULL,
  `hasil_hitung` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `perhitungan_zakat`
--

INSERT INTO `perhitungan_zakat` (`id_hitungan`, `id_anggota`, `id_pembayaran`, `id_penerima`, `tgl_hitung`, `jumlah`, `jumlah_orang`, `hasil_hitung`) VALUES
(1, 1, 101, 'PNR001', '2025-03-20', 37500, 2, 75000),
(2, 2, 102, 'PNR002', '2025-03-20', 37500, 2, 75000),
(3, 3, 103, 'PNR003', '2025-03-21', 37500, 3, 112500),
(4, 4, 104, 'PNR004', '2025-03-21', 37500, 2, 75000),
(5, 1, 105, 'PNR005', '2025-03-22', 37500, 1, 37500);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `pembayaran_zakat`
--
ALTER TABLE `pembayaran_zakat`
  ADD PRIMARY KEY (`id_pembayaran`);

--
-- Indexes for table `penerima_zakat`
--
ALTER TABLE `penerima_zakat`
  ADD PRIMARY KEY (`id_penerima`);

--
-- Indexes for table `pengurus_mesjid`
--
ALTER TABLE `pengurus_mesjid`
  ADD PRIMARY KEY (`id_anggota`);

--
-- Indexes for table `perhitungan_zakat`
--
ALTER TABLE `perhitungan_zakat`
  ADD PRIMARY KEY (`id_hitungan`),
  ADD KEY `id_anggota` (`id_anggota`),
  ADD KEY `id_pembayaran` (`id_pembayaran`),
  ADD KEY `id_penerima` (`id_penerima`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `perhitungan_zakat`
--
ALTER TABLE `perhitungan_zakat`
  MODIFY `id_hitungan` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=891;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `perhitungan_zakat`
--
ALTER TABLE `perhitungan_zakat`
  ADD CONSTRAINT `perhitungan_zakat_ibfk_1` FOREIGN KEY (`id_anggota`) REFERENCES `pengurus_mesjid` (`id_anggota`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `perhitungan_zakat_ibfk_2` FOREIGN KEY (`id_pembayaran`) REFERENCES `pembayaran_zakat` (`id_pembayaran`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `perhitungan_zakat_ibfk_3` FOREIGN KEY (`id_penerima`) REFERENCES `penerima_zakat` (`id_penerima`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
