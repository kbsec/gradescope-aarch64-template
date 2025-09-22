#!/usr/bin/env bash
set -euo pipefail
echo "Building..."
apt-get update
apt-get install -y --no-install-recommends \
  gcc-aarch64-linux-gnu \
  g++-aarch64-linux-gnu \
  qemu-user-static \
  libc6-dev-arm64-cross \
  make \
  python3 \
  python3-pip \
  zip \
  wget

# Install gradescope-utils
pip3 install gradescope-utils

# Download a minimal pre-built aarch64 rootfs
echo "[*] Downloading minimal aarch64 rootfs..."
mkdir -p /opt/aarch64-rootfs

# Use Ubuntu's pre-built rootfs
wget -q -O /tmp/ubuntu-base.tar.gz \
  "http://cdimage.ubuntu.com/ubuntu-base/releases/22.04/release/ubuntu-base-22.04.1-base-arm64.tar.gz"

# Extract to our rootfs location
cd /opt/aarch64-rootfs
tar -xzf /tmp/ubuntu-base.tar.gz
rm /tmp/ubuntu-base.tar.gz

echo "[*] Setup complete: cross-compiler, QEMU with pre-built rootfs, Python, and gradescope-utils installed."

