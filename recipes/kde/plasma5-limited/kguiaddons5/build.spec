---
name: kguiaddons5
version: 5.115
src: https://download.kde.org/stable/frameworks/{version}/kguiaddons-{version}.0.tar.xz
depends: [qt5]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DBUILD_GEO_SCHEME_HANDLER=OFF     \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
