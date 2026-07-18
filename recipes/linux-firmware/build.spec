---
name: linux-firmware
version: 20260410
src: https://cdn.kernel.org/pub/linux/kernel/firmware/linux-firmware-{version}.tar.xz
depends: [linux-tucana]
make_depends: [rdfind]
---
# Get Package

# Build

# no building required

# Install
sudo make DESTDIR=$PKG_DIR FIRMWAREDIR=/usr/lib/firmware install-xz
