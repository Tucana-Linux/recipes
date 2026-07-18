---
name: libssh2
version: 1.11.1
src: https://www.libssh2.org/download/libssh2-{version}.tar.gz
depends: [openssl, zlib]
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/libssh2-$PKG_VER-upstream_fix-1.patch
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
