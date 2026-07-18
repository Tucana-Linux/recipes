---
name: gtk-doc
version: 1.35.1
src: https://download.gnome.org/sources/gtk-doc/1.35/gtk-doc-{version}.tar.xz
depends: [docbook-xml, docbook-xsl, glib, itstool, libxslt, pygments]
---
# Get Package

# Build

mkdir build2
cd build2

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
