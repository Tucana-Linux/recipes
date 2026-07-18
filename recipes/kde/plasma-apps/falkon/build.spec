---
name: falkon
version: 25.04.2
src: https://download.kde.org/stable/release-service/{version}/src/falkon-{version}.tar.xz
depends: [qtwebengine, kf6, libaom]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DBUILD_TESTING=OFF \
      .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
