---
name: garcon
version: 4.21.0
src: https://archive.xfce.org/src/xfce/garcon/4.21/garcon-{version}.tar.xz
depends: [libxfce4ui, gtk3]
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
