---
name: protobuf
version: 34.1
src: https://github.com/protocolbuffers/protobuf/releases/download/v{version}/protobuf-{version}.tar.gz
depends: [abseil-cpp]
make_depends: [cmake]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr      \
      -DCMAKE_BUILD_TYPE=Release       \
      -DCMAKE_SKIP_INSTALL_RPATH=ON    \
      -Dprotobuf_BUILD_TESTS=OFF       \
      -Dprotobuf_BUILD_SHARED_LIBS=ON  \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
