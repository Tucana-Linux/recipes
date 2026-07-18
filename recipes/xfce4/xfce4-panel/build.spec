---
name: xfce4-panel
version: 4.21.1
src: https://archive.xfce.org/src/xfce/xfce4-panel/4.21/xfce4-panel-{version}.tar.xz
depends: [cairo, exo, garcon, libwnck, libxfce4ui, libxfce4windowing]
make_depends: [xfce4-dev-tools, intltool]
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
