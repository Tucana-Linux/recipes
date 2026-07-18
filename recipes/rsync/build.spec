---
name: rsync
version: 3.4.1
src: https://www.samba.org/ftp/rsync/src/rsync-{version}.tar.gz
depends: [zstd, lz4, popt, acl, xxhash]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --without-included-zlib

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

sudo
