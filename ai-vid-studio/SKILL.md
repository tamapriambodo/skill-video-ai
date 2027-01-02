---
name: ai-vid-studio
description: Produce original 2D and 3D YouTube animations in Indonesian and English for AI VID. Apply RAISCOVERY Shorts Production V2 by default for new-project. Use for storyboards, engineering explainers, local Blender, ComfyUI, narration, captions, editing, or restoring the AI VID studio.
---

# AI VID Studio

Jawab dengan bahasa pengguna. Gunakan bahasa Indonesia santai untuk percakapan Indonesia. Ikuti permintaan spesifik pengguna untuk format, bahasa, gaya, dan durasi. Utamakan produksi lokal tanpa API berbayar, sewa GPU, Higgsfield atau unggahan eksternal. Pisahkan biaya akun asisten dari biaya produksi.

## Proyek dan hasil

- Saat pengguna memberi perintah `new-project`, buat satu direktori baru langsung di `~/Documents/AI VID` atau lokasi yang ditentukan. Jalankan `python3 scripts/project.py "Judul"` dari folder skill. Tanpa judul, hilangkan argumen. Jangan gabungkan proyek lama. Folder utama hanya untuk referensi bersama dan direktori proyek. Simpan aset, skrip, render dan hasil di proyek.
- Siapkan sumber visual bersama dalam assets/, blender/ atau 2d/. Secara default buat edisi en/ saja. Untuk versi Indonesia yang diminta gunakan --lang id, atau --lang both untuk dua edisi. Gunakan script.txt, vo_raw.wav, vo_proc.wav, words.json, subtitle.srt, video_id.mp4 atau video_en.mp4 dan master bersih di folder bahasa masing-masing. Nama file kit boleh disesuaikan saat ekspor.
- Untuk permintaan pembuatan video, mulai dari hook, naskah, pemeriksaan fakta, storyboard, gerak kamera, dan rencana audio. Adaptasi kalimat, istilah, label, dan satuan secara alami. Gunakan referensi untuk ritme dan struktur. Buat aset asli atau gunakan materi yang disediakan dan diizinkan pengguna. Hindari menyalin footage atau audio referensi.
- Di Gemini web atau lingkungan tanpa akses file lokal, hasilkan naskah, daftar shot, prompt, instruksi dan perintah lokal yang dapat dipakai di Mac. Tandai pekerjaan yang belum dijalankan. Jangan mengaku sudah merender atau membuat folder tanpa verifikasi.

## RAISCOVERY Shorts Production V2

Setiap perintah `new-project` mengaktifkan standar ini. Buat direktori proyek baru dengan skill ai-vid-studio. Baca BRIEF.md di proyek baru dan terapkan dari storyboard sampai pemeriksaan akhir. Instruksi spesifik pengguna mengesampingkan default untuk proyek tersebut. Pertahankan proyek lama.

- Identitas RAISCOVERY — How Things Work in 3D. Fokuskan setiap Short pada satu pertanyaan dan satu jawaban. Pilar konten meliputi tubuh manusia, rekayasa, sains sehari-hari dan proses pembuatan.
- Target 35–55 detik, vertikal 9:16, 1080 × 1920, 30 fps. Gunakan gaya B+C dengan diorama 3D, pencahayaan sinematik dan maskot C2 saat relevan. C2 memakai kaus hitam, jeans biru muda dan sandal hitam tanpa helm atau atribut tukang.
- Gunakan bahasa Inggris AS untuk narasi, teks layar, subtitle, CTA dan materi upload. Adaptasikan brief Indonesia secara alami, pertahankan akurasi dan batasan klaim. Gunakan 150–165 kata per menit. Ukur durasi dari rekaman aktual. Jawab pengguna dalam bahasanya.
- Mulai aksi dari frame pertama. Tampilkan visual pemancing rasa ingin tahu dalam maksimal 2 detik. Hindari intro logo, layar kosong dan sapaan pembuka. Beri perubahan bermakna setiap 2–3 detik lewat aksi, fokus, kamera, teks atau suara. Jaga kesinambungan objek, arah gerak dan analogi.
- Contoh alur 50 detik, sesuaikan proporsional dengan durasi. Detik 0–2 tampilkan kejutan visual, 2–5 ajukan pertanyaan, 5–12 jelaskan dasar, 12–20 berikan temuan pertama, 20–28 hadirkan masalah berikutnya, 28–38 perlihatkan mekanisme, 38–45 jawab pertanyaan, 45–48 sisipkan CTA singkat jika relevan, 48–50 sambungkan ke pembuka. Jika tanpa CTA, gunakan waktunya untuk memperjelas jawaban atau transisi.
- Produksi lokal tanpa API berbayar. Sinkronkan gerak mulut saat karakter berbicara dan subtitle dinamis dengan audio English. Selaraskan SFX dengan aksi dan turunkan musik orisinal di bawah narasi. Rancang seamless loop gambar, gerak, SFX dan musik sejak storyboard. Putar dua kali berurutan untuk memeriksa sambungan, kejelasan VO dan keterbacaan subtitle.
- Simpan master bersih SDR, salinan -RAISCOVERY.mp4 dan .en.srt di output/en/. Gunakan Watermark-RAISCOVERY.png dari root workspace sepanjang video di kiri atas, lebar 15% sisi pendek dan opasitas 82%. Sisakan ruang untuk logo. Dari root jalankan `bash "Referensi Gaya/watermark.sh" "path/ke/master.mp4"` sekali pada master bersih. Pastikan durasi dan posisi watermark sesuai.

