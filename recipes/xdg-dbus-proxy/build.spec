---
name: xdg-dbus-proxy
version: 0.1.7
src: https://github.com/flatpak/xdg-dbus-proxy/releases/download/{version}/xdg-dbus-proxy-{version}.tar.xz
depends: [glib, dbus]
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
