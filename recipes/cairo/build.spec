---
name: cairo
version: 1.18.4
src: https://www.cairographics.org/releases/cairo-{version}.tar.xz
depends: [pixman, libpng, fontconfig, glib, xorg-libs]
---
# Get Package

# Build
mkdir build
cd build
meson setup \
      --prefix=/usr \
      --buildtype=release \
      ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
