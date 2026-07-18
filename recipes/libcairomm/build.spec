---
name: libcairomm
version: 1.19.0
src: https://www.cairographics.org/releases/cairomm-{version}.tar.xz
depends: [cairo, libsigc++, boost]
---
# This is the newer version of libcairomm, see note in gtkmm4

# Get Package

# Build

mkdir bld
cd bld

meson setup ..            \
      --prefix=/usr       \
      --buildtype=release \
      -Dbuild-tests=true  \
      -Dboost-shared=true \
      -Dbuild-documentation=false \

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
