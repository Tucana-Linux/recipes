---
name: socat
version: 1.8.1.1
src: http://www.dest-unreach.org/socat/download/socat-{version}.tar.gz
depends: [glibc, readline, openssl]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
