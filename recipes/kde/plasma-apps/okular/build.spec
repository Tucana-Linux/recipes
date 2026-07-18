---
name: okular
version: 25.04.2
src: https://download.kde.org/stable/release-service/{version}/src/okular-{version}.tar.xz
depends: [kf6, libkexiv2, libtiff, poppler]
---
# Get Package

# Build

mkdir build
cd build
SKIP_OPTIONAL='LibSpectre;CHM;LibZip;DjVuLibre;EPub;QMobipocket;Discount'

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DFORCE_NOT_REQUIRED_DEPENDENCIES="$SKIP_OPTIONAL" \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
