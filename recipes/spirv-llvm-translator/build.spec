---
name: spirv-llvm-translator
version: 21.1.3
src: https://github.com/KhronosGroup/SPIRV-LLVM-Translator/archive/v{version}/SPIRV-LLVM-Translator-{version}.tar.gz
depends: [libxml2, llvm, spirv-tools]
---
# Get Package

# Build

mkdir build
cd build

cmake -D CMAKE_INSTALL_PREFIX=/usr               \
      -D CMAKE_BUILD_TYPE=Release                \
      -D BUILD_SHARED_LIBS=ON                    \
      -D CMAKE_SKIP_INSTALL_RPATH=ON             \
      -D LLVM_EXTERNAL_SPIRV_HEADERS_SOURCE=/usr \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
