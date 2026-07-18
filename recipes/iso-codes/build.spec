---
name: iso-codes
version: 4.19.0
src: https://ftp.debian.org/debian/pool/main/i/iso-codes/iso-codes_{version}.orig.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr
sed -i '/^LN_S/s/s/sfvn/' */Makefile

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
