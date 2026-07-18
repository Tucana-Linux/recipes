---
name: gnome-calculator
version: 50.0
src: https://download.gnome.org/sources/gnome-calculator/$(echo {version} | cut -c-2)/gnome-calculator-{version}.tar.xz
depends: [gtksourceview, itstool, libadwaita, libgee, libhandy, libsoup, vala, mpc]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

sudo
