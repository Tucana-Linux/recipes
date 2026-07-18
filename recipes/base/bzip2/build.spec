---
name: bzip2
version: 1.0.8
src: https://www.sourceware.org/pub/bzip2/bzip2-{version}.tar.gz
depends: [glibc]
make_depends: [bash, binutils, coreutils, diffutils, gcc, glibc, make, patch]
patches:
  - bzip2-$PKG_VER-install_docs-1.patch
---
# Get Package

# Build

sed -i 's@\(ln -s -f \)$(PREFIX)/bin/@\1@' Makefile
sed -i "s@(PREFIX)/man@(PREFIX)/share/man@g" Makefile
make -f Makefile-libbz2_so
make clean

make 

make 

# Install
sudo make PREFIX=$PKG_DIR/usr  install

mkdir -p $PKG_DIR/usr/bin
mkdir -p $PKG_DIR/usr/lib
cp -av libbz2.so.* $PKG_DIR/usr/lib
ln -sfv libbz2.so.$PKG_VER $PKG_DIR/usr/lib/libbz2.so

cp -v bzip2-shared $PKG_DIR/usr/bin/bzip2
for i in $PKG_DIR/usr/bin/{bzcat,bunzip2}; do
  ln -sfv bzip2 $i
done

cp -rpv $PKG_DIR/* /
