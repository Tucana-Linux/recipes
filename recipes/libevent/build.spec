---
name: libevent
version: 2.1.12
src: https://github.com/libevent/libevent/releases/download/release-{version}-stable/libevent-{version}-stable.tar.gz
---
# Get Package

# Build
sed -i 's/python/&3/' event_rpcgen.py

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
