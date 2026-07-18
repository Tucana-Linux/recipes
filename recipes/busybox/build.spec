---
name: busybox
version: 1.37.0
src: https://busybox.net/downloads/busybox-{version}.tar.bz2
---
# Get Package

# Build

make defconfig

make 

# Install
sudo make CONFIG_PREFIX=/blfs/builds/$DIR/installed install
mkdir -p $PKG_DIR/usr/bin/
cp /blfs/builds/$DIR/installed/usr/bin/busybox $PKG_DIR/usr/bin
