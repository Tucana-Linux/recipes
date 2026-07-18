---
name: mkinitramfs
version: 5.0.2
src: https://www.linuxfromscratch.org/blfs/view/svn/postlfs/initramfs.html
depends: [cpio, bash]
make_depends: [bash, coreutils, grep, m4, make, perl, sed, texinfo]
---
# Taken straight from LFS (with a couple modifications)
# Added firmware detection - Rahul Chandra Feburary 9th 2023
# Added ability to load kernel modules in the initrd
# Added live mode to include all modules (fallback initramfs)
# Added depmod
# Fixed udev groups -- Rahul Chandra June 5th 2025
# Add all modules currently loaded

# Get Package

# Build

mkdir -p $PKG_DIR/usr/sbin

cp ../mkinitramfs /pkgs/mkinitramfs/usr/sbin/mkinitramfs

chmod 0755 $PKG_DIR/usr/sbin/mkinitramfs

mkdir -p $PKG_DIR/usr/share/mkinitramfs &&
cp ../init.in $PKG_DIR/usr/share/mkinitramfs/init.in

# Install
