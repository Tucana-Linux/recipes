---
name: libsodium
version: 1.0.20
src: https://github.com/jedisct1/libsodium/releases/download/{version}-RELEASE/libsodium-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

autoreconf -fi
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
