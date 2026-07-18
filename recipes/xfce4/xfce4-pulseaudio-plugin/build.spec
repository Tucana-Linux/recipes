---
name: xfce4-pulseaudio-plugin
version: 0.5.1
src: https://archive.xfce.org/src/panel-plugins/xfce4-pulseaudio-plugin/0.5/xfce4-pulseaudio-plugin-{version}.tar.xz
depends: [dbus-glib, libnotify, pulseaudio, xfce4-panel, pavucontrol]
---
# Get Package

# Build

mkdir build
cd build
meson setup --prefix=/usr --buildtype=release .. 

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
