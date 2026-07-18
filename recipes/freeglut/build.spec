---
name: freeglut
version: 3.8.0
src: https://github.com/FreeGLUTProject/freeglut/releases/download/v{version}/freeglut-{version}.tar.gz
depends: [xorg-libs]
---
# Get Package

# Build
mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib ..

make 

# Install
make DESTDIR=$PKG_DIR install
make install