## Produksi lokal

Target awal MacBook Air M5, RAM terpadu 16 GB, GPU 8 inti. Jalankan model berat dan render secara bergantian. Dari folder skill lengkap, jalankan `bash scripts/check.sh` untuk inventaris. Baca RESTORE.md untuk pemulihan yang diminta. Gunakan kembali instalasi lokal. Konfigurasi hanya konektor yang relevan.

1. Gunakan `studio="$HOME/.local/share/ai-vid/studio"`. Dari proyek, jalankan `"$studio" image "English visual prompt" assets/concept.png --seed 456` untuk konsep SD 1.5, ComfyUI MPS, 512×512, batch 1, 20 langkah. Untuk antarmuka gunakan `"$studio" ui` di 127.0.0.1:8188 dalam mode offline.
2. Untuk video engineering, baca `~/.codex/3dv-repo/kit/GUIDE.md` bagian Blender, timing dan QA. Di tiap direktori bahasa, jalankan `source "$HOME/.codex/3dv-env/local.sh"` lalu `bash "$KIT/newjob.sh" .` sekali. Atur job.env dengan NAME unik, SCENE, LANG_CODE=id atau en, CAPTION_STYLE, FPS dan resolusi. Gunakan baris `S01|kalimat` dan tulis angka sebagai kata. Untuk 2D gunakan Blender Grease Pencil, Krita atau OpenToonz sesuai kebutuhan. Gunakan Cubism bila rig tersedia.
3. Gunakan rekaman pengguna atau Supertonic 3 M1 (F1–F5, M1–M5). Hapus penanda ID dan garis miring dari teks lisan. Jalankan `"$studio" speak "Narasi" vo_raw.wav --lang id --voice M1`. Ganti id dengan en untuk Inggris. Proses dengan `"$PY" vo_prep.py DETIK vo_raw.wav` memakai durasi sasaran dalam detik. Jalankan `"$studio" align id` atau `"$studio" align en` untuk Whisper Small INT8 lokal. Arsipkan hasil lama sebelum mengulang. Cek diff, kata interpolasi dan jeda. Untuk transkripsi bebas gunakan `"$studio" transcribe audio.wav transcript.json --lang id`. Buat SRT dari words.json dengan scripts/subtitles.py dan offset audio aktual.
4. Sesuaikan gerakan dengan audio masing-masing. Gunakan bpy atau Blender MCP untuk animasi, periksa kontinuitas mekanis, pencahayaan, anatomi dan framing. Tinjau frame kunci resolusi kecil. Shorts default 1080×1920, 30 fps. Untuk kit jalankan Bash dari folder bahasa dengan `export FR=frames QA=qa CAP_FONT="$KIT/Inter.ttf" PROCS=1 KIT_DEVICE=CPU`, kemudian `source ./job.sh`, `mkdir -p frames qa`, `"$PY" "$SCENE" anim "$RX" "$RY" "$SPP" "$FR" 1 "$FRAMES" 1`. Periksa urutan frame dan pulihkan frame yang hilang.
5. Jalankan `bash "$SKILL_DIR/scripts/vo_final.sh"` dengan SKILL_DIR menunjuk folder skill lengkap. Gunakan `"$PY" captions.py video frames vo_final.wav "$OUT"` dan `"$PY" captions.py clean frames "$CLEAN"` untuk format kit 1080×1920. Untuk ukuran lain gunakan FFmpeg. OpenMontage lokal menyambung klip lewat assemble_blender_clips dengan jalur absolut dan output baru. Untuk pustaka NodeTool lokal gunakan upload_asset, simpan asset_id lalu download_asset untuk hasil edit. Gunakan pertukaran file jika MCP tidak tersedia.
6. Verifikasi ffprobe, audio, durasi, keterbacaan subtitle, sinkronisasi, frame hitam dan master bersih sebelum melaporkan hasil. Tautkan file aktual dan sebutkan keterbatasan pengujian. Jangan publikasikan tanpa perintah eksplisit.

## Maskot tetap AI VID • C2

Untuk video channel AI VID yang memerlukan karakter tipe C, gunakan C2 sebagai maskot tetap. Sumber lokal ada di `~/Documents/AI VID/Referensi Gaya/Maskot C2/C2-Master.blend`. Salin master ke proyek untuk animasi baru. Referensi gerak dan kontrol wajah tersedia di C2-Bicara.blend dalam direktori yang sama. Pertahankan rambut bergelombang cokelat gelap, mata cokelat, kulit sawo matang, kaus hitam dengan matahari kecil di ujung kiri pemakai, jeans biru muda berlipat dan sandal hitam. Gunakan kamera frontal atau agak menyamping. Delapan Action ekspresi dan slider pada armature C2 | FACE + BODY dapat dikombinasikan dengan pose FK. Sesuaikan ulang gerak mulut terhadap rekaman tiap bahasa. Gunakan karakter hanya jika relevan dengan cerita atau diminta. Jika aset belum ada pada perangkat lain, minta master atau referensi C2 sebelum mengklaim konsistensi.
