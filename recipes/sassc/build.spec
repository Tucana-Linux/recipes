---
name: sassc
version: 3.6.2
src: https://github.com/sass/sassc/archive/{version}/sassc-{version}.tar.gz
depends: [libsass]
---
# Get Package

# Build

autoreconf -fi
./configure --prefix=/usr 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
