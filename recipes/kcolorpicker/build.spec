---
name: kcolorpicker
version: 0.3.1
src: https://github.com/ksnip/kColorPicker/archive/refs/tags/v{version}/kColorPicker-{version}.tar.gz
depends: [kf6]
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DBUILD_SHARED_LIBS=ON \
      -DBUILD_WITH_QT6=ON \
      -Wno-dev .. &&

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
