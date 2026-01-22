# 📊 Apriori Market Basket Analysis

Project ini merupakan implementasi **Market Basket Analysis** menggunakan **Algoritma Apriori** dengan bahasa pemrograman **Python**. Program bertujuan untuk menemukan **frequent itemsets** dan **association rules** dari data transaksi pembelian.

Project ini cocok digunakan untuk:

* Tugas **Data Mining**
* Praktikum **Algoritma Apriori**
* Studi kasus **Analisis Pola Pembelian Konsumen**

---

## 🧠 Konsep Singkat

**Market Basket Analysis** adalah teknik analisis data untuk menemukan hubungan antar item yang sering dibeli bersamaan.

Algoritma **Apriori** bekerja dengan:

1. Mencari *frequent itemsets* berdasarkan nilai **support**
2. Membentuk **association rules** berdasarkan **confidence** dan **lift**

---

## 🛠️ Teknologi yang Digunakan

* Python 3.x
* Pandas
* Mlxtend
* Visual Studio Code (opsional)

---

## 📂 Struktur Folder

```
project3_apriori-market-basket/
│
├── main.py          # Program utama Apriori
├── README.md        # Dokumentasi project
└── requirements.txt # (Opsional) daftar dependency
```

---

## 📦 Instalasi Dependency

Pastikan Python sudah terinstall.

Install library yang dibutuhkan:

```bash
pip install pandas mlxtend
```

Jika menggunakan virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
pip install pandas mlxtend
```

---

## ▶️ Cara Menjalankan Program

Masuk ke direktori project:

```bash
cd project3_apriori-market-basket
```

Jalankan program:

```bash
python main.py
```

---

## 📈 Contoh Dataset

Dataset berupa daftar transaksi:

```python
transactions = [
    ['Rice', 'Sugar', 'Oil'],
    ['Rice', 'Oil'],
    ['Sugar', 'Milk'],
    ['Rice', 'Sugar', 'Milk', 'Oil'],
    ['Rice', 'Milk']
]
```

---

## 📊 Output Program

Program akan menampilkan:

1. **Frequent Itemsets**

   * Item atau kombinasi item yang sering muncul
   * Berdasarkan nilai *support*

2. **Association Rules**

   * Antecedent → Consequent
   * Nilai support, confidence, dan lift

Contoh output:

```
Frequent Itemsets:
{Rice, Oil} - support: 0.6

Association Rules:
{Rice} -> {Oil} | confidence: 0.75 | lift: 1.2
```

---

## ⚙️ Parameter yang Digunakan

* **Minimum Support** : 0.4
* **Minimum Confidence** : 0.7
* **Lift > 1** (aturan kuat)

Parameter dapat diubah sesuai kebutuhan analisis.

---

## 📌 Catatan Penting

* Pastikan interpreter Python di VS Code sesuai dengan environment tempat `mlxtend` diinstall
* Jika muncul error `Import could not be resolved`, periksa kembali dependency

---

## 👤 Author

**Akbar Dwi Saputro**
NIM: A11_2023_15371

---

## 📜 Lisensi

Project ini dibuat untuk keperluan **akademik dan pembelajaran**.

Silakan dikembangkan sesuai kebutuhan.

---

✨ *Hap
