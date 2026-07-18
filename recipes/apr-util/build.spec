---
name: apr-util
version: 1.6.3
src: https://archive.apache.org/dist/apr/apr-util-{version}.tar.bz2
depends: [apr]
---
# Get Package

# Build

./configure --prefix=/usr       \
            --with-apr=/usr     \
            --with-gdbm=/usr    \
            --with-openssl=/usr \
            --with-crypto

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
