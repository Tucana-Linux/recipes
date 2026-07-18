---
name: kimageannotator
version: 0.7.2
src: https://github.com/ksnip/kImageAnnotator/archive/refs/tags/v{version}.tar.gz
depends: [kf6, kcolorpicker]
make_depends: [kf6, kcolorpicker]
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DBUILD_WITH_QT6=ON \
      -DBUILD_SHARED_LIBS=on \
      -Wno-dev .. &&

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
