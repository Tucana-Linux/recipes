---
name: xz
version: 5.8.3
src: https://github.com/tukaani-project/xz/releases/download/v{version}/xz-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --docdir=/usr/share/doc/xz-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
