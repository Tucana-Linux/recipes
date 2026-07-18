---
name: gnome-settings-daemon
version: 50.0
src: https://download.gnome.org/sources/gnome-settings-daemon/{major}/gnome-settings-daemon-{version}.tar.xz
depends: [alsa-lib, colord, fontconfig, gcr-4, geoclue, geocode-glib, gnome-desktop, lcms, libcanberra, libgweather, libnotify, pulseaudio, libwacom, systemd, upower, cups, nss, wayland, network-manager, geocode-glib-2]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
