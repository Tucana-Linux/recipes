---
name: intel-ucode
version: 20260227
src: https://github.com/intel/Intel-Linux-Processor-Microcode-Data-Files/archive/refs/tags/microcode-{version}.tar.gz
depends: [linux-tucana, linux-firmware]
---
# Get Package

# Build
mkdir -p $PKG_DIR/usr/lib/firmware/intel-ucode
cp -rpv intel-ucode/* $PKG_DIR/usr/lib/firmware/intel-ucode

echo "cd /boot
mkinitramfs $(uname -r)"
