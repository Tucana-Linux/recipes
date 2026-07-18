---
name: nano
version: 9.0
src: https://www.nano-editor.org/dist/v9/nano-{version}.tar.xz
---
#ARCH_VAR=pkgver
#ARCH_PKG=nano

# Get Package

# Build

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --enable-utf8     \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
