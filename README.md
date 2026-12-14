# StudyCLI

Aplikasi CLI untuk melacak tugas belajar, kuis, progres, dan tenggat waktu.

## Members

- Sayyidah Fatimah Azzahrah Rakhmatullah (NRP: 5025251223)
- Muhammad Aqilah Ariyanto (NRP: 5025251203)


## Features & Commands

- `add <jenis> | <judul> | <matkul> | <jadwal>` — Menambahkan item belajar baru (`task`, `quiz`, atau `progress`)
- `list` — Menampilkan seluruh item belajar yang tersimpan beserta status dan progresnya
- `done <nomor>` — Menandai item sebagai selesai berdasarkan nomor urut
- `progress <nomor> | <nilai>` — Memperbarui catatan atau nilai progres item
- `delete <nomor>` — Menghapus item berdasarkan nomor urut
- `help` — Menampilkan daftar perintah dan contohnya
- `exit` — Menyimpan perubahan dan keluar dari aplikasi

Data item belajar disimpan secara otomatis ke `study_items.json` saat aplikasi dijalankan dan diperbarui.

## How to Run

Pastikan Python 3.10+ sudah terpasang, lalu jalankan:
```
python src/studycli.py
```
## Example

StudyCLI siap digunakan. Ketik 'help' untuk melihat daftar perintah.<br>studycli> add task | Kerjakan laporan | KPPLB | 2026-12-15<br>Item 1 berhasil ditambahkan.<br>studycli> list

1. [task] Kerjakan laporan | KPPLB | 2026-12-15 | Belum selesai<br>studycli> exit<br>Perubahan disimpan. Sampai jumpa!
