---
name: slang
version: 2.3.3
src: https://www.jedsoft.org/releases/slang/slang-{version}.tar.bz2
depends: [libpng, pcre]
---
# Get Package

# Build

./configure --prefix=/usr \
            --sysconfdir=/etc \
            --with-readline=gnu

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
