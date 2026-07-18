---
name: automake
version: 1.18.1
src: https://gnu.mirror.constant.com/automake/automake-{version}.tar.xz
depends: [bash, coreutils, grep, m4, sed, texinfo, automake]
---
# Get Package

# Build

./configure --prefix=/usr --docdir=/usr/share/doc/automake-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
