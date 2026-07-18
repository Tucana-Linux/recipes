---
name: xxhash
version: 0.8.3
src: https://github.com/Cyan4973/xxHash/archive/refs/tags/v{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

make

# Install
sudo make DESTDIR=$PKG_DIR prefix=/usr install
sudo make prefix=/usr install
