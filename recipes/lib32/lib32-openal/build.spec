---
name: lib32-openal
version: 1.25.1
src: https://github.com/kcat/openal-soft/archive/refs/tags/{version}.tar.gz
depends: [lib32-libgcc, openal]
---
# Get Package

# Build

  export CC="gcc -m32 -mstackrealign"
  export CXX="g++ -m32 -mstackrealign"
  export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

  cmake -S . -B bld -G Ninja \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None \
    -DALSOFT_NO_CONFIG_UTIL=ON \
    -DCMAKE_INSTALL_LIBDIR=lib32
  cmake --build bld

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR cmake --install bld
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
