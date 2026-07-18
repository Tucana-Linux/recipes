---
name: diffutils
version: 3.12
src: https://gnu.mirror.constant.com/diffutils/diffutils-{version}.tar.xz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gawk, gcc, gettext, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
