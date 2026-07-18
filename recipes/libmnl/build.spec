---
name: libmnl
version: 1.0.5
src: https://www.netfilter.org/projects/libmnl/files/libmnl-{version}.tar.bz2
depends: [glibc]
---
# Get Package

# Build

# hasn't been updated since 2022
autoreconf -fi
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
