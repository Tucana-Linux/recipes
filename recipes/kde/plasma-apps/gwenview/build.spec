---
name: gwenview
version: 25.04.2
src: https://download.kde.org/stable/release-service/{version}/src/gwenview-{version}.tar.xz
depends: [kcolorpicker, phonon, kio-extras, exiv2, kimageannotator, kf6, lcms, libkdcraw]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
