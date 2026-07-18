---
name: localsearch
version: 3.11.0
src: https://download.gnome.org/sources/localsearch/3.11/localsearch-{version}.tar.xz
depends: [gpgmepp, gst-plugins-base, tinysparql, exempi, gexiv2, giflib, gst-plugins-good, icu, libexif, libgxps, poppler, dconf, totem-pl-parser, upower, taglib]
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dman=false ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
