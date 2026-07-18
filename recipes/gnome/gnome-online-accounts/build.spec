---
name: gnome-online-accounts
version: 3.58.1
src: https://download.gnome.org/sources/gnome-online-accounts/3.58/gnome-online-accounts-{version}.tar.xz
depends: [gcr-4, json-glib, rest, vala, webkitgtk, webkitgtk4.1, webkitgtk5.0, gobject-introspection]
make_depends: [epiphany]
---
# Get Package

# Build

# sometimes svg doesn't get registered properly
dot -c

mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
