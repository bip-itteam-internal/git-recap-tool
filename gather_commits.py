import os
import subprocess
import csv
from datetime import datetime

def get_commits(repo_path, author, start_date, end_date):
    """
    Fungsi untuk mengambil daftar commit dari sebuah folder repositori git.
    """
    repo_name = os.path.basename(repo_path)
    try:
        # Menyusun perintah git log dengan filter author dan tanggal
        cmd = [
            "git", "-C", repo_path, "log",
            f"--author={author}",
            f"--since={start_date}",
            f"--until={end_date}",
            "--pretty=format:%ad|%h|%s",
            "--date=short"
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        lines = result.stdout.strip().split('\n')
        
        commits = []
        for line in lines:
            if not line:
                continue
            parts = line.split('|')
            if len(parts) >= 3:
                date, hash_val, subject = parts[0], parts[1], "|".join(parts[2:])
                commits.append({
                    "Date": date,
                    "Repository": repo_name,
                    "Hash": hash_val,
                    "Subject": subject
                })
        return commits
    except subprocess.CalledProcessError:
        return []

def main():
    print("=== Rekapitulasi Commit Git Interactive ===\n")
    
    # --- INPUT USER ---
    # Input Folder Induk (Pisahkan dengan koma jika lebih dari satu)
    default_root = r"C:\Data utama\Aplikasi\Office"
    roots_input = input(f"Masukkan path folder induk (Default: {default_root}): ").strip()
    search_roots = [r.strip() for r in roots_input.split(',')] if roots_input else [default_root]

    # Input Rentang Tanggal
    default_start = "2026-03-01"
    start_date = input(f"Masukkan Tanggal Mulai (YYYY-MM-DD) (Default: {default_start}): ").strip() or default_start
    
    default_end = "2026-03-31"
    end_date = input(f"Masukkan Tanggal Selesai (YYYY-MM-DD) (Default: {default_end}): ").strip() or default_end

    # Input Nama Author
    default_author = "irfanarfianto"
    author = input(f"Masukkan Nama Author (Default: {default_author}): ").strip() or default_author

    # Input Nama File Output
    output_file = f"commits_{start_date}_to_{end_date}.csv"

    # --- PROSES SCANNING ---
    all_commits = []
    print(f"\n🔄 Memulai scanning untuk {author} dari {start_date} hingga {end_date}...")
    
    for root_dir in search_roots:
        if not os.path.exists(root_dir):
            print(f"❌ Folder tidak ditemukan: {root_dir}")
            continue
            
        print(f"📁 Memeriksa root: {root_dir}")
        for item in os.listdir(root_dir):
            full_path = os.path.join(root_dir, item)
            if os.path.isdir(full_path):
                # Deteksi Folder Git
                if os.path.exists(os.path.join(full_path, ".git")):
                    commits = get_commits(full_path, author, start_date, end_date)
                    if commits:
                        print(f"  ✅ {item}: {len(commits)} commit")
                        all_commits.extend(commits)

    if not all_commits:
        print("\n📭 Tidak ada commit yang ditemukan pada periode tersebut.")
        return

    # Urutkan berdasarkan tanggal terbaru
    all_commits.sort(key=lambda x: x['Date'], reverse=True)

    # --- SIMPAN KE CSV ---
    keys = ["Date", "Repository", "Hash", "Subject"]
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(all_commits)

    print(f"\n✨ Selesai! Total {len(all_commits)} commit berhasil direkap.")
    print(f"💾 File tersimpan di: {os.path.abspath(output_file)}")

if __name__ == "__main__":
    main()
