#!/bin/bash
# Lawful own-copy selective pull, NO QR (owner Dec 22 02:04 CST).
# DepotDownloader -username prompts for password interactively in terminal,
# then Steam Guard sends an approve tap to Steam Mobile (no QR scan).
# -remember-password caches the login token so later pulls are unattended.
# Usage: pull_owned_noqr.sh <app> <filelist> <dir>
# Apps: TEKKEN7 389730, WWE2K19 817130, WWE2K20 1015500, WWE2K22 1255630
set -e
DD="$(dirname "$0")/../depotdownloader/DepotDownloader"
"$DD" -app "$1" -os windows -username vil3m -remember-password -filelist "$2" -dir "$3" -validate
