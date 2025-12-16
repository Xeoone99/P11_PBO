# P11: REFACTORING SOLID - Order Manager

## Tugas Praktikum Pemrograman Berorientasi Objek (PBO)

### 👤 Data Diri Mahasiswa

| Kategori | Detail |
| :--- | :--- |
| **Nama** | Muhammad Iqbal Nur Salim |
| **NIM** | 2411102441302 |
| **File Kode** | `refactor_solid.py` |

---

### 🎯 Tujuan Praktikum

1.  Menganalisis dan mengidentifikasi pelanggaran prinsip **SRP, OCP, dan DIP** pada *God Class*.
2.  Melakukan *refactoring* dengan mengimplementasikan **Dependency Inversion Principle (DIP)** dan **Dependency Injection (DI)**.
3.  Membuktikan terpenuhinya **Open-Closed Principle (OCP)** dengan penambahan fungsionalitas baru tanpa memodifikasi kode inti.

---

### 🔎 Analisis Pelanggaran (Kode Bermasalah - `OrderManager_BAD`)

| Prinsip | Pelanggaran | Penjelasan |
| :--- | :--- | :--- |
| **SRP** (Single Responsibility) | **Melanggar** | Kelas bertanggung jawab atas tiga hal (koordinasi *checkout*, pemrosesan pembayaran, dan pengiriman notifikasi) sekaligus. |
| **OCP** (Open-Closed) | **Melanggar** | Penggunaan logika `if/elif` hardcoded untuk pembayaran. Untuk menambah fungsionalitas baru, kode harus **dimodifikasi**. |
| **DIP** (Dependency Inversion) | **Melanggar** | Modul tingkat tinggi (`OrderManager_BAD`) bergantung pada detail implementasi tingkat rendah (logika `if/else` hardcoded). |

### ✅ Implementasi SOLID (Kode Setelah Refactoring)

| Prinsip | Implementasi | Manfaat Utama |
| :--- | :--- | :--- |
| **SRP** | Tanggung jawab dibagi ke tiga kelas: `CheckoutService_SOLID` (koordinasi), `IPaymentProcessor` (pembayaran), dan `INotificationService` (notifikasi). | Kode menjadi modular dan setiap unit dapat diuji secara terpisah. |
| **OCP & DIP** | `CheckoutService_SOLID` bergantung pada **abstraksi** (`IPaymentProcessor`) yang disuntikkan (*injected*) melalui *constructor*. | Dibuktikan di Skenario 3: Penambahan `QrisProcessor` berhasil **tanpa mengubah** kode `CheckoutService_SOLID`, menjaga OCP. |

### 💡 Refleksi Singkat (DI vs. If/Else)

Pendekatan **Dependency Injection (DI)** lebih efektif daripada penggunaan `if/else` untuk mencegah *Code Smell* karena:

* **Enforcement of OCP:** DI memaksa kode inti (**`CheckoutService_SOLID`**) untuk bersifat **tertutup untuk modifikasi**. Perilaku baru ditambahkan melalui kelas *plugin* baru yang mengimplementasikan *interface* (*polimorfisme*), bukan dengan mengubah blok kode `if/elif` yang rentan *bug*.
* **Pencegahan Switch/Case Smell:** DI menghilangkan *code smell* seperti **Switch/Case Smell** dengan mengganti logika kondisional yang panjang dengan objek yang dapat dipertukarkan (plug-and-play).

### 🛠️ Cara Menjalankan Aplikasi

1.  Simpan kode **`refactor_solid.py`** di folder proyek Anda.
2.  Buka Terminal/CMD dan arahkan ke folder tersebut.
3.  Jalankan perintah berikut:
    ```bash
    python refactor_solid.py
    ```
