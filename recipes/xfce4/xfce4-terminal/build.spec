---
name: xfce4-terminal
version: 1.1.5
src: https://archive.xfce.org/src/apps/xfce4-terminal/1.1/xfce4-terminal-{version}.tar.xz
depends: [libxfce4ui, vte]
make_depends: [intltool]
---
# Get Package

# Build

mkdir build
cd build
meson setup --prefix=/usr ..
ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
