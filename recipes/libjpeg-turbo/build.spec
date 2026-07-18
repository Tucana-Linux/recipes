---
name: libjpeg-turbo
version: 3.1.4.1
src: https://github.com/libjpeg-turbo/libjpeg-turbo/releases/download/{version}/libjpeg-turbo-{version}.tar.gz
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=RELEASE  \
      -DENABLE_STATIC=FALSE       \
      -DCMAKE_INSTALL_DEFAULT_LIBDIR=lib  \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
