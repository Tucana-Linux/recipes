---
name: libaio
version: 0.3.113
src: https://pagure.io/libaio/archive/libaio-{version}/libaio-{version}.tar.gz
---
#ARCH_PKG=libaio
#ARCH_VAR=pkgver

# Get Package

# Build

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
