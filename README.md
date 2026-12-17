# MAiSuh

Salah ketik perintah di terminal? Misuh dulu, baru dikoreksi.

MAiSuh adalah hook zsh/bash yang menangkap perintah yang tidak ditemukan.
Saat salah ketik, dia diam dulu dan tidak langsung menyarankan apa-apa. Setelah
kamu mengetik kata misuh seperti `anjir`, `njir`, `jing`, atau `waduh`, dia
menampilkan 3 kandidat perintah terdekat dan kamu bisa memilihnya untuk langsung
dijalankan.

## Demo

```text
$ aptget install git
zsh: command not found: aptget
$ njir
Mungkin maksud kamu:
  1. apt-get install git
  2. apt-key install git
  3. pager install git
Pilih [1-3], Enter untuk batal: 1
```

## Fitur

- Koreksi typo perintah dengan jarak Damerau-Levenshtein, termasuk huruf
  tertukar seperti `gti` -> `git`, `sl` -> `ls`, dan `aptget` -> `apt-get`.
- Seluruh argumen ikut dipertahankan: `aptget install git` -> `apt-get install git`.
- 3 rekomendasi teratas dari perintah di `PATH`, builtin shell, alias, fungsi,
  dan kamus perintah umum (Unix, Windows `cmd`, dan cmdlet PowerShell).
- Baru menyarankan setelah kamu misuh. Pilih nomor untuk langsung menjalankan
  perintahnya, lengkap dengan argumen (`gti status` -> `git status`).
- Mendukung zsh, bash, fish, dan PowerShell (Windows, macOS, Linux).
- Daftar misuh bisa ditambah sendiri lewat `~/.config/maisuh/misuh`.
- Hanya butuh Python 3 standard library.

## Instalasi

| Cara | Perintah |
| --- | --- |
| GitHub (sekarang bisa) | `pip install git+https://github.com/mohammadalfarabi/MAiSuh.git` |
| PyPI (setelah terbit) | `pip install MAiSuh` |
| Homebrew (tap) | `brew install mohammadalfarabi/maisuh/maisuh` |
| Arch Linux (AUR) | `yay -S maisuh` |
| Termux | `pkg install maisuh` (setelah paket masuk repo Termux, lihat `packaging/termux`) |

Di Ubuntu/Debian modern, pip bisa menolak dengan error `externally-managed-environment`.
Pakai pipx atau tambahkan `--user --break-system-packages`:

```sh
pip install --user --break-system-packages git+https://github.com/mohammadalfarabi/MAiSuh.git
```

Untuk Termux sebelum paket resmi tersedia:

```sh
pip install git+https://github.com/mohammadalfarabi/MAiSuh.git
```

### Menerbitkan paket

1. Tag rilis: `git tag v0.1.0 && git push --tags`.
2. Hitung sha256 tarball rilis, isi di `Formula/maisuh.rb`,
   `packaging/aur/PKGBUILD`, dan `packaging/termux/build.sh`.
3. Homebrew: buat repo `homebrew-maisuh` berisi folder `Formula/maisuh.rb`.
   Setelah itu `brew install mohammadalfarabi/maisuh/maisuh` (atau `brew install maisuh`
   bila sudah masuk homebrew-core).
4. AUR: kirim `packaging/aur/` ke `aur.archlinux.org`. Setelah disetujui
   `yay -S maisuh` / `sudo pacman -S maisuh` (butuh repo resmi untuk pacman).
5. Termux: kirim `packaging/termux/` ke `github.com/termux/termux-packages` agar
   `pkg install maisuh` tersedia.
6. PyPI: `pip install build twine && python -m build && twine upload dist/*`.

### Aktifkan hook shell

Setelah `pip install`, MAiSuh belum aktif sampai hook dipasang ke shell. Jalankan
sesuai shell-mu:

```sh
maisuh setup zsh          # zsh
maisuh setup bash         # bash
maisuh setup fish         # fish
maisuh setup powershell   # Windows PowerShell / PowerShell 7
```

Lalu buka terminal baru atau muat ulang:

```sh
source ~/.zshrc                              # zsh
source ~/.bashrc                             # bash
source ~/.config/fish/config.fish            # fish
. $PROFILE                                   # PowerShell
```

Di Windows (PowerShell):

```powershell
pip install --user git+https://github.com/mohammadalfarabi/MAiSuh.git
maisuh setup powershell
. $PROFILE
```

Kalau muncul `maisuh: command not found`, panggil lewat pip/module:

```sh
~/.local/bin/maisuh setup zsh    # Linux/macOS
python -m maisuh setup powershell  # Windows
```

Atau pasang manual:

```sh
eval "$(maisuh init zsh)"    # zsh
eval "$(maisuh init bash)"   # bash
maisuh init fish | source    # fish
maisuh init powershell | Invoke-Expression   # PowerShell
```

## Cara kerja per shell

- **zsh, bash, fish**: hook `command_not_found_*` menyimpan perintah terakhir yang
  gagal, lalu menunggu kamu misuh. Pilih nomor untuk langsung menjalankan koreksinya.
- **PowerShell (Windows)**: PowerShell tidak punya hook command-not-found, jadi
  `maisuh setup powershell` mendefinisikan fungsi untuk tiap kata misuh. Saat kamu
  mengetik misuh, MAiSuh membaca perintah terakhir dari history PowerShell dan
  menawarkan 3 koreksi. Argumen ikut dipertahankan.

## Pemakaian

1. Salah ketik perintah, misalnya `hlp` atau `aptget install git`.
2. Ketik kata misuh, misalnya `jing`, `anjir`, atau `waduh`.
3. Pilih `1`-`3` untuk menjalankan, atau Enter untuk batal.

State typo terakhir berlaku selama 120 detik.

## Kustomisasi misuh

Buat file `~/.config/maisuh/misuh` berisi satu kata per baris:

```text
gabut
yaelah
# baris yang diawali # diabaikan
```

Lokasi file bisa diganti lewat environment variable `MAISUH_KUSTOM`.

## Tes

```sh
python3 test_maisuh.py
```

## Uninstall

| Cara install | Perintah hapus |
| --- | --- |
| pip / PyPI / GitHub | `pip uninstall MAiSuh` |
| Homebrew | `brew uninstall maisuh` |
| Arch Linux (AUR/pm) | `yay -Rns maisuh` atau `sudo pacman -Rns maisuh` |
| Termux | `pkg uninstall maisuh` |

Lalu bersihkan konfigurasi dan hook shell:

```sh
rm -rf ~/.config/maisuh
sed -i '/maisuh init/d' ~/.zshrc ~/.bashrc
```

Jika memakai `pipx`, ganti dengan `pipx uninstall MAiSuh`.

## Lisensi

MIT
