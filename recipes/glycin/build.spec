---
name: glycin
version: 2.1.1
src: https://download.gnome.org/sources/glycin/2.1/glycin-{version}.tar.xz
depends: [libheif, bubblewrap, cairo, gdk-pixbuf, glib, gtk4, libjxl, librsvg, libseccomp, libxml2, pango]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
