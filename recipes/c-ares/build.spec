---
name: c-ares
version: 1.34.6
src: https://github.com/c-ares/c-ares/releases/download/v{version}/c-ares-{version}.tar.gz
depends: [glibc]
make_depends: [cmake]
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake  -DCMAKE_INSTALL_PREFIX=/usr ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
