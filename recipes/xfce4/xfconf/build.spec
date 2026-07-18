---
name: xfconf
version: 4.21.2
src: https://archive.xfce.org/src/xfce/xfconf/4.21/xfconf-{version}.tar.xz
depends: [libxfce4util]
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
