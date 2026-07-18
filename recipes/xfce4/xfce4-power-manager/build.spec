---
name: xfce4-power-manager
version: 4.21.1
src: https://archive.xfce.org/src/xfce/xfce4-power-manager/4.21/xfce4-power-manager-{version}.tar.xz
depends: [libnotify, upower, xfce4-panel, network-manager, polkit]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
