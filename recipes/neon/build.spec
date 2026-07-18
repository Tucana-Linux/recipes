---
name: neon
version: 0.33.0
src: https://notroj.github.io/neon/neon-{version}.tar.gz
depends: [gnutls, nss]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --with-ssl       \
            --enable-shared  \
            --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
