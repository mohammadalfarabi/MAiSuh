import json
import os
import subprocess
import sys
import tempfile
import time

from maisuh import UMUM, jarak, saran


def main():
    assert jarak("gti", "git") == 1
    assert jarak("jing", "ping") == 1
    assert jarak("ls", "sl") == 1
    assert jarak("hlp", "help") == 1
    assert jarak("abc", "abc") == 0

    perintah = UMUM | {"git", "ping", "ls", "grep", "python3", "install"}
    assert saran("hlp", perintah)[0] == "help"
    assert saran("jing", perintah)[0] == "ping"
    assert saran("gti", perintah)[0] == "git"
    assert saran("sl", perintah)[0] == "ls"
    assert saran("dockr", perintah)[0] == "docker"
    assert saran("get-chiditem", perintah)[0] == "Get-ChildItem"
    assert saran("Get-ChidItem", perintah)[0] == "Get-ChildItem"
    assert len(saran("jing", perintah)) == 3

    skrip = os.path.join(os.path.dirname(os.path.abspath(__file__)), "maisuh.py")
    with tempfile.TemporaryDirectory() as d:
        for nama in ("ping", "git"):
            path = os.path.join(d, nama)
            with open(path, "w") as f:
                f.write("#!/bin/sh\necho 'git ok' \"$@\"\n")
            os.chmod(path, 0o755)
        state = os.path.join(d, "state.json")
        misuh_custom = os.path.join(d, "misuh")
        with open(misuh_custom, "w") as f:
            f.write("# komentar\ngabut\n")
        env = dict(
            os.environ, PATH=d, MAISUH_STATE=state, MAISUH_KUSTOM=misuh_custom
        )

        def jalan(*args, input=None):
            return subprocess.run(
                [sys.executable, skrip, *args],
                text=True, capture_output=True, env=env, input=input,
            )

        r = jalan("hlp")
        assert r.returncode == 127 and r.stdout == ""
        assert "command not found: hlp" in r.stderr
        assert "Mungkin" not in r.stderr
        assert os.path.exists(state)

        r = jalan("njir", input="1\n")
        assert r.returncode == 0 and r.stdout.strip() == "help"
        assert "1. help" in r.stderr
        assert not os.path.exists(state)

        r = jalan("njir", input="1\n")
        assert r.returncode == 127 and r.stdout == ""
        assert "Mungkin" not in r.stderr

        r = jalan("pign", "8.8.8.8")
        assert r.returncode == 127 and r.stdout == ""
        r = jalan("anjir", input="1\n")
        assert r.returncode == 0 and r.stdout.strip() == "ping 8.8.8.8"

        r = jalan("pign", "8.8.8.8")
        assert r.returncode == 127
        r = jalan("gabut", input="1\n")
        assert r.returncode == 0 and r.stdout.strip() == "ping 8.8.8.8"

        r = jalan("aptget", "install", "git")
        assert r.returncode == 127 and r.stdout == ""
        r = jalan("njir", input="1\n")
        assert r.returncode == 0 and r.stdout.strip() == "apt-get install git"
        assert "1. apt-get install git" in r.stderr

        r = jalan("hlp")
        assert r.returncode == 127
        r = jalan("jing", input="1\n")
        assert r.returncode == 0 and r.stdout.strip() == "help"

        r = jalan("hlp")
        assert r.returncode == 127
        r = jalan("waduh", input="\n")
        assert r.returncode == 127 and r.stdout == ""

        with open(state, "w") as f:
            json.dump({"argv": ["hlp"], "waktu": time.time() - 999}, f)
        r = jalan("njir", input="1\n")
        assert r.returncode == 127 and r.stdout == ""

        r = jalan("git")
        assert r.returncode == 0 and "sudah ada" in r.stdout

        r = jalan("init", "zsh")
        assert r.returncode == 0 and "command_not_found_handler" in r.stdout
        r = jalan("init", "bash")
        assert r.returncode == 0 and "command_not_found_handle" in r.stdout
        r = jalan("init", "fish")
        assert r.returncode == 0 and "fish_command_not_found" in r.stdout
        r = jalan("init", "powershell")
        assert r.returncode == 0 and "_maisuh_pick" in r.stdout
        assert "function jing" in r.stdout

        r = jalan("pick", "aptget install git", input="1\n")
        assert r.returncode == 0 and r.stdout.strip() == "apt-get install git"
        assert "1. apt-get install git" in r.stderr
        wrap = os.path.join(d, "maisuh")
        with open(wrap, "w") as f:
            f.write(f"#!/bin/sh\nexec {sys.executable} {skrip} \"$@\"\n")
        os.chmod(wrap, 0o755)
        env2 = dict(env, PATH=d + os.pathsep + os.environ["PATH"])
        home = os.path.join(d, "home")
        os.makedirs(home)
        env3 = dict(env2, HOME=home)
        for _ in range(2):
            r = subprocess.run(
                ["maisuh", "setup", "zsh"], text=True, capture_output=True, env=env3
            )
            assert r.returncode == 0
        zshrc = open(os.path.join(home, ".zshrc")).read()
        assert zshrc.count("init zsh") == 1
        r = subprocess.run(
            ["zsh", "-f", "-c", "source ~/.zshrc; gti --version; jing"],
            text=True, capture_output=True, env=env3, input="1\n",
        )
        assert r.returncode == 0 and "git ok --version" in r.stdout
        for sh in ("zsh", "bash"):
            r = subprocess.run(
                [sh, "-c", f'eval "$(maisuh init {sh})"; gti --version; jing'],
                text=True, capture_output=True, env=env2, input="1\n",
            )
            assert r.returncode == 0
            assert "git ok --version" in r.stdout
            assert "1. git --version" in r.stderr

    print("OK")


main()
