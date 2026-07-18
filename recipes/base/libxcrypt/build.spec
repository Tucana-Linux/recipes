---
name: libxcrypt
version: 4.5.2
src: https://github.com/besser82/libxcrypt/releases/download/v{version}/libxcrypt-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr                \
            --enable-hashes=strong,glibc \
            --enable-obsolete-api=no \
            --disable-static             \
            --disable-failure-tokens

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
