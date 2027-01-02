# AI VID Studio • RAISCOVERY Shorts Production V2

## Impor

Ekstrak ZIP dan salin folder ai-vid-studio ke ~/.agents/skills/ untuk Codex dan Gemini CLI. Pastikan SKILL.md tepat satu tingkat di bawah ai-vid-studio. Arsipkan versi lama sebelum mengganti. Mulai sesi baru dan panggil skill dengan nama ai-vid-studio. Untuk Gemini web atau Mac, unggah SKILL.md lewat menu Skills jika tersedia. File tunggal membawa instruksi, sedangkan skrip, akses terminal dan konektor lokal memerlukan paket lengkap di Mac.

## Mac yang sudah dikonfigurasi

Dari folder skill, jalankan `bash scripts/check.sh`. Pemeriksaan ini mengecek berkas dan perintah inti. Jika sudah tersedia, gunakan instalasi tersebut. Ganti akun di Mac yang sama biasanya cukup dengan membuka sesi baru. Jalankan `python3 scripts/connectors.py codex` atau `python3 scripts/connectors.py gemini` untuk menampilkan konfigurasi MCP. Gabungkan hanya entri yang belum ada dengan ~/.codex/config.toml atau bagian mcpServers di ~/.gemini/settings.json. Pertahankan pengaturan lain. NodeTool dibatasi ke alat aset dan inspeksi. Gunakan file lokal saja. Server opsional yang hilang dilaporkan di stderr. Cek daftar konektor dari klien sesudah memulai sesi baru.

## Mac Apple Silicon baru

Pasang Git, Python 3.13, Node.js 24 dengan npm, FFmpeg dan ffprobe. Dengan Homebrew di /opt/homebrew, gunakan `brew install git python@3.13 node@24 ffmpeg` dan tambahkan /opt/homebrew/opt/node@24/bin ke PATH bila perlu. Instal Blender desktop untuk interaksi visual. Untuk produksi melalui skrip tersedia bpy. Sesuaikan lokasi node di assets/servers.json bila memakai Node dari instalasi lain.

Tinjau scripts/restore.sh. Jalankan `bash scripts/restore.sh --install` untuk mengunduh komponen inti dan model dari repositori publik. Siapkan internet dan sekitar 15 GB ruang kosong untuk instalasi, cache dan unduhan sementara. Skrip memasang dependensi dalam environment terpisah di ~/.local/share/ai-vid dan ~/.codex/3dv-env. Instalasi awal memerlukan jaringan. Inferensi memakai model lokal. Versi sumber dikunci untuk kit, ComfyUI dan OpenMontage. Ketersediaan dependensi di masa depan dapat berubah. Jika ada checkout berbeda, periksa perbedaan sebelum melanjutkan. Aplikasi dan bridge opsional Blender MCP, Grease Pencil MCP, Krita, OpenToonz dan Cubism perlu tersedia terpisah agar konektornya terdeteksi. Konfigurasi portabel ada di assets/servers.json. Jangan menyalin token atau pengaturan akun lama.

## Uji cepat

Jalankan dari folder proyek kosong dengan nama keluaran baru.

```bash
studio="$HOME/.local/share/ai-vid/studio"
"$studio" speak "Mesin ini menggerakkan roda." id.wav --lang id
"$studio" transcribe id.wav id.json --lang id
"$studio" speak "This engine drives the wheels." en.wav --lang en
"$studio" transcribe en.wav en.json --lang en
"$studio" image "Orange workshop robot, soft lighting" concept.png
```

Untuk subtitle kit, jalankan dari direktori bahasa setelah align berhasil. Gunakan `python3 "$SKILL_DIR/scripts/subtitles.py" --offset 0.30` jika awal narasi digeser 0,30 detik. Periksa OFFSET aktual di job.env. Jalankan setiap tahap bergantian. Uji ekspor MP4 dan cek sinkronisasi setiap edisi sebelum publikasi.
