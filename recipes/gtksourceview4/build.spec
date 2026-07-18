---
name: gtksourceview4
version: 4.8.4
src: https://download.gnome.org/sources/gtksourceview/4.8/gtksourceview-{version}.tar.xz
depends: [gtk3, libxml2]
---
#ARCH_PKG=gtksourceview4
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
