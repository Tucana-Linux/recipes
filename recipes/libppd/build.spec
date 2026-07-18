---
name: libppd
version: 2.1.1
src: https://github.com/OpenPrinting/libppd/releases/download/{version}/libppd-{version}.tar.xz
depends: [libcupsfilters]
---
# Get Package

# Build

./configure --prefix=/usr                   \
            --disable-static                \
            --with-cups-rundir=/run/cups    \
            --enable-ppdc-utils             \
            --docdir=/usr/share/doc/libppd

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
