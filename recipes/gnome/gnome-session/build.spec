---
name: gnome-session
version: 50.0
src: https://download.gnome.org/sources/gnome-session/{major}/gnome-session-{version}.tar.xz
depends: [xdg-desktop-portal-gnome, dbus-glib, gnome-desktop, json-glib, mesa, systemd, upower]
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. 

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

#rm -v $PKG_DIR/usr/share/xsessions/gnome.desktop
#rm -v $PKG_DIR/usr/share/wayland-sessions/gnome.desktop
