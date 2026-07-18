---
name: check
version: 0.15.2
src: https://github.com/libcheck/check/releases/download/{version}/check-{version}.tar.gz
depends: [gawk, bash]
make_depends: [gawk, gcc, grep, make, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make  docdir=/usr/share/doc/check-$PKG_VER  DESTDIR=$PKG_DIR install
sudo make  docdir=/usr/share/doc/check-$PKG_VER  install
