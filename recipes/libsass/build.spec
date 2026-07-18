---
name: libsass
version: 3.6.6
src: https://github.com/sass/libsass/archive/{version}/libsass-{version}.tar.gz
make_depends: [automake, gcc]
---
# Get Package

# Build

autoreconf -fi
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
