---
name: libnsl
version: 2.0.1
src: https://github.com/thkukuk/libnsl/releases/download/v{version}/libnsl-{version}.tar.xz
depends: [libtirpc]
---
# Get Package

# Build

./configure --sysconfdir=/etc --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
