#!/usr/bin/env python3
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
from collections import Counter

UMUM = set("""
help man info cd pwd pushd popd dirs echo printf read export unset set source alias unalias
history fc jobs fg bg disown wait exit logout exec eval trap type which whereis command
builtin hash rehash shopt setopt unsetopt bindkey autoload zmodload compgen complete compopt
declare typeset local readonly let time times umask ulimit true false test [ clear reset tput stty
locale ls ll la cp mv rm rmdir mkdir touch ln chmod chown chgrp stat file readlink realpath
basename dirname cat tac head tail less more nl wc sort uniq cut paste join comm tr sed awk gawk
mawk grep egrep fgrep rg ag ack diff diff3 cmp patch tee xargs find locate updatedb fd tree du df
mount umount lsblk blkid findmnt free top htop btop ps pgrep pkill kill killall nice renice nohup
sleep watch timeout seq yes shuf expr bc dc factor base64 md5sum sha1sum sha256sum sha512sum cksum
gzip gunzip zcat bzip2 bunzip2 xz unxz zstd tar zip unzip 7z rar unrar cpio dd sync date cal uptime
uname hostname hostnamectl whoami id groups who w last users passwd su sudo doas visudo chroot env
printenv mktemp install shred truncate split ping ping6 traceroute tracepath mtr dig nslookup host
whois curl wget http httpie aria2c axel ssh scp sftp rsync rclone telnet nc ncat netcat socat nmap
tcpdump tshark wireshark ifconfig ip iwconfig iw iftop nload ss netstat route arp iptables nft ufw
firewall-cmd openssl keytool ssh-keygen ssh-add ssh-agent ssh-copy-id systemctl journalctl service
chkconfig update-rc.d cron crontab at anacron loginctl timedatectl localectl reboot poweroff shutdown
halt init dmesg lspci lsusb lsmod modprobe insmod rmmod depmod lscpu lshw dmidecode inxi neofetch
fastfetch screenfetch sensors alsamixer amixer pactl pipewire wpctl xrandr wmctrl xdotool xclip xsel
wl-copy wl-paste notify-send dunstify systemd-run systemd-analyze make cmake ninja meson autoconf
automake gcc g++ clang clang++ cc c++ ld ar nm objdump readelf strip gdb lldb valgrind strace ltrace
perf rustc cargo rustup go gofmt javac java jar javap mvn gradle gradlew ant kotlinc kotlin scala sbt
zig nim crystal deno bun node npm npx yarn pnpm corepack tsc eslint prettier vite webpack python
python2 python3 pip pip3 pipx uv poetry pipenv conda mamba micromamba virtualenv pytest ruff black
flake8 mypy pyright ipython jupyter ruby gem bundle bundler irb rake rbenv rvm php composer perl cpan
lua luajit luac R Rscript julia swift swiftc xcodebuild xcrun powershell pwsh nasm as git gh glab svn
hg bzr fossil tig lazygit gitui git-lfs vim nvim vi nano emacs micro helix hx kak code codium subl
atom ed joe mcedit pico docker docker-compose podman podman-compose buildah skopeo kubectl k9s helm
helmfile minikube kind k3d k3s eksctl aws az gcloud gsutil doctl flyctl heroku vercel netlify wrangler
terraform tofu terragrunt ansible ansible-playbook ansible-galaxy vagrant packer qemu-system-x86_64
qemu-img virsh virt-install multipass limactl colima nerdctl ctr crictl lxc lxd incus mysql mariadb
psql pg_dump pg_restore pg_ctl postgres sqlite3 sqlite redis-cli redis-server mongosh mongo mongodump
mongorestore sqlplus clickhouse-client influx cqlsh duckdb usql mycli pgcli litecli ffmpeg ffprobe
convert magick mogrify identify exiftool gs pandoc pdflatex xelatex lualatex latexmk bibtex libreoffice
soffice evince okular zathura feh sxiv mpv vlc mplayer cmus ncmpcpp mpg123 sox play rec youtube-dl
yt-dlp spotdl flac lame oggenc mediainfo pdfinfo pdftotext pdfunite qpdf pdftk mutool xdg-open xdg-mime
xdg-user-dirs-update gio gsettings dconf xprop xwininfo scrot maim flameshot grim slurp wf-recorder obs
gnome-screenshot spectacle apt apt-get aptitude dpkg dnf yum rpm zypper pacman yay paru pamac apk emerge
eopkg xbps-install flatpak snap nix nix-env nix-shell brew port pkg pkgin winget choco scoop jq yq fzf
skim bat batcat eza exa lsd zoxide delta broot ranger nnn mc tmux screen zellij byobu gpg gpg2 sshfs
fusermount encfs age sops pass keepassxc-cli bw op hashcat john entr inotifywait qrencode zbarimg
tesseract trans cowsay fortune lolcat figlet toilet banner cmatrix sl espeak say
""".split())

