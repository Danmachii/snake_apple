# Snake Apple

Game Snake klasik berbasis Python dan Pygame dengan tampilan arena papan catur hijau, tubuh ular biru menyambung mulus, efek suara prosedural tanpa aset eksternal, serta arsitektur OOP modular.

## Fitur Utama

- **Tampilan Visual & Header Bar:**
  - Header hijau zaitun gelap (`#4A752C`) yang menampilkan ikon apel + skor saat ini, ikon trofi emas + *high score*, serta ikon speaker (*sound on/off*) di sisi kanan.
  - Arena *checkerboard* hijau (`#AAD751` dan `#A2D149`) berukuran `17 x 15` petak dengan bingkai luar hijau zaitun (`#578A34`).
  - Ular biru (`#4573E8`) bertubuh tabung menyambung (*continuous tubular body*) dengan belokan dan ujung ekor membulat, *drop shadow* halus, serta mata kartun yang menghadap sesuai arah gerak.
  - Apel merah dengan kilau, tangkai, daun hijau, dan bayangan di bawahnya.
- **Efek Suara Prosedural:**
  - Suara saat makan apel, berbelok, dan *game over* dibuat langsung melalui `pygame.mixer` tanpa file `.wav`/`.mp3` eksternal.
  - Status *mute* dapat diubah lewat klik ikon speaker di header atau tombol `M`.
- **High Score Persisten:**
  - Rekor tertinggi disimpan otomatis ke file lokal `high_score.json` (diabaikan oleh Git melalui `.gitignore`).
- **Kontrol Responsif & Input Buffer:**
  - Penyangga arah (`next_dir`) mencegah ular berbalik $180^\circ$ secara tidak sengaja saat tombol ditekan cepat.
  - Overlay *Game Over* menampilkan ringkasan skor dan mendukung *restart* instan.

## Prasyarat & Instalasi

Pastikan Python 3.10+ sudah terpasang, lalu instal dependensi:

```bash
pip install -r requirements.txt
```

## Cara Menjalankan

```bash
cd "D:\ALL CODE\Personal\snake_apple"
python main.py
```

*(Di Windows dengan Python Launcher, jalankan `py main.py` jika perintah `python` belum terdaftar di PATH.)*

## Kontrol Permainan

| Input | Aksi |
| :--- | :--- |
| `↑` / `W` | Bergerak ke atas |
| `↓` / `S` | Bergerak ke bawah |
| `←` / `A` | Bergerak ke kiri |
| `→` / `D` | Bergerak ke kanan |
| `M` atau Klik Ikon Speaker | Mengaktifkan / mematikan suara (*mute*) |
| `SPASI` atau `ENTER` | Mulai ulang permainan saat *Game Over* |
| `ESC` / Tutup Jendela | Keluar dari permainan |

## Struktur Proyek

```text
snake_apple/
├── main.py              # Entry point tipis untuk menjalankan game
├── config.py            # Konstanta dimensi, grid, kecepatan, dan palet warna
├── game.py              # Game loop, manajemen state, input, dan persistensi skor
├── renderer.py          # Penggambaran header, arena, bayangan, ular, apel, dan overlay
├── sound.py             # Generator efek suara prosedural dan kontrol mute
├── entities/
│   ├── __init__.py
│   ├── snake.py         # Logika pergerakan, input buffer, pertumbuhan, dan tabrakan
│   └── apple.py         # Logika spawn apel di luar koordinat tubuh ular
├── requirements.txt
├── .gitignore
└── README.md
```
