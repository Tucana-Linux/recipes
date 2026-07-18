---
name: xdg-desktop-portal-gnome
version: 50.0
src: https://download.gnome.org/sources/xdg-desktop-portal-gnome/{major}/xdg-desktop-portal-gnome-{version}.tar.xz
depends: [xdg-desktop-portal, xdg-desktop-portal-gtk, fontconfig, cairo, gdk-pixbuf, glib, gnome-desktop, gnome-keyring, gtk4, libadwaita, libX11, wayland]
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
