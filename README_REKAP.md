# 📊 Panduan Rekapitulasi Commit Git ke CSV

Dokumentasi ini menjelaskan cara menggunakan skrip `gather_commits.py` untuk mengumpulkan data commit dari seluruh repositori lokal Anda secara otomatis.

---

## 📋 Persyaratan (Requirements)

Sebelum menjalankan skrip, pastikan komputer Anda sudah memiliki:

1.  **Python 3.x**: Digunakan untuk menjalankan skrip. 
    *   Cek dengan perintah: `python --version`
2.  **Git Terinstal**: Skrip memanggil perintah `git log` secara internal.
    *   Cek dengan perintah: `git --version`
3.  **Akses Terminal**: Bisa menggunakan Terminal VS Code, Command Prompt, atau PowerShell.

---

## ⚙️ Konfigurasi (Opsional)

Buka file `gather_commits.py` menggunakan text editor (seperti VS Code) untuk menyesuaikan bagian berikut jika diperlukan:

```python
# Tentukan folder induk tempat Anda menyimpan repositori
SEARCH_ROOTS = [
    r"C:\Data utama\Aplikasi\Office"
]

# Sesuaikan rentang waktu rekap
START_DATE = "2026-03-01"
END_DATE = "2026-03-31"

# Sesuaikan nama user git Anda
AUTHOR = "irfanarfianto"
```

---

## 🚀 Cara Menjalankan

Ikuti langkah-langkah berikut:

1.  **Buka Terminal** di VS Code.
2.  **Jalankan perintah** berikut:
    ```bash
    python gather_commits.py
    ```
3.  **Input Data Secara Interaktif**: Skrip akan menanyakan beberapa hal (Tekan **Enter** jika ingin menggunakan nilai default):
    - **Path Folder Induk**: Di mana folder induk repositori Anda berada.
    - **Tanggal Mulai**: Format `YYYY-MM-DD`.
    - **Tanggal Selesai**: Format `YYYY-MM-DD`.
    - **Author**: Nama pengguna git yang dicari.

---

## 📂 Hasil Output

Setelah skrip selesai, file baru dengan nama dinamis akan muncul:
**`commits_YYYY-MM-DD_to_YYYY-MM-DD.csv`**

File ini berisi kolom:
- **Date**: Tanggal commit dilakukan.
- **Repository**: Nama folder proyek/repo.
- **Hash**: ID unik commit (7 karakter pertama).
- **Subject**: Judul atau pesan commit Anda.

> [!TIP]
> **Membuka Hasil**: Anda bisa membuka file CSV ini menggunakan **Microsoft Excel**, **Google Sheets**, atau klik kanan di VS Code lalu pilih **Open Preview**.

---

## 💡 Tips & Trik

*   **Menambah Folder**: Jika Anda punya repositori di drive lain (misal drive `D:`), cukup tambahkan path-nya di dalam list `SEARCH_ROOTS`.
*   **Mengambil Semua Branch**: Jika ingin mengambil commit dari seluruh branch (bukan hanya branch aktif), tambahkan flag `"--all"` di dalam variabel `cmd` pada fungsi `get_commits`.
*   **Update Berkala**: Anda bisa menjalankan skrip ini kapan pun untuk mendapatkan rekapitulasi terbaru.
