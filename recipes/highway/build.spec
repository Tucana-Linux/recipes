---
name: highway
version: 1.3.0
src: https://github.com/google/highway/archive/{version}/highway-{version}.tar.gz
make_depends: [cmake]
---
# Get Package

# Build

mkdir build
cd build

cmake -D CMAKE_INSTALL_PREFIX=/usr \
      -D CMAKE_BUILD_TYPE=Release  \
      -D BUILD_TESTING=OFF         \
      -D BUILD_SHARED_LIBS=ON      \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
