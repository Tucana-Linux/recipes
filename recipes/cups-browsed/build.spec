---
name: cups-browsed
version: 2.1.1
src: https://github.com/OpenPrinting/cups-browsed/releases/download/{version}/cups-browsed-{version}.tar.xz
depends: [avahi, libppd, openldap-client]
make_depends: [cups]
---
# Get Package

# Build

./configure --prefix=/usr                   \
            --with-cups-rundir=/run/cups    \
            --without-rcdir                 \
            --disable-static                \
            --docdir=/usr/share/doc/cups-browsed

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
