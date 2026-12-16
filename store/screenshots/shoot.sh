#!/bin/bash
# shoot.sh OUT.png FONTSIZE WAIT "cmd"  - real xterm under Xvfb, 1440x1080 (run in devbox)
# Env BIN=dir with a "bobrossquotes" wrapper (PYTHONPATH=<repo> python3 <repo>/bobross), cwd /home/user.
# Needs Xvfb, xterm, xdotool, ImageMagick, Ubuntu Mono. The quote is random: take several, keep the good ones.
here=$(cd "$(dirname "$0")" && pwd)
out=$1 fs=$2 wait=$3; shift 3
D=:91
Xvfb $D -screen 0 1440x1080x24 >/dev/null 2>&1 & XV=$!; sleep 1.5
DISPLAY=$D LC_ALL=C.UTF-8 TERM=xterm-256color xterm -geometry 80x24+0+0 -fa 'Ubuntu Mono' -fs "$fs" \
  -bg '#151d29' -fg '#e6eaf0' -cr '#e6eaf0' -xrm 'XTerm*color4: #7aa2f7' -xrm 'XTerm*color12: #9ab8ff' \
  -bc -b 28 +sb -T bobrossquotes -e "$here/run.sh" "$@" & XT=$!
sleep 0.6; DISPLAY=$D xdotool search --sync --class xterm windowsize 1440 1080
sleep "$wait"; DISPLAY=$D import -window root "$out"; kill $XT $XV 2>/dev/null; wait 2>/dev/null
