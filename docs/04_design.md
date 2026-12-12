# Design: StudyCLI

## Commands

| Perintah | Fungsi | Contoh |
| -------- | ------ | ------ |
| `add <jenis> \| <judul> \| <matkul> \| <jadwal>` | Menambahkan item belajar baru (`task`, `quiz`, atau `progress`) | `add task \| Kerjakan laporan \| PBO \| 2026-12-15` |
| `list` | Menampilkan seluruh item belajar yang tersimpan beserta nomor, jenis, judul, mata kuliah, jadwal, dan status atau progres | `list` |
| `done <nomor>` | Menandai item tugas atau kuis sebagai selesai berdasarkan nomor urutnya | `done 1` |
| `progress <nomor> \| <nilai>` | Memperbarui nilai atau catatan progres item belajar berdasarkan nomor urutnya | `progress 2 \| 50% (bab 1-3 selesai)` |
| `delete <nomor>` | Menghapus item belajar berdasarkan nomor urutnya | `delete 1` |
| `help` | Menampilkan daftar perintah yang tersedia beserta contoh penggunaannya | `help` |
| `exit` | Menyimpan perubahan dan keluar dari aplikasi CLI | `exit` |

## Data Storage

Data item belajar disimpan ke dalam file `study_items.json` (dibuat otomatis jika belum tersedia saat aplikasi pertama kali dijalankan atau saat menyimpan perubahan).

```json
[
  {
    "id": 1,
    "type": "task",
    "title": "Kerjakan laporan",
    "course": "PBO",
    "schedule": "2026-12-15",
    "done": false,
    "progress": "belum dimulai"
  },
  {
    "id": 2,
    "type": "progress",
    "title": "Latihan soal",
    "course": "KPPL",
    "schedule": "Minggu 14",
    "done": false,
    "progress": "50%"
  }
]