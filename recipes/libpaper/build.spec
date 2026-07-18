---
name: libpaper
version: 2.2.7
src: https://github.com/rrthomas/libpaper/releases/download/v{version}/libpaper-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr        \
            --sysconfdir=/etc    \
            --disable-static     \
            --docdir=/usr/share/doc/libpaper

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
