---
name: eog
version: 50.1
src: https://download.gnome.org/sources/eog/{major}/eog-{version}.tar.xz
depends: [adwaita, exempi, gnome-desktop, itstool, libjpeg-turbo, libpeas, shared-mime-info, gobject-introspection, lcms, libexif, librsvg, gtk-doc, libportal, libheif]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

sudo
