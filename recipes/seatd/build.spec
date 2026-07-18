---
name: seatd
version: 0.9.3
src: https://git.sr.ht/~kennylevinsen/seatd/archive/{version}.tar.gz
---
#ARCH_PKG=seatd
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr \
   --buildtype=plain \
   -Dexamples="disabled" \
   -Dserver="enabled" \
   -Dlibseat-logind="systemd"  ..

ninja 

# Install
sudo DESTDIR=$PKG_DIR  ninja install
sudo ninja install
