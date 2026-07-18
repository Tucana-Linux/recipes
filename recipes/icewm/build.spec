---
name: icewm
version: 4.0.0
src: https://github.com/ice-wm/icewm/archive/{version}/icewm-{version}.tar.gz
depends: [imlib2, xorg]
make_depends: [cmake]
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DCFGDIR=/etc               \
      -DENABLE_LTO=ON             \
      .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
