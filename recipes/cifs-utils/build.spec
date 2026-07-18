---
name: cifs-utils
version: 7.5
src: https://www.samba.org/ftp/linux-cifs/cifs-utils/cifs-utils-{version}.tar.bz2
depends: [mitkrb, samba, talloc, keyutils]
---
# Get Package

# Build
autoreconf -fi
./configure --prefix=/usr --sbindir=/usr/sbin

make 

# Install
sudo mkdir -p $PKG_DIR
sudo make DESTDIR=$PKG_DIR install
sudo make install
# Legacy program doesn't use $PREFIX/sbin for some reason
mv $PKG_DIR/sbin/* $PKG_DIR/usr/sbin/
rm -r $PKG_DIR/sbin
