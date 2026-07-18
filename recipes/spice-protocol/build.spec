---
name: spice-protocol
version: 0.14.5
src: https://www.spice-space.org/download/releases/spice-protocol-{version}.tar.xz
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
