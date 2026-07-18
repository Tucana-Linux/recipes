---
name: libpng
version: 1.6.57
src: https://downloads.sourceforge.net/libpng/libpng-{version}.tar.xz
depends: [zlib]
extra_src:
  - https://downloads.sourceforge.net/sourceforge/libpng-apng/libpng-$PKG_VER-apng.patch.gz
---
#ARCH_PKG=libpng
#ARCH_VAR=pkgver

# Get Package

# Build

gzip -cd ../libpng-$PKG_VER-apng.patch.gz | patch -p1

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
