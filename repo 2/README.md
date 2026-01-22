.

📊 Customer Segmentation using K-Means Clustering
📌 Deskripsi Proyek

Proyek ini bertujuan untuk melakukan segmentasi pelanggan berdasarkan Annual Income dan Spending Score menggunakan algoritma K-Means Clustering.
Hasil clustering membantu memahami pola perilaku pelanggan sehingga dapat digunakan untuk strategi pemasaran yang lebih tepat.

🎯 Tujuan

Mengelompokkan pelanggan ke dalam beberapa cluster

Menganalisis perilaku pelanggan berdasarkan pendapatan dan skor belanja

Menampilkan hasil clustering dalam bentuk visual

🧰 Teknologi yang Digunakan

Python 3

Pandas – pengolahan data

Scikit-Learn – algoritma K-Means & scaling

Matplotlib – visualisasi data

📂 Struktur Program
📁 customer-segmentation
│── clustering.py
│── README.md

📈 Dataset

Dataset berupa data contoh (dummy) dengan dua fitur utama:

Annual Income	Spending Score
15	39
16	81
17	6
18	77
19	40
55	76
57	94
58	50
60	60
65	70
⚙️ Langkah Proses

Membuat dataset menggunakan Pandas

Melakukan feature scaling dengan StandardScaler

Menerapkan K-Means Clustering dengan 3 cluster

Menyimpan hasil cluster ke dalam DataFrame

Menampilkan visualisasi hasil clustering beserta centroid

▶️ Cara Menjalankan Program
1. Install library yang dibutuhkan
pip install pandas scikit-learn matplotlib

2. Jalankan program
python clustering.py

📊 Hasil Output

Tabel data pelanggan beserta label cluster

Grafik scatter plot:

Sumbu X: Annual Income

Sumbu Y: Spending Score

Warna menunjukkan cluster

Tanda X merah menunjukkan centroid

🖼️ Contoh Visualisasi

Hasil visualisasi menunjukkan pembagian pelanggan ke dalam 3 kelompok berbeda berdasarkan karakteristik pendapatan dan pola belanja.

🧠 Kesimpulan

Algoritma K-Means Clustering mampu mengelompokkan pelanggan secara efektif berdasarkan kemiripan karakteristik.
Hasil ini dapat digunakan sebagai dasar pengambilan keputusan dalam strategi bisnis dan pemasaran.

✍️ Author

Akbar Dwi Saputro
NIM: A11_2023_15371

Kalau mau versi:

📄 lebih singkat

🧪 lebih teknis (pakai rumus & konsep ML)

🏫 disesuaikan dengan format laporan kampus

bilang aja, nanti aku rapihin lagi 😄