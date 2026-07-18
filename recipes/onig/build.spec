---
name: onig
version: 6.9.10
src: https://github.com/kkos/oniguruma/releases/download/v{version}/onig-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr --enable-posix-api

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
