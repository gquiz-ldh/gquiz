#!/bin/bash
# Tải các thư viện bên thứ ba (bản đúng như trang đang dùng) từ npm vào nguon/libs/. Chỉ cần chạy một lần.
set -e
cd "$(dirname "$0")"; mkdir -p libs; cd libs
get() { # get <thư mục> <gói@phiên bản>
  [ -d "$1/package" ] && { echo "đã có $1"; return; }
  mkdir -p "$1"; f=$(npm pack "$2" --silent); tar -xzf "$f" -C "$1"; rm -f "$f"; echo "tải xong $2 → libs/$1"
}
get mj mathjax@3.2.2
get xlsx-0.18.5 xlsx@0.18.5
get pdfjs-dist-3.11.174 pdfjs-dist@3.11.174
get three three@0.128.0
get qr qrcode-generator@1.4.4
get jsqr jsqr@1.4.0
get mammoth-1.6.0 mammoth@1.6.0
