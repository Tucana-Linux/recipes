---
name: libpng12
version: 1.2.59
src: https://sourceforge.net/projects/libpng/files/libpng-{version}.tar.xz
depends: [zlib]
extra_src:
  - "https://sourceforge.net/projects/libpng-apng/files/libpng12/$PKG_VER/libpng-$PKG_VER-apng.patch.gz"
---
#NLFS

# Get Package

# Build

gzip -cd ../libpng-$PKG_VER-apng.patch.gz | patch -p1

  libtoolize --force --copy
  aclocal
  autoconf
  automake --add-missing

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
rm -rf $PKG_DIR/usr/{bin,include/*.h,lib/{libpng.{a,so},pkgconfig},share}
