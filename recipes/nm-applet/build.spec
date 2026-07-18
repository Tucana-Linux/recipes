---
name: nm-applet
version: 1.36.0
src: https://download.gnome.org/sources/network-manager-applet/1.36/network-manager-applet-{version}.tar.xz
depends: [jansson, gtk4, libayatana-appindicator]
make_depends: [jansson, gtk4, libayatana-appindicator]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Dselinux=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
