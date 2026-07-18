---
name: lib32-libpng12
version: 1.2.59
src: https://sourceforge.net/projects/libpng/files/libpng-{version}.tar.xz
depends: [lib32-zlib, libpng12]
extra_src:
  - "https://sourceforge.net/projects/libpng-apng/files/libpng12/$PKG_VER/libpng-$PKG_VER-apng.patch.gz"
---
# Get Package

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build

gzip -cd ../libpng-$PKG_VER-apng.patch.gz | patch -p1

./configure --prefix=/usr --disable-static --libdir=/usr/lib32

make 

# Install

make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/usr/lib32
# thanks arch... saved me a lot of time and line space
rm -rf $PKG_DIR/usr/{bin,include/*.h,lib32/{libpng.{a,so},pkgconfig},share}
rm -rf $PKG_DIR/usr/include
