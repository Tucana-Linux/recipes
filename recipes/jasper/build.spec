---
name: jasper
version: 4.2.9
src: https://github.com/jasper-software/jasper/archive/version-{version}/jasper-{version}.tar.gz
depends: [libjpeg-turbo, freeglut]
---
# Get Package

# Build

mkdir BUILD &&
cd    BUILD &&

cmake -DCMAKE_INSTALL_PREFIX=/usr    \
      -DCMAKE_BUILD_TYPE=Release     \
      -DCMAKE_SKIP_INSTALL_RPATH=YES \
      -DJAS_ENABLE_DOC=NO            \
      -DALLOW_IN_SOURCE_BUILD=YES    \
      -DCMAKE_INSTALL_DOCDIR=/usr/share/doc/jasper \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
