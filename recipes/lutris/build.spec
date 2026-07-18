---
name: lutris
version: 0.5.22
src: https://github.com/lutris/lutris/archive/refs/tags/v{version}/lutris-{version}.tar.gz
depends: [cabextract, curl, gdk-pixbuf, glib, gnome-desktop, gobject-introspection, gtk3, hicolor-icons, mesa-utils, p7zip, pango, psmisc, python-lxml, pygobject3, python-pillow, dbus-python, python-urllib3, pyyaml, webkitgtk4.1]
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
