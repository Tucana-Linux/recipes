---
name: libtool
version: 2.5.4
src: https://gnu.mirror.constant.com/libtool/libtool-{version}.tar.xz
depends: [glibc, tar, bash]
make_depends: [bash, binutils, coreutils, diffutils, gawk, gcc, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
