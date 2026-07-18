---
name: libpeas
version: 1.38.1
src: https://download.gnome.org/sources/libpeas/1.38/libpeas-{version}.tar.xz
depends: [gobject-introspection, gtk3, pygobject3]
---
GNOME_MAJOR=43
GNOME_MINOR=0
#ARCH_PKG=libpeas
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release --wrap-mode=nofallback ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
