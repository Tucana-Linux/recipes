---
name: cinnamon-settings-daemon
version: 6.2.0
src: https://github.com/linuxmint/cinnamon-settings-daemon/archive/{version}.tar.gz
depends: [cinnamon-desktop, colord, dbus-glib, libcanberra, cups, libgnomekbd, libgudev, libnotify, librsvg, libwacom, nss, polkit, pulseaudio, alsa-lib, upower]
---
# Get Package

# Build

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

rm -r *
