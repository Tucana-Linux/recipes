---
name: nasm
version: 3.01
src: https://www.nasm.us/pub/nasm/releasebuilds/{version}/nasm-{version}.tar.xz
---
#ARCH_PKG=nasm
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
