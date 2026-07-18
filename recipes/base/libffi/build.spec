---
name: libffi
version: 3.5.2
src: https://github.com/libffi/libffi/releases/download/v{version}/libffi-{version}.tar.gz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gcc, glibc, make, sed]
---
# Get Package

# Build

# Core 2 Compatibility , you have a problem with this? Consider if your system is even capable of running Tucana then email tucana@projectmoon.ga with your situation
./configure --prefix=/usr          \
            --disable-static       \
            --with-gcc-arch=core2 \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