UMUM |= set("""
dir cls copy del erase ren rename md rd type more findstr fc comp start explorer control mstsc
tasklist taskkill schtasks robocopy xcopy attrib chkdsk diskpart fsutil assoc ftype setx net
reg sc pwsh powershell winget choco scoop where msiexec shutdown restart logoff
Get-ChildItem Get-Content Set-Content Add-Content Clear-Content Get-Item Set-Item Remove-Item
Copy-Item Move-Item Rename-Item New-Item Get-Location Set-Location Push-Location Pop-Location
Get-Help Get-Command Get-Process Start-Process Stop-Process Get-Service Start-Service Stop-Service
Restart-Service Get-History Invoke-Expression Invoke-WebRequest Invoke-RestMethod Select-Object
Where-Object ForEach-Object Sort-Object Group-Object Measure-Object Format-Table Format-List
Select-String Out-File Out-Host Out-Null Tee-Object Get-Member Get-Variable Set-Variable Get-Module
Import-Module Install-Module Update-Module Test-Path Test-Connection Test-NetConnection
Resolve-DnsName Get-NetIPAddress Get-NetAdapter Get-NetTCPConnection Get-FileHash Get-Date Get-Random
Get-Host Write-Output Write-Host Write-Error Write-Verbose Read-Host Start-Sleep Start-Job Get-Job
Receive-Job Wait-Job Remove-Job Start-Transcript Stop-Transcript Get-ExecutionPolicy
Set-ExecutionPolicy Get-ItemProperty Set-ItemProperty Remove-ItemProperty New-Object Add-Type
Get-Acl Set-Acl Get-EventLog Get-WinEvent Get-CimInstance Get-WmiObject Get-ComputerInfo
Get-LocalUser New-LocalUser Get-LocalGroup Add-LocalGroupMember Get-Volume Get-Disk Get-Partition
Mount-DiskImage Dismount-DiskImage Expand-Archive Compress-Archive ConvertTo-Json ConvertFrom-Json
ConvertTo-Csv ConvertFrom-Csv ConvertFrom-SecureString ConvertTo-SecureString Get-Credential
Get-Clipboard Set-Clipboard Get-PSDrive New-PSDrive Remove-PSDrive Get-TimeZone Set-TimeZone
Get-Culture Get-PackageProvider Get-Package Find-Package Install-Package Uninstall-Package
Get-InstalledModule Get-InstalledScript Install-Script Uninstall-Script Get-Error Get-Event
gci gc sc ii iex irm iwr clear-host
""".split())

MISUH = set("""
anjir njir jir jing njing anjing anjeng anjg ajg jink anying njirr anjirr
asem asw asu waduh waduu aduh duh astaga astagfirullah astaghfirullah yaallah yaelah yallah
sial sialan apes apess mampus mati kampret kampang bangsat bgst bgsat bajingan keparat brengsek
berengsek bedebah babi monyet kunyuk setan iblis jangkrik jancok jancuk jancik dancok dancuk
damput cok cuk tai taik tahi tahik goblok goblog gblk tolol tll bego bebal dungu pekok bacot bocot
cangkem congor kontol kntl memek mmk ngentot entot ngewe coli colmek bokep puki pukimak kimak
pantek pntk pelacur lonte perek sundal jembut gila gilak parah pusing stres stress rusuh ribet
gawat ampun tobat lha loh lah kok ah ahh huh heh alamak kacrut wkwk wkwkwk wtf damn shit fuck
fucking bitch asshole crap hell ffs omg bruh
""".split())

STATE = os.environ.get("MAISUH_STATE")

HOOK_ZSH = r'''
command_not_found_handler() {
  local extra out
  extra="${(k)builtins} ${(k)aliases} ${(k)functions} ${reswords}"
  out=$(MAISUH_SHELL=zsh MAISUH_EXTRA="$extra" MAISUH_STATE="/tmp/maisuh-${UID}-$$" maisuh "$@")
  if [[ -n "$out" ]]; then
    eval "$out"
    return $?
  fi
  return 127
}
'''.strip()

HOOK_BASH = r'''
command_not_found_handle() {
  local extra out
  extra="$(compgen -b) $(compgen -A function) $(compgen -a)"
  out=$(MAISUH_SHELL=bash MAISUH_EXTRA="$extra" MAISUH_STATE="/tmp/maisuh-$(id -u)-$$" maisuh "$@")
  if [[ -n "$out" ]]; then
    eval "$out"
    return $?
  fi
  return 127
}
'''.strip()

