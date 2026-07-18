---
name: lib32-zstd
version: 1.5.7
src: https://github.com/facebook/zstd/releases/download/v{version}/zstd-{version}.tar.gz
depends: [zstd, lib32-glibc]
patches:
  - https://www.linuxfromscratch.org/patches/lfs/development/zstd-1.5.2-upstream_fixes-1.patch
---
# Get Package

#wget https://www.linuxfromscratch.org/patches/lfs/development/zstd-1.5.2-upstream_fixes-1.patch

# Build

#patch -Np1 -i ../zstd-1.5.2-upstream_fixes-1.patch

CC="gcc -m32" make prefix=/usr 

# Install

mkdir -p $PKG_DIR/usr/lib32
make prefix=/usr DESTDIR=$PWD/DESTDIR  install
sed -e "/^libdir/s/lib$/lib32/" -i DESTDIR/usr/lib/pkgconfig/libzstd.pc
cp -Rv DESTDIR/usr/lib/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /

rm -v /usr/lib32/libzstd.a
rm -v /pkgs/lib32-zstd/usr/lib32/libzstd.a
