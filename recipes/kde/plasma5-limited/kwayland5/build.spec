---
name: kwayland5
version: 5.115
src: https://download.kde.org/stable/frameworks/{version}/kwayland-{version}.0.tar.xz
---
# Get Package

# Build

sed -i 's/typedef.*//g' src/server/drm_fourcc.h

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