HOOK_FISH = r'''
function fish_command_not_found
    set -l extra (builtin -n) (functions -n)
    set -l out (env MAISUH_SHELL=fish MAISUH_EXTRA="$extra" MAISUH_STATE="/tmp/maisuh-$fish_pid" maisuh $argv)
    if test -n "$out"
        eval $out
        return 0
    end
    return 127
end
'''.strip()

HOOKS = {"zsh": HOOK_ZSH, "bash": HOOK_BASH, "fish": HOOK_FISH}
SHELLS = ("zsh", "bash", "fish", "powershell")

PS_TEMPLATE = r'''
function _maisuh_pick([string]$kata) {
  $h = Get-History -Count 2
  if ($h.Count -ge 2) {
    $line = $h[0].CommandLine
    $out = __PANGGIL__ pick $line
    if ($LASTEXITCODE -eq 0 -and $out) { Invoke-Expression $out; return }
  }
  Write-Host "$kata`: command not found"
}
__DEFS__
'''.strip()


def ps_quote(s):
    return "'" + s.replace("'", "''") + "'"


def fish_quote(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def hook_powershell():
    exe = shutil.which("maisuh")
    if exe:
        panggil = f"& {ps_quote(os.path.abspath(exe))}"
    else:
        panggil = f"& {ps_quote(sys.executable)} -m maisuh"
    kata = sorted(k for k in daftar_misuh() if k.isalnum())
    defs = "\n".join(f"function {k} {{ _maisuh_pick {ps_quote(k)} }}" for k in kata)
    return PS_TEMPLATE.replace("__PANGGIL__", panggil).replace("__DEFS__", defs)


def shell_default():
    if os.name == "nt":
        return "powershell"
    return os.path.basename(os.environ.get("SHELL", "zsh"))


def normal_shell(s):
    s = s.lower()
    return "powershell" if s in ("pwsh", "powershell") else s


def shell():
    return os.environ.get("MAISUH_SHELL", "zsh")


def daftar_misuh():
    kata = set(MISUH)
    path = os.path.expanduser(os.environ.get("MAISUH_KUSTOM", "~/.config/maisuh/misuh"))
    try:
        with open(path) as f:
            for baris in f:
                baris = baris.strip().lower()
                if baris and not baris.startswith("#"):
                    kata.add(baris)
    except OSError:
        pass
    return kata


def jarak(a, b):
    a, b = a.lower(), b.lower()
    la, lb = len(a), len(b)
    d = [[0] * (lb + 1) for _ in range(la + 1)]
    for i in range(la + 1):
        d[i][0] = i
    for j in range(lb + 1):
        d[0][j] = j
    for i in range(1, la + 1):
        for j in range(1, lb + 1):
            biaya = 0 if a[i - 1] == b[j - 1] else 1
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + biaya)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[la][lb]


def daftar_perintah():
    hasil = set()
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        try:
            isi = os.listdir(folder)
        except OSError:
            continue
        for nama in isi:
            path = os.path.join(folder, nama)
            if not os.path.isdir(path) and os.access(path, os.X_OK):
                if os.name == "nt":
                    dasar, ext = os.path.splitext(nama)
                    if ext.lower() in (".exe", ".bat", ".cmd", ".com"):
                        nama = dasar
                hasil.add(nama)
    return hasil


def saran(kata, perintah, batas=3):
    huruf = Counter(kata.lower())
    hasil = sorted(
        (
            jarak(kata, p) / max(len(kata), len(p)),
            jarak(kata, p),
            -sum((huruf & Counter(p.lower())).values()),
            len(p),
            p,
        )
        for p in perintah if p.lower() != kata.lower()
    )
    return [p for *_, p in hasil[:batas]]


def simpan(argv):
    if not STATE:
        return
    try:
        with open(STATE, "w") as f:
            json.dump({"argv": argv, "waktu": time.time()}, f)
    except OSError:
        pass


def ambil():
    if not STATE:
        return None
    try:
        with open(STATE) as f:
            data = json.load(f)
    except (OSError, ValueError):
        return None
    hapus()
    if time.time() - data.get("waktu", 0) > 120:
        return None
    return data


def hapus():
    if STATE:
        try:
            os.remove(STATE)
        except OSError:
            pass


def kandidat():
    return daftar_perintah() | set(os.environ.get("MAISUH_EXTRA", "").split()) | UMUM


def misuh(kata):
    data = ambil()
    if not data:
        print(f"{shell()}: command not found: {kata}", file=sys.stderr)
        return 127
    argv = data.get("argv", [data.get("kata", "")])
    typo, sisa = argv[0], argv[1:]
    calon = saran(typo, kandidat())
    print(f"Mungkin maksud kamu:", file=sys.stderr)
    for i, p in enumerate(calon, 1):
        print(f"  {i}. {shlex.join([p] + sisa)}", file=sys.stderr)
    print(f"Pilih [1-{len(calon)}], Enter untuk batal: ", end="", file=sys.stderr, flush=True)
    jawab = sys.stdin.readline().strip()
    if jawab.isdigit() and 1 <= int(jawab) <= len(calon):
        print(shlex.join([calon[int(jawab) - 1]] + sisa))
        return 0
    return 127


