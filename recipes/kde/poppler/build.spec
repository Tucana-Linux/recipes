---
name: poppler
version: 25.09.0
src: https://poppler.freedesktop.org/poppler-{version}.tar.xz
depends: [glib, gpgmepp, fontconfig, boost, cairo, lcms, libjpeg-turbo, libpng, nss, openjpeg, gdk-pixbuf, libtiff, curl]
extra_src:
  - https://poppler.freedesktop.org/poppler-data-0.4.12.tar.gz
---
# Get Package

# Build

mkdir build
cd build
cmake  -DCMAKE_BUILD_TYPE=Release   \
       -DCMAKE_INSTALL_PREFIX=/usr  \
       -DTESTDATADIR=$PWD/testfiles \
       -DENABLE_UNSTABLE_API_ABI_HEADERS=ON \
       ..   

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

tar -xf ../../poppler-data-0.4.12.tar.gz &&
cd poppler-data-0.4.12
make prefix=/usr install
make prefix=/usr DESTDIR=$PKG_DIR install
