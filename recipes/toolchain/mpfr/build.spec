---
name: mpfr
version: 4.2.2
src: https://gnu.mirror.constant.com/mpfr/mpfr-{version}.tar.xz
---
# Get Package

# Build

./configure --prefix=/usr        \
            --disable-static     \
            --enable-thread-safe \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
