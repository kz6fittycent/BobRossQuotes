#!/bin/bash
# Inside xterm: print a prompt + each command, run it, end on an empty prompt.
# BIN = a dir whose bobrossquotes runs this repo (shoot.sh users: see below).
P=$'\e[1;32muser@ubuntu\e[0m:\e[1;34m'"${PWD/#\/home\/user/\~}"$'\e[0m$ '
sleep 1   # let shoot.sh size the window first
for c in "$@"; do
  printf '%s%s\n' "$P" "$c"
  c="${c//bobrossquotes/$BIN/bobrossquotes}"
  eval "$c"; echo
done
printf '%s' "$P"; sleep 120
