---
name: libsoup
version: 2.74.3
src: https://download.gnome.org/sources/libsoup/2.74/libsoup-{version}.tar.xz
depends: [glib-networking, libpsl, libxml2, sqlite]
---
GNOME_MAJOR=43
GNOME_MINOR=0

#ARCH_PKG=libsoup
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr       \
      --buildtype=release \
      -Dvapi=enabled      \
      -Dgssapi=disabled   \
      -Dsysprof=disabled  \
      ..    

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
