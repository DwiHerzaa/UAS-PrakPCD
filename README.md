# Project Pengolahan Citra - Filter Restorasi

Program ini mendemonstrasikan penggunaan berbagai filter untuk restorasi citra yang terkena noise Salt & Pepper.

## Fitur

- **Penambahan Noise**: Salt & Pepper noise dengan tingkat yang dapat disesuaikan
- **Filter Restorasi**:
  - Mean Filter (Average Filter)
  - Median Filter
  - Wiener Filter
- **Evaluasi**: Perhitungan PSNR (Peak Signal-to-Noise Ratio)
- **Visualisasi**: Perbandingan hasil semua filter

## Instalasi

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Cara Menggunakan

1. Jalankan program:
```bash
python image_restoration.py
```

2. Pilih mode:
   - Mode 1: Masukkan path gambar sendiri
   - Mode 2: Gunakan gambar contoh (sample.jpg)

3. Tentukan tingkat noise (opsional, default: 0.02)

4. Program akan:
   - Menambahkan noise pada gambar
   - Menerapkan ketiga filter
   - Menghitung PSNR untuk setiap filter
   - Menyimpan semua hasil di folder `output/`
   - Menampilkan perbandingan visual

## Output

Semua hasil disimpan di folder `output/`:
- `original.png` - Gambar asli
- `noisy.png` - Gambar dengan noise
- `mean_filtered.png` - Hasil Mean Filter
- `median_filtered.png` - Hasil Median Filter
- `wiener_filtered.png` - Hasil Wiener Filter
- `comparison.png` - Grafik perbandingan semua hasil

## Penjelasan Filter

### Mean Filter
- Mengganti setiap pixel dengan rata-rata nilai pixel di sekitarnya
- Efektif untuk Gaussian noise
- Cenderung membuat gambar menjadi blur

### Median Filter
- Mengganti setiap pixel dengan nilai median dari pixel di sekitarnya
- **Paling efektif** untuk Salt & Pepper noise
- Mempertahankan tepi gambar lebih baik

### Wiener Filter
- Filter adaptif yang meminimalkan mean square error
- Baik untuk noise Gaussian dan blur
- Memerlukan estimasi noise power spectrum

## PSNR (Peak Signal-to-Noise Ratio)

PSNR digunakan untuk mengukur kualitas restorasi:
- Nilai lebih tinggi = kualitas lebih baik
- Satuan: dB (decibel)
- Umumnya PSNR > 30 dB dianggap baik

## Contoh Penggunaan

```python
from image_restoration import ImageRestoration

# Inisialisasi
restoration = ImageRestoration()

# Proses gambar
results = restoration.process_image('path/to/image.jpg', noise_prob=0.02)

# Akses hasil
original = results['original']
noisy = results['noisy']
median_result = results['median']
```
