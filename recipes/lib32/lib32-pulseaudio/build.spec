---
name: lib32-pulseaudio
version: 17.0
src: https://www.freedesktop.org/software/pulseaudio/releases/pulseaudio-{version}.tar.xz
depends: [lib32-alsa-lib, lib32-dbus, lib32-xorg-libs, pulseaudio]
---
# Get Package

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr       \
      --buildtype=release \
      -Ddoxygen=false   \
      --libdir=/usr/lib32 \
      -Ddaemon=false \
      -Dman=false
      ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
