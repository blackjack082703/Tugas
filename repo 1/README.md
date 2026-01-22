# 🌸 Decision Tree Classification – Iris Dataset

Proyek ini merupakan contoh implementasi **Machine Learning** menggunakan algoritma **Decision Tree** untuk melakukan klasifikasi pada **dataset Iris** dari *scikit-learn*. Program ditulis menggunakan bahasa **Python** dan bertujuan untuk mempelajari proses dasar klasifikasi, evaluasi model, serta visualisasi pohon keputusan.

---

## 📌 Tujuan

Tujuan dari program ini adalah:

* Melakukan klasifikasi jenis bunga Iris berdasarkan fitur-fitur tertentu
* Melatih model **Decision Tree Classifier**
* Mengukur performa model menggunakan **accuracy** dan **confusion matrix**
* Menampilkan visualisasi struktur pohon keputusan

---

## 📂 Dataset

Dataset yang digunakan adalah **Iris Dataset** yang berisi:

* **150 data bunga Iris**
* **4 fitur numerik**:

  * Sepal length
  * Sepal width
  * Petal length
  * Petal width
* **3 kelas target**:

  * Iris-setosa
  * Iris-versicolor
  * Iris-virginica

Dataset ini diambil langsung dari library `sklearn.datasets`.

---

## 🛠️ Tools & Library

Program ini menggunakan beberapa library Python berikut:

* `scikit-learn` → pemodelan machine learning
* `matplotlib` → visualisasi decision tree

Pastikan library sudah terinstal dengan perintah:

```bash
pip install scikit-learn matplotlib
```

---

## ⚙️ Alur Program

1. Memuat dataset Iris
2. Memisahkan data menjadi **data latih (80%)** dan **data uji (20%)**
3. Membuat dan melatih model Decision Tree
4. Melakukan prediksi pada data uji
5. Menghitung akurasi dan confusion matrix
6. Menampilkan visualisasi pohon keputusan

---

## ▶️ Cara Menjalankan Program

1. Pastikan Python sudah terinstal
2. Simpan kode program ke dalam file, misalnya:

   ```bash
   decision_tree_iris.py
   ```
3. Jalankan program dengan perintah:

   ```bash
   python decision_tree_iris.py
   ```

---

## 📊 Output Program

Program akan menghasilkan:

* Nilai **akurasi model**
* **Confusion Matrix** untuk evaluasi klasifikasi
* Visualisasi **Decision Tree** dalam bentuk grafik

Contoh output terminal:

```
=== Hasil Klasifikasi Iris (Decision Tree) ===
Akurasi Model : 1.00
Confusion Matrix:
[[10  0  0]
 [ 0  9  0]
 [ 0  0 11]]
```

---

## 📈 Visualisasi

Visualisasi Decision Tree menunjukkan:

* Fitur yang digunakan dalam setiap node
* Nilai *Gini Impurity*
* Jumlah sampel
* Kelas dominan pada setiap node

Visualisasi ini membantu memahami bagaimana model mengambil keputusan.

---

## 🧠 Kesimpulan

Berdasarkan hasil pengujian:

* Model **Decision Tree** mampu mengklasifikasikan dataset Iris dengan akurasi yang tinggi
* Dataset Iris sangat cocok untuk pembelajaran awal Machine Learning
* Visualisasi pohon keputusan memudahkan interpretasi model

---

## 👤 Author

**Akbar Dwi Saputro**
Mahasiswa Informatika

---

## 📄 Lisensi

Proyek ini dibuat untuk keperluan pembelajaran dan praktikum.
Bebas digunakan dan dimodifikasi untuk tujuan akademik.
