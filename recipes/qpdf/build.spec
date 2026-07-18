---
name: qpdf
version: 12.3.2
src: https://github.com/qpdf/qpdf/releases/download/v{version}/qpdf-{version}.tar.gz
depends: [libjpeg-turbo, gnutls, libtiff]
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DBUILD_STATIC_LIBS=OFF     \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
