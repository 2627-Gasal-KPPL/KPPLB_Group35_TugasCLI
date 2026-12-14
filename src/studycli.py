import json
from pathlib import Path

DATA_FILE = Path("study_items.json")
VALID_TYPES = {"task", "quiz", "progress"}


def load_items():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            print("Format file data tidak valid. Memulai dengan daftar kosong.")
            return []
        return data
    except (json.JSONDecodeError, OSError):
        print("File data rusak atau tidak dapat dibaca. Memulai dengan daftar kosong.")
        return []


def save_items(items):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as f:
            json.dump(items, f, indent=2, ensure_ascii=False)
    except OSError:
        print("Gagal menyimpan data ke file.")


def add_item(items, raw_args):
    parts = [p.strip() for p in raw_args.split("|")]
    if len(parts) != 4:
        print("Masukkan tenggat atau jadwal yang valid.")
        return

    item_type, title, course, schedule = parts[0].lower(), parts[1], parts[2], parts[3]

    if not title or not course:
        print("Judul dan nama mata kuliah tidak boleh kosong.")
        return

    if item_type not in VALID_TYPES or not schedule:
        print("Masukkan tenggat atau jadwal yang valid.")
        return

    next_id = max((item.get("id", 0) for item in items), default=0) + 1
    new_item = {
        "id": next_id,
        "type": item_type,
        "title": title,
        "course": course,
        "schedule": schedule,
        "done": False,
        "progress": "belum dimulai",
    }
    items.append(new_item)
    save_items(items)
    print(f"Item {next_id} berhasil ditambahkan.")


def list_items(items):
    if not items:
        print("Belum ada item belajar yang tersimpan.")
        return

    for idx, item in enumerate(items, start=1):
        status = "Selesai" if item.get("done") else "Belum selesai"
        print(
            f"{idx}. [{item['type']}] {item['title']} | {item['course']} | "
            f"{item['schedule']} | Status: {status} | Progres: {item['progress']}"
        )


def _parse_index(raw_num, total):
    try:
        idx = int(raw_num.strip())
    except (ValueError, AttributeError):
        print("Masukkan nomor item berupa angka yang valid.")
        return None

    if idx < 1 or idx > total:
        print("Item tidak ditemukan.")
        return None

    return idx - 1


def mark_done(items, raw_num):
    pos = _parse_index(raw_num, len(items))
    if pos is None:
        return

    items[pos]["done"] = True
    save_items(items)
    print(f"Item {pos + 1} ditandai selesai.")


def update_progress(items, raw_args):
    if "|" not in raw_args:
        print("Progres tidak boleh kosong.")
        return

    raw_num, raw_prog = raw_args.split("|", 1)
    prog_text = raw_prog.strip()

    pos = _parse_index(raw_num, len(items))
    if pos is None:
        return

    if not prog_text:
        print("Progres tidak boleh kosong.")
        return

    items[pos]["progress"] = prog_text
    save_items(items)
    print(f"Progres item {pos + 1} berhasil diperbarui.")


def delete_item(items, raw_num):
    pos = _parse_index(raw_num, len(items))
    if pos is None:
        return

    items.pop(pos)
    save_items(items)
    print(f"Item {pos + 1} berhasil dihapus.")


def show_help():
    print("Perintah yang tersedia:")
    print("  add <jenis> | <judul> | <matkul> | <jadwal>   Tambah item (task, quiz, progress)")
    print("  list                                            Tampilkan seluruh item belajar")
    print("  done <nomor>                                    Tandai item selesai")
    print("  progress <nomor> | <nilai>                      Perbarui progres item")
    print("  delete <nomor>                                  Hapus item berdasarkan nomor")
    print("  help                                            Tampilkan bantuan perintah")
    print("  exit                                            Simpan dan keluar dari aplikasi")


def main():
    items = load_items()
    print("StudyCLI siap digunakan. Ketik 'help' untuk melihat daftar perintah.")

    while True:
        try:
            raw_line = input("studycli> ").strip()
        except (EOFError, KeyboardInterrupt):
            save_items(items)
            print("\nKeluar dari StudyCLI.")
            break

        if not raw_line:
            continue

        parts = raw_line.split(maxsplit=1)
        cmd = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""

        if cmd == "add":
            add_item(items, args)
        elif cmd == "list":
            list_items(items)
        elif cmd == "done":
            mark_done(items, args)
        elif cmd == "progress":
            update_progress(items, args)
        elif cmd == "delete":
            delete_item(items, args)
        elif cmd == "help":
            show_help()
        elif cmd == "exit":
            save_items(items)
            print("Perubahan disimpan. Sampai jumpa!")
            break
        else:
            print("Perintah tidak dikenal. Ketik 'help' untuk melihat perintah yang tersedia.")


if __name__ == "__main__":
    main()