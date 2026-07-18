---
name: gnome-backgrounds
version: 50.0
src: https://download.gnome.org/sources/gnome-backgrounds/$(echo {version} | cut -c-2)/gnome-backgrounds-{version}.tar.xz
depends: [libjxl, librsvg, webp-pixbuf-loader]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
