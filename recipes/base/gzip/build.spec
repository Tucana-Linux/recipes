---
name: gzip
version: 1.14
src: https://gnu.mirror.constant.com/gzip/gzip-{version}.tar.xz
depends: [bash, glibc]
make_depends: [bash, binutils, coreutils, gcc, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
