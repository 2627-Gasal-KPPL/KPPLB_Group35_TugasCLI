# Use Cases: StudyCLI

## UC1: Tambah Item Belajar
**Actor:** User

**Requirement:** R1, R6

**Main steps:**
1. Pengguna memasukkan perintah untuk menambah item belajar dengan jenis/judul, nama mata kuliah, dan tenggat atau jadwal.
2. Aplikasi memvalidasi input dan membuat item belajar baru.
3. Aplikasi menyimpan perubahan data ke file dan menampilkan pesan konfirmasi beserta nomor item.
**Wrong input:**
- Judul atau nama mata kuliah kosong: aplikasi menampilkan `"Judul dan nama mata kuliah tidak boleh kosong."`
- Tenggat atau jadwal kosong atau formatnya tidak valid: aplikasi menampilkan `"Masukkan tenggat atau jadwal yang valid."`

## UC2: Lihat Daftar Item Belajar
**Actor:** User

**Requirement:** R2, R6

**Main steps:**
1. Pengguna memasukkan perintah untuk melihat seluruh item belajar.
2. Aplikasi memuat data yang tersimpan dan menampilkan daftar item lengkap dengan nomor, jenis, judul, nama mata kuliah, tenggat/jadwal, serta status atau progres.
**Wrong input:**
- Belum ada item yang tersimpan: aplikasi menampilkan `"Belum ada item belajar yang tersimpan."`

## UC3: Tandai Item Selesai
**Actor:** User

**Requirement:** R3, R6

**Main steps:**
1. Pengguna memasukkan perintah untuk menandai item sebagai selesai berdasarkan nomornya.
2. Aplikasi menemukan item tersebut dan mengubah statusnya menjadi selesai.
3. Aplikasi menyimpan perubahan data ke file dan menampilkan `"Item <n> ditandai selesai."`
**Wrong input:**
- Input bukan angka: aplikasi menampilkan `"Masukkan nomor item berupa angka yang valid."`
- Nomor tidak ditemukan atau di luar jangkauan daftar: aplikasi menampilkan `"Item tidak ditemukan."`

## UC4: Perbarui Progres Item Belajar
**Actor:** User

**Requirement:** R4, R6

**Main steps:**
1. Pengguna memasukkan perintah untuk memperbarui progres item berdasarkan nomornya.
2. Aplikasi menemukan item tersebut, memperbarui nilai atau catatan progresnya, dan menyimpan perubahan ke file.
3. Aplikasi menampilkan `"Progres item <n> berhasil diperbarui."`
**Wrong input:**
- Input bukan angka: aplikasi menampilkan `"Masukkan nomor item berupa angka yang valid."`
- Nomor tidak ditemukan atau di luar jangkauan daftar: aplikasi menampilkan `"Item tidak ditemukan."`
- Progres kosong atau tidak valid: aplikasi menampilkan `"Progres tidak boleh kosong."`

## UC5: Hapus Item Belajar
**Actor:** User

**Requirement:** R5, R6

**Main steps:**
1. Pengguna memasukkan perintah untuk menghapus item berdasarkan nomornya.
2. Aplikasi menghapus item dari daftar, menyimpan perubahan ke file, dan menampilkan `"Item <n> berhasil dihapus."`
**Wrong input:**
- Input bukan angka: aplikasi menampilkan `"Masukkan nomor item berupa angka yang valid."`
- Nomor tidak ditemukan atau di luar jangkauan daftar: aplikasi menampilkan `"Item tidak ditemukan."`