def pick(baris):
    baris = baris.strip()
    if not baris:
        return 127
    bagian = baris.split(None, 1)
    typo = bagian[0]
    sisa = bagian[1] if len(bagian) > 1 else ""
    calon = saran(typo, kandidat())
    print("Mungkin maksud kamu:", file=sys.stderr)
    for i, p in enumerate(calon, 1):
        print(f"  {i}. {(p + ' ' + sisa).rstrip()}", file=sys.stderr)
    print(f"Pilih [1-{len(calon)}], Enter untuk batal: ", end="", file=sys.stderr, flush=True)
    jawab = sys.stdin.readline().strip()
    if jawab.isdigit() and 1 <= int(jawab) <= len(calon):
        print((calon[int(jawab) - 1] + " " + sisa).rstrip())
        return 0
    return 127


def profil_powershell():
    for nama in ("pwsh", "powershell"):
        exe = shutil.which(nama)
        if not exe:
            continue
        r = subprocess.run(
            [exe, "-NoProfile", "-Command", "$PROFILE"],
            capture_output=True, text=True,
        )
        path = r.stdout.strip().splitlines()
        if path:
            return os.path.expanduser(path[0].strip())
    return None


def setup(sh):
    if sh == "powershell":
        rc = profil_powershell()
        if not rc:
            print("PowerShell tidak ditemukan di mesin ini.", file=sys.stderr)
            return 1
        isi = ""
        try:
            with open(rc, encoding="utf-8") as f:
                isi = f.read()
        except OSError:
            pass
        if "_maisuh_pick" not in isi:
            os.makedirs(os.path.dirname(rc) or ".", exist_ok=True)
            with open(rc, "a", encoding="utf-8") as f:
                if isi and not isi.endswith("\n"):
                    f.write("\n")
                f.write("\n" + hook_powershell() + "\n")
        print(f"MAiSuh aktif di {rc}. Jalankan: . $PROFILE")
        return 0

    rc = os.path.expanduser({
        "zsh": "~/.zshrc",
        "bash": "~/.bashrc",
        "fish": "~/.config/fish/config.fish",
    }[sh])
    exe = os.path.abspath(shutil.which("maisuh") or sys.argv[0])
    exe_dir = os.path.dirname(exe)
    baris = []
    if sh == "fish":
        if exe_dir not in os.environ.get("PATH", "").split(os.pathsep):
            baris.append("fish_add_path " + fish_quote(exe_dir))
        baris.append(fish_quote(exe) + " init fish | source")
    else:
        if exe_dir not in os.environ.get("PATH", "").split(os.pathsep):
            baris.append(f'export PATH="{exe_dir}:$PATH"')
        baris.append(f'eval "$("{exe}" init {sh})"')
    isi = ""
    try:
        with open(rc) as f:
            isi = f.read()
    except OSError:
        pass
    tambah = [b for b in baris if b not in isi]
    if tambah:
        os.makedirs(os.path.dirname(rc) or ".", exist_ok=True)
        with open(rc, "a") as f:
            if isi and not isi.endswith("\n"):
                f.write("\n")
            f.write("\n".join(tambah) + "\n")
    print(f"MAiSuh aktif di {rc}. Jalankan: source {rc}")
    return 0


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print("Pakai: maisuh <perintah> [argumen...]\n"
              "      maisuh init <zsh|bash|fish|powershell>\n"
              "      maisuh setup <zsh|bash|fish|powershell>")
        return 0

    if args[0] in ("init", "setup"):
        sh = normal_shell(args[1] if len(args) > 1 else shell_default())
        if sh not in SHELLS:
            print("Shell tidak didukung. Pakai: zsh, bash, fish, powershell", file=sys.stderr)
            return 1
        if args[0] == "setup":
            return setup(sh)
        print(hook_powershell() if sh == "powershell" else HOOKS[sh])
        return 0

    if args[0] == "pick":
        return pick(" ".join(args[1:]))

    kata, sisa = args[0], args[1:]
    if kata in daftar_misuh() and STATE:
        return misuh(kata)

    if "/" in kata:
        print(f"{shell()}: command not found: {kata}", file=sys.stderr)
        return 127

    nyata = daftar_perintah() | set(os.environ.get("MAISUH_EXTRA", "").split())
    if kata in nyata:
        print(f"Perintah '{kata}' sudah ada.")
        return 0

    simpan(args)
    print(f"{shell()}: command not found: {kata}", file=sys.stderr)
    return 127


def cli():
    sys.exit(main())


if __name__ == "__main__":
    sys.exit(main())
