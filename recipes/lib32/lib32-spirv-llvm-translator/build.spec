---
name: lib32-spirv-llvm-translator
version: 21.1.3
src: https://github.com/KhronosGroup/SPIRV-LLVM-Translator/archive/v{version}/SPIRV-LLVM-Translator-{version}.tar.gz
depends: [lib32-libxml2, lib32-llvm, lib32-spirv-tools, spirv-llvm-translator]
---
# Get Package

# Build

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
mkdir build
cd build

cmake -D CMAKE_INSTALL_PREFIX=/usr               \
      -D CMAKE_BUILD_TYPE=Release                \
      -D BUILD_SHARED_LIBS=ON                    \
      -D CMAKE_SKIP_INSTALL_RPATH=ON             \
      -D LLVM_EXTERNAL_SPIRV_HEADERS_SOURCE=/usr \
      -D CMAKE_INSTALL_LIBDIR=lib32 \
      -G Ninja ..

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
