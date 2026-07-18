---
name: abseil-cpp
version: 20260107.1
src: https://github.com/abseil/abseil-cpp/releases/download/{version}/abseil-cpp-{version}.tar.gz
make_depends: [cmake]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DABSL_PROPAGATE_CXX_STD=ON \
      -DBUILD_SHARED_LIBS=ON      \
      -GNinja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
