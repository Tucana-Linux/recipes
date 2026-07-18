---
name: gnome-shell
version: 50.0
src: https://download.gnome.org/sources/gnome-shell/{major}/gnome-shell-{version}.tar.xz
depends: [power-profiles-daemon, evolution-data-server, gjs, gnome-autoar, gnome-control-center, gtk4, mutter, sassc, startup-notification, systemd, desktop-file-utils, gnome-bluetooth, gst-plugins-base, network-manager, gcr-4]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dtests=false .. &&

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
