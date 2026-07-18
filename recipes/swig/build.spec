---
name: swig
version: 4.3.1
src: https://downloads.sourceforge.net/swig/swig-{version}.tar.gz
depends: [pcre2]
---
#HOLD_TUCANA

# Get Package

# Build

./configure --prefix=/usr                      \
            --without-javascript               \
            --without-maximum-compile-warnings 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
