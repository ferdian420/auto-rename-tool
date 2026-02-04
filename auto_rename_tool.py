#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import shutil
from datetime import datetime
import sys

# =====================
# AUTO RENAME TOOL v1.0
# =====================
# Multi ekstensi, auto backup, subfolder, siap convert .exe/.app

def main():
    print("===== AUTO RENAME TOOL =====")
    print("Multi ekstensi, backup otomatis, subfolder, siap jual!\n")

    # === Input User ===
    folder_path = input("Masukkan path folder target: ").strip()
    if not os.path.exists(folder_path):
        print("Folder tidak ditemukan! Periksa path.")
        sys.exit()

    template = input("Masukkan template nama baru (contoh: file_): ").strip()
    ext_input = input("Masukkan ekstensi file yang mau di-rename (pisahkan koma, contoh: .jpg,.png,.pdf): ").strip()
    ext_list = [e.strip() for e in ext_input.split(",")]

    # === Buat folder backup otomatis ===
    backup_folder = os.path.join(folder_path, "backup_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
    os.makedirs(backup_folder)

    # === Fungsi scan folder + subfolder ===
    def scan_files(folder, ext_list):
        all_files = []
        for root, dirs, files in os.walk(folder):
            for f in files:
                if any(f.endswith(e) for e in ext_list):
                    all_files.append(os.path.join(root, f))
        return all_files

    files_to_rename = scan_files(folder_path, ext_list)

    if not files_to_rename:
        print("Tidak ada file dengan ekstensi yang dipilih di folder dan subfolder.")
        return

    # === Backup file dulu ===
    for file_path in files_to_rename:
        rel_path = os.path.relpath(file_path, folder_path)
        backup_path = os.path.join(backup_folder, rel_path)
        backup_dir = os.path.dirname(backup_path)
        os.makedirs(backup_dir, exist_ok=True)
        shutil.copy2(file_path, backup_path)
    print(f"Backup selesai! Semua file disimpan di folder: {backup_folder}\n")

    # === Rename file ===
    counter = 1
    for file_path in files_to_rename:
        folder_of_file = os.path.dirname(file_path)
        ext = os.path.splitext(file_path)[1]  # ambil ekstensi asli
        new_file_path = os.path.join(folder_of_file, f"{template}{counter}{ext}")
        os.rename(file_path, new_file_path)
        print(f"{os.path.basename(file_path)} -> {os.path.basename(new_file_path)}")
        counter += 1

    print("\n===== Rename selesai semua! =====")

if __name__ == "__main__":
    main()
