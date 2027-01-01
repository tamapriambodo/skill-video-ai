---
name: ai-vid-studio
description: Produce original 2D and 3D YouTube animations in Indonesian and English for AI VID. Use for new-project, storyboards, engineering explainers, local Blender, ComfyUI, narration, captions, editing, or restoring the AI VID studio.
---

# AI VID Studio

Jawab dengan bahasa pengguna. Gunakan bahasa Indonesia santai untuk percakapan Indonesia. Ikuti permintaan spesifik pengguna untuk format, bahasa, gaya, dan durasi. Utamakan produksi lokal tanpa API berbayar, sewa GPU, Higgsfield atau unggahan eksternal. Pisahkan biaya akun asisten dari biaya produksi.

## Proyek dan hasil

- Saat pengguna memberi perintah `new-project`, buat satu direktori baru langsung di `~/Documents/AI VID` atau lokasi yang ditentukan. Jalankan `python3 scripts/project.py "Judul"` dari folder skill. Tanpa judul, hilangkan argumen. Jangan gabungkan proyek lama. Folder utama hanya untuk referensi bersama dan direktori proyek. Simpan aset, skrip, render dan hasil di proyek.
- Siapkan sumber visual bersama dalam assets/, blender/ atau 2d/. Buat edisi id/ dan en/ kecuali diminta satu bahasa. Gunakan script.txt, vo_raw.wav, vo_proc.wav, words.json, subtitle.srt, video_id.mp4 atau video_en.mp4 dan master bersih di folder bahasa masing-masing. Nama file kit boleh disesuaikan saat ekspor.
- Untuk permintaan pembuatan video, mulai dari hook, naskah, pemeriksaan fakta, storyboard, gerak kamera, dan rencana audio. Adaptasi kalimat, istilah, label, dan satuan secara alami. Gunakan referensi untuk ritme dan struktur. Buat aset asli atau gunakan materi yang disediakan dan diizinkan pengguna. Hindari menyalin footage atau audio referensi.
- Di Gemini web atau lingkungan tanpa akses file lokal, hasilkan naskah, daftar shot, prompt, instruksi dan perintah lokal yang dapat dipakai di Mac. Tandai pekerjaan yang belum dijalankan. Jangan mengaku sudah merender atau membuat folder tanpa verifikasi.

## Produksi lokal

Target awal MacBook Air M5, RAM terpadu 16 GB, GPU 8 inti. Jalankan model berat dan render secara bergantian. Dari folder skill lengkap, jalankan `bash scripts/check.sh` untuk inventaris. Baca RESTORE.md untuk pemulihan yang diminta. Gunakan kembali instalasi lokal. Konfigurasi hanya konektor yang relevan.

1. Gunakan `studio="$HOME/.local/share/ai-vid/studio"`. Dari proyek, jalankan `"$studio" image "English visual prompt" assets/concept.png --seed 456` untuk konsep SD 1.5, ComfyUI MPS, 512×512, batch 1, 20 langkah. Untuk antarmuka gunakan `"$studio" ui` di 127.0.0.1:8188 dalam mode offline.
2. Untuk video engineering, baca `~/.codex/3dv-repo/kit/GUIDE.md` bagian Blender, timing dan QA. Di tiap direktori bahasa, jalankan `source "$HOME/.codex/3dv-env/local.sh"` lalu `bash "$KIT/newjob.sh" .` sekali. Atur job.env dengan NAME unik, SCENE, LANG_CODE=id atau en, CAPTION_STYLE, FPS dan resolusi. Gunakan baris `S01|kalimat` dan tulis angka sebagai kata. Untuk 2D gunakan Blender Grease Pencil, Krita atau OpenToonz sesuai kebutuhan. Gunakan Cubism bila rig tersedia.
3. Gunakan rekaman pengguna atau Supertonic 3 M1 (F1–F5, M1–M5). Hapus penanda ID dan garis miring dari teks lisan. Jalankan `"$studio" speak "Narasi" vo_raw.wav --lang id --voice M1`. Ganti id dengan en untuk Inggris. Proses dengan `"$PY" vo_prep.py DETIK vo_raw.wav` memakai durasi sasaran dalam detik. Jalankan `"$studio" align id` atau `"$studio" align en` untuk Whisper Small INT8 lokal. Arsipkan hasil lama sebelum mengulang. Cek diff, kata interpolasi dan jeda. Untuk transkripsi bebas gunakan `"$studio" transcribe audio.wav transcript.json --lang id`. Buat SRT dari words.json dengan scripts/subtitles.py dan offset audio aktual.
4. Sesuaikan gerakan dengan audio masing-masing. Gunakan bpy atau Blender MCP untuk animasi, periksa kontinuitas mekanis, pencahayaan, anatomi dan framing. Tinjau frame kunci resolusi kecil. Shorts default 1080×1920, 30 fps. Untuk kit jalankan Bash dari folder bahasa dengan `export FR=frames QA=qa CAP_FONT="$KIT/Inter.ttf" PROCS=1 KIT_DEVICE=CPU`, kemudian `source ./job.sh`, `mkdir -p frames qa`, `"$PY" "$SCENE" anim "$RX" "$RY" "$SPP" "$FR" 1 "$FRAMES" 1`. Periksa urutan frame dan pulihkan frame yang hilang.
5. Jalankan `bash "$SKILL_DIR/scripts/vo_final.sh"` dengan SKILL_DIR menunjuk folder skill lengkap. Gunakan `"$PY" captions.py video frames vo_final.wav "$OUT"` dan `"$PY" captions.py clean frames "$CLEAN"` untuk format kit 1080×1920. Untuk ukuran lain gunakan FFmpeg. OpenMontage lokal menyambung klip lewat assemble_blender_clips dengan jalur absolut dan output baru. Untuk pustaka NodeTool lokal gunakan upload_asset, simpan asset_id lalu download_asset untuk hasil edit. Gunakan pertukaran file jika MCP tidak tersedia.
6. Verifikasi ffprobe, audio, durasi, keterbacaan subtitle, sinkronisasi, frame hitam dan master bersih sebelum melaporkan hasil. Tautkan file aktual dan sebutkan keterbatasan pengujian. Jangan publikasikan tanpa perintah eksplisit.
