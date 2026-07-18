---
name: iptables
version: 1.8.12
src: https://www.netfilter.org/projects/iptables/files/iptables-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr      \
            --disable-nftables \
            --enable-libipq 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
