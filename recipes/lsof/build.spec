---
name: lsof
version: 4.99.6
src: https://github.com/lsof-org/lsof/archive/refs/tags/{version}.tar.gz
make_depends: [groff]
---
# Get Package

# Build

autoreconf -fiv
./configure --prefix=/usr

make 

# Install
mkdir -p $PKG_DIR/usr/share/man/man8
mkdir -p $PKG_DIR/usr/bin
install -vD -m4755 -o root -g root lsof $PKG_DIR/usr/bin &&
