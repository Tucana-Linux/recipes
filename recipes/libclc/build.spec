---
name: libclc
version: 21.1.8
src: https://github.com/llvm/llvm-project/releases/download/llvmorg-{version}/libclc-{version}.src.tar.xz
depends: [spirv-llvm-translator]
---
# Get Package

# Build

mkdir build
cd build

cmake -D CMAKE_INSTALL_PREFIX=/usr \
      -D CMAKE_BUILD_TYPE=Release  \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
