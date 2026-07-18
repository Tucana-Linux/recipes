---
name: libedit
version: 20250104-3.1
src: https://thrysoee.dk/editline/libedit-{version}.tar.gz
depends: [glibc, ncurses]
---
#ARCH_PKG=libedit
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr

make V=1

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
