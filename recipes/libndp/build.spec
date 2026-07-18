---
name: libndp
version: 1.9
src: https://github.com/jpirko/libndp/archive/refs/tags/v{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build
autoreconf -fiv
./configure --prefix=/usr        \
            --sysconfdir=/etc    \
            --localstatedir=/var \
            --disable-static 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
