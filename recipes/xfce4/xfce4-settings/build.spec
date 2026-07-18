---
name: xfce4-settings
version: 4.21.1
src: https://archive.xfce.org/src/xfce/xfce4-settings/4.21/xfce4-settings-{version}.tar.xz
depends: [exo, garcon, gnome-icon-theme, libcanberra, libnotify, libxklavier, libinput, upower]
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
