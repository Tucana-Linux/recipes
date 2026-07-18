---
name: libnftnl
version: 1.3.1
src: https://www.netfilter.org/projects/libnftnl/files/libnftnl-{version}.tar.xz
depends: [libmnl]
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
