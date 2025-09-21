# 🌴 Bali Tourism AI Guide

Bali merupakan salah satu destinasi wisata paling populer di dunia dengan jutaan wisatawan yang berkunjung setiap tahunnya. Keanekaragaman tempat wisata, mulai dari pura bersejarah, pantai yang memukau, pegunungan yang menantang, hingga event budaya yang kaya akan tradisi, menjadikan Bali memiliki daya tarik yang sangat besar. Namun, banyak wisatawan seringkali mengalami kesulitan dalam menemukan informasi yang lengkap, akurat, dan terkini mengenai destinasi yang ingin mereka kunjungi. Oleh karena itu, Bali Tourism AI Guide hadir sebagai solusi inovatif berupa chatbot berbasis kecerdasan buatan (AI) yang dirancang untuk membantu wisatawan dalam merencanakan perjalanan dengan lebih mudah dan efisien. Aplikasi ini mengintegrasikan data seputar tempat wisata, hotel, restoran, event budaya, dan ulasan pengunjung, serta memanfaatkan teknologi Google Gemini dan LangChain untuk memberikan rekomendasi yang cepat, relevan, dan personal. Dengan adanya fitur unggah data melalui CSV, chatbot ini juga dapat terus diperbarui dan disesuaikan dengan perkembangan terbaru di dunia pariwisata Bali, sehingga menjadi asisten digital yang dapat diandalkan bagi wisatawan maupun pelaku industri pariwisata.

Dibangun menggunakan:

- [Streamlit](https://streamlit.io/) untuk antarmuka interaktif
- [LangChain](https://www.langchain.com/) untuk pengelolaan alur percakapan
- Model AI [Google Gemini](https://deepmind.google/) untuk Natural Language Processing (NLP)
- Database **SQLite** untuk penyimpanan data pariwisata

---

## 🚀 Fitur Utama

- **Rekomendasi Tempat Wisata:** Cari destinasi terbaik berdasarkan lokasi, kategori, dan harga tiket.
- **Informasi Hotel:** Temukan hotel sesuai budget dan rating bintang.
- **Event Budaya:** Lihat daftar event budaya dan festival di Bali.
- **Ulasan Pengunjung:** Baca ulasan untuk hotel, restoran, dan tempat wisata.
- **Upload CSV Data Baru:** Memungkinkan pengguna menambahkan data tambahan ke database.

---

## 💾 Menambahkan Data Baru via CSV

Aplikasi ini memungkinkan penambahan data baru melalui **file CSV**.  
Namun, **penting** untuk memilih **tabel tujuan yang sesuai** sebelum mengunggah file agar data masuk ke tempat yang benar.

| **Nama File CSV**     | **Tabel Tujuan di Aplikasi** | **Deskripsi Data**                                |
| --------------------- | ---------------------------- | ------------------------------------------------- |
| `attractions.csv`     | Tempat Wisata                | Data destinasi wisata (pura, pantai, museum, dll) |
| `hotels.csv`          | Hotel                        | Data hotel dan penginapan                         |
| `restaurants.csv`     | Restoran                     | Data restoran dan kuliner                         |
| `cultural_events.csv` | Event Budaya                 | Data festival dan acara budaya                    |
| `reviews.csv`         | Ulasan                       | Data ulasan pengunjung                            |

### **Contoh:**

Jika Anda ingin mengunggah file **hotel.csv**, maka Anda **wajib memilih tabel tujuan "Hotel"** di menu pilihan sebelum klik tombol **Import CSV ke Database**.

Jika tidak, data **tidak akan tersimpan** atau dapat masuk ke tabel yang salah.

---

## 🔧 Instalasi

1. **Clone repository ini:**

   ```bash
   git clone https://github.com/username/bali-tourism-ai-guide.git
   cd bali-tourism-ai-guide
   ```

2. **Buat virtual environment (opsional tapi direkomendasikan):**

   ```bash
   python -m venv venv
   source venv/bin/activate  # Mac/Linux
   venv\Scripts\activate   # Windows
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi:**
   ```bash
   streamlit run chatbot_ananta.py
   ```

---

## 📊 Contoh promt Chatbot

- "Rekomendasikan 5 tempat wisata gratis di Bali."
- "Cari hotel di Ubud dengan harga di bawah Rp3.000.000 dan rating minimal 4."
- "Event budaya apa yang akan berlangsung bulan Oktober?"
- "Restoran seafood terbaik di Jimbaran."

---

## 🛣 Roadmap Pengembangan

- [x] Integrasi LangChain dan Gemini
- [x] Fitur upload CSV
- [x] Rekomendasi wisata dan hotel
- [ ] Integrasi API eksternal untuk update event real-time
- [ ] Optimasi performa untuk dataset besar

---

## 📌 Catatan Penting

- Selalu pastikan file CSV Anda memiliki **header yang benar** sesuai dengan struktur tabel database.
- Cek preview CSV di aplikasi sebelum klik tombol **Import**.

---
