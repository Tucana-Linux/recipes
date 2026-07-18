---
name: gpm
version: 1.20.7
src: https://anduin.linuxfromscratch.org/BLFS/gpm/gpm-{version}.tar.bz2
patches:
  - gpm-$PKG_VER-consolidated-1.patch
---
# Get Package

# Build

./autogen.sh                                     &&
./configure --prefix=/usr --sysconfdir=/etc      &&

make 

# Install
sudo make DESTDIR=$PKG_DIR install
rm -fv $PKG_DIR/usr/lib/libgpm.a                              &&
ln -sfv libgpm.so.2.1.0 $PKG_DIR/usr/lib/libgpm.so            &&
install -v -m644 conf/gpm-root.conf $PKG_DIR/etc              &&

sudo make install
