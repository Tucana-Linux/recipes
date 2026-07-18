---
name: pango
version: 1.57.1
src: https://download.gnome.org/sources/pango/1.57/pango-{version}.tar.xz
depends: [fontconfig, freetype2, fribidi, glib]
---
#ARCH_PKG=pango
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release --wrap-mode=nofallback -Dintrospection=enabled .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
