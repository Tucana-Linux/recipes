---
name: xfce4-session
version: 4.21.1
src: https://archive.xfce.org/src/xfce/xfce4-session/4.21/xfce4-session-{version}.tar.xz
depends: [wayland, libxcvt, libxfce4windowing, libwnck, libxfce4ui, desktop-file-utils, polkit-gnome, shared-mime-info]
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

sudo
