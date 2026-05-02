# Mini Project 1 - Image Restoration (Lena Noisy)

## Identitas
*   **Nama:** Hasna Widyaningrum
*   **NRP:** 5024241004
*   **Mata Kuliah:** Pengolahan Citra dan Video



## Deskripsi Proyek
Proyek ini bertujuan untuk merestorasi citra "Lena" yang mengalami kerusakan parah berupa *Salt-and-Pepper noise* serta kontras yang sangat rendah (buram). Restorasi dilakukan menggunakan teknik pemrosesan citra manual tanpa fungsi filter instan dari pustaka pihak ketiga.



## Pipeline Restorasi
Berdasarkan beberapa percobaan, urutan teknik (pipeline) yang digunakan adalah sebagai berikut:

1.  **Multi-stage Median Filtering (7x7 & 5x5):** 
    *   Digunakan sebagai langkah awal untuk mereduksi *salt-and-pepper noise* yang sangat padat. 
    *   Penggunaan dua tahap dengan ukuran kernel menurun bertujuan untuk menghilangkan noise besar terlebih dahulu, lalu menghaluskan area yang lebih kecil tanpa terlalu memburamkan objek utama.
2.  **Gaussian Filtering (5x5):** 
    *   Membantu menghaluskan sisa-sisa artefak dari filter median agar transisi warna terlihat lebih natural.
3.  **Linear Contrast Stretching:**
    *   **Alasan Pemilihan:** Sebelumnya dilakukan uji coba menggunakan *Histogram Equalization* (HE), namun HE menyebabkan pergeseran warna (*color shifting*) yang ekstrem pada rambut Lena (berubah menjadi biru). 
    *   *Contrast Stretching* dipilih karena mampu meningkatkan kontras secara linear sehingga tetap menjaga integritas rasio warna BGR (rambut tetap ungu tua/gelap yang natural).
4.  **Final Median Smoothing (3x3):** 
    *   Pembersihan akhir untuk memastikan tidak ada bercak warna yang tertinggal setelah proses peningkatan kontras.
5.  **Manual Sharpening (Laplacian):** 
    *   Mengembalikan detail tepi yang hilang akibat proses *denoising* berulang, sehingga hasil akhir terlihat lebih tegas.



## Perbandingan Visual

| Citra Rusak (Original Noisy) | Citra Hasil Restorasi |
| :---: | :---: |
| ![Original](input/lena_noisy.png) | ![Restored](output/lena_restored.png) |

### Analisis Histogram
![Histogram Comparison](output/perbandingan_histogram.jpeg)
*Histogram menunjukkan distribusi intensitas yang awalnya sangat sempit (low contrast) berhasil diregangkan (stretched) ke seluruh rentang 0-255.*



## Analisis & Kesimpulan
*   **Apa yang Berhasil:** Filter median multistage sangat efektif menghilangkan noise tanpa meninggalkan banyak "lubang" warna. Penggunaan *Contrast Stretching* berhasil memperbaiki kontras citra tanpa merusak warna ungu pada rambut Lena, memberikan hasil yang lebih nyaman dipandang dibandingkan HE.
*   **Kekurangan:** Akibat penggunaan filter median berkali-kali, beberapa detail tekstur halus (seperti serat topi) mengalami sedikit pengaburan (*blurring*).
*   **Potensi Peningkatan:** Penggunaan *Adaptive Median Filter* mungkin bisa mempertahankan detail tepi dengan lebih baik dibandingkan median filter standar.



## Cara Menjalankan Program
1.  Pastikan folder memiliki struktur sebagai berikut:
    ```
    .
    ├── input/          # Berisi lena_noisy.png
    ├── output/         # Folder untuk menyimpan hasil
    ├── restoration.py
    └── README.md
    ```
2.  Buka terminal di dalam direktori proyek.
3.  Jalankan perintah:
    ```bash
    python restoration.py
    ```
4.  Tutup jendela grafik histogram untuk memunculkan jendela hasil citra. Tekan tombol apa saja pada keyboard untuk mengakhiri program dan menyimpan file.