---
name: libcairomm3
version: 1.14.5
src: https://www.cairographics.org/releases/cairomm-{version}.tar.xz
depends: [cairo, libsigc++2, boost]
---
# This is the OLDER version of libcairomm, see note in gtkmm4

#HOLD_TUCANA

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
