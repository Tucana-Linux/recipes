---
name: dosfstools
version: 4.2
src: https://github.com/dosfstools/dosfstools/releases/download/v{version}/dosfstools-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

./configure --prefix=/usr            \
            --enable-compat-symlinks \
            --mandir=/usr/share/man  \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
