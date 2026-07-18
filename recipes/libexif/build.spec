---
name: libexif
version: 0.6.25
src: https://github.com/libexif/libexif/releases/download/v{version}/libexif-{version}.tar.bz2
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --with-doc-dir=/usr/share/doc/libexif-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
