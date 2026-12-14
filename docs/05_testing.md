# Testing: StudyCLI

## Test Cases

| ID  | Req | Input                                                            | Expected Result                                                                                 | Actual Result                                     | Result |
| --- | --- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ------------------------------------------------- | ------ |
| T1  | R1  | `add task \| Kerjakan laporan \| KPPLB \| 2026-12-15`            | Item berhasil ditambahkan dan muncul pesan `Item 1 berhasil ditambahkan.`                       | `Item 1 berhasil ditambahkan.`                    | Pass   |
| T2  | R1  | `add` (atau argumen kurang dari 4 bagian)                        | Muncul pesan `Masukkan tenggat atau jadwal yang valid.` tanpa crash                             | `Masukkan tenggat atau jadwal yang valid.`        | Pass   |
| T3  | R1  | `add invalid \| Judul \| KPPLB \| 2026-12-15`                    | Jenis tidak valid ditolak dengan `Masukkan tenggat atau jadwal yang valid.`                     | `Masukkan tenggat atau jadwal yang valid.`        | Pass   |
| T4  | R1  | `add task \|  \| KPPLB \| 2026-12-15`                            | Judul kosong ditolak dengan `Judul dan nama mata kuliah tidak boleh kosong.`                    | `Judul dan nama mata kuliah tidak boleh kosong.`  | Pass   |
| T5  | R2  | `list` (saat data kosong)                                        | Menampilkan `Belum ada item belajar yang tersimpan.`                                            | `Belum ada item belajar yang tersimpan.`          | Pass   |
| T6  | R2  | `list` (saat ada item tersimpan)                                 | Menampilkan daftar item bernomor beserta jenis, judul, mata kuliah, jadwal, status, dan progres | Menampilkan daftar bernomor sesuai data tersimpan | Pass   |
| T7  | R3  | `done 1`                                                         | Item ke-1 ditandai selesai dan muncul `Item 1 ditandai selesai.`                                | `Item 1 ditandai selesai.`                        | Pass   |
| T8  | R3  | `done abc`                                                       | Muncul pesan `Masukkan nomor item berupa angka yang valid.` tanpa crash                         | `Masukkan nomor item berupa angka yang valid.`    | Pass   |
| T9  | R3  | `done 0` atau `done 99`                                          | Muncul pesan `Item tidak ditemukan.` tanpa crash                                                | `Item tidak ditemukan.`                           | Pass   |
| T10 | R4  | `progress 1 \| 50%`                                              | Progres item ke-1 diperbarui dan muncul `Progres item 1 berhasil diperbarui.`                   | `Progres item 1 berhasil diperbarui.`             | Pass   |
| T11 | R4  | `progress 1` (tanpa `\|` atau nilai progres kosong)              | Muncul pesan `Progres tidak boleh kosong.` tanpa crash                                          | `Progres tidak boleh kosong.`                     | Pass   |
| T12 | R5  | `delete 1`                                                       | Item ke-1 dihapus dan muncul `Item 1 berhasil dihapus.`                                         | `Item 1 berhasil dihapus.`                        | Pass   |
| T13 | R5  | `delete 0` atau `delete abc`                                     | Muncul pesan validasi yang sesuai tanpa crash                                                   | Muncul pesan validasi tanpa crash                 | Pass   |
| T14 | R6  | Menambah/mengubah item lalu `exit`, lalu jalankan ulang aplikasi | Data tersimpan di `study_items.json` dan termuat kembali saat aplikasi dibuka lagi              | Data tetap ada saat aplikasi dijalankan ulang     | Pass   |

## Summary

14 test case yang mencakup persyaratan R1–R6, termasuk masukan yang tidak valid dan kasus batas. Ke-14 test case tersebut berhasil dilalui tanpa terjadi kegagalan sistem yang tidak teratasi.
