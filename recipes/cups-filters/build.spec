---
name: cups-filters
version: 2.0.1
src: https://github.com/OpenPrinting/cups-filters/releases/download/{version}/cups-filters-{version}.tar.xz
depends: [libppd]
---
# Get Package

# Build

./configure --prefix=/usr                   \
            --disable-static                \
            --disable-avahi                 \
            --docdir=/usr/share/doc/cups-filters

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
