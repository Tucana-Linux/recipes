---
name: gperf
version: 3.3
src: https://gnu.mirror.constant.com/gperf/gperf-{version}.tar.gz
depends: [gcc, glibc]
make_depends: [bash, binutils, coreutils, gcc, glibc, make]
---
# Get Package

# Build

./configure --prefix=/usr --docdir=/usr/share/doc/gperf-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
