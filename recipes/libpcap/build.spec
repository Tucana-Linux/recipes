---
name: libpcap
version: 1.10.6
src: https://www.tcpdump.org/release/libpcap-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
