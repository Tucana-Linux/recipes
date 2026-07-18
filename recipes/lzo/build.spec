---
name: lzo
version: 2.10
src: https://www.oberhumer.com/opensource/lzo/download/lzo-{version}.tar.gz
depends: [glibc, libgcc]
---
# Get Package

# Build

./configure --prefix=/usr                    \
            --enable-shared                  \
            --disable-static                 \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
