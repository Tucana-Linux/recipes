---
name: giflib
version: 5.2.2
src: https://sourceforge.net/projects/giflib/files/giflib-{version}.tar.gz
depends: [xmlto]
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/giflib-$PKG_VER-upstream_fixes-1.patch
---
# Get Package

# Build

cp pic/gifgrid.gif doc/giflib-logo.gif

make 

# Install
sudo make PREFIX=/usr DESTDIR=$PKG_DIR install
install -v -dm755 $PKG_DIR/usr/share/doc/$PACKAGE
cp -v -R doc/* $PKG_DIR/usr/share/doc/giflib-$PKG_VER

cp -rpv $PKG_DIR/* /
