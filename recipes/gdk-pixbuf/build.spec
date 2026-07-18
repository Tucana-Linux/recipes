---
name: gdk-pixbuf
version: 2.44.6
src: https://download.gnome.org/sources/gdk-pixbuf/2.44/gdk-pixbuf-{version}.tar.xz
depends: [glycin, glib, libjpeg-turbo, libpng, shared-mime-info, librsvg, libtiff, gobject-introspection]
make_depends: [glycin, python-docutils, gtk-doc]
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

sudo
