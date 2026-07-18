---
name: mlt
version: 7.32.0
src: https://github.com/mltframework/mlt/releases/download/v{version}/mlt-{version}.tar.gz
depends: [frei0r-plugins, qt6]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DMOD_QT=OFF                \
      -DMOD_QT6=ON                \
      -Wno-dev .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
