---
name: lmdb
version: 0.9.31
src: https://github.com/LMDB/lmdb/archive/LMDB_{version}.tar.gz
---
# Get Package

# Build

cd libraries/liblmdb &&
make  -j36               &&
sed -i 's| liblmdb.a||' Makefile

# Install
sudo make prefix=/usr DESTDIR=$PKG_DIR install
