#!/usr/bin/env python3
from os import system as cmd
from shutil import which
from subprocess import run as capt_out
import os
import sys

theme = "1;37" #fallback white

if os.path.exists("/etc/os-release"):
    with open("/etc/os-release") as f:
        lines = f.readlines()
        for line in lines:
            if line.startswith("ID="):
                os_sys = line.strip().replace("ID=", "").replace('"', '').replace("'", "")
                break
        f.seek(0)
        os_info = f.read().lower()
        if "rhel" in os_info or "debian" in os_info:
            theme = "1;31" #red
            theme_acc = "1;37;41"
        elif "ubuntu" in os_info:
            theme = "1;33" #yellow/orange
            theme_acc = "1;37;43"
        elif "fedora" in os_info or "arch" in os_info or "alpine" in os_info:
            theme = "1;34" #blue
            theme_acc = "1;37;44"
        elif "slackware" in os_info or "gentoo" in os_info:
            theme = "1;35" #purple
            theme_acc = "1;37;45"
        elif "suse" in os_info:
            theme = "1;32" #green
            theme_acc = "1;37;42"
else:
    os_sys = 'nil'

if which("figlet"):
    if os_sys == 'nil':
        logo = capt_out("uname | figlet", shell=True, capture_output=True, text=True)
    else:
        comd = f"echo {os_sys} | figlet"
        logo = capt_out(comd, shell=True, capture_output=True, text=True)
    print(f'\033[{theme}m{logo.stdout}\033[0m', end="")
else:
    print("Install 'figlet' to show ASCII art!")
print(f"\033[1;{theme_acc}m-----SOFTWARE-----\033[0m")
print(f"\033[{theme}mSystem: \033[0m")
cmd("uname -o -n -r")
print(f"\033[{theme}mMemory: \033[0m")
cmd("free -Lh")
print(f"\033[{theme}mDrives: \033[0m")
cmd("lsblk -A -N")
print(f"\033[{theme}mUptime: \033[0m")
cmd("uptime")
print(f"\033[{theme_acc}m-----HARDWARE-----\033[0m")
print(f"\033[{theme}mGPUs: \033[0m")
cmd("lspci | grep -i vga")
print(f"\033[{theme}mCPU: \033[0m")
cmd('cat /proc/cpuinfo | grep "model name" | head -n 1')
if len(sys.argv) != 1:
    if sys.argv[1] == 'debug':
        print("Debug:\n" + theme + "\n" + os_sys + "\n" + comd)
