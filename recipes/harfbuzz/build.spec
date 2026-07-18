---
name: harfbuzz
version: 14.1.0
src: https://github.com/harfbuzz/harfbuzz/releases/download/{version}/harfbuzz-{version}.tar.xz
depends: [glib, graphite2, cairo]
make_depends: [freetype2, cairo, git, glib, graphite2, icu, meson, ninja]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr        \
      --buildtype=release  \
      -Dgraphite2=enabled \
      -Dcpp_std=c++17   \
      ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
