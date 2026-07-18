---
name: libbsd
version: 0.12.2
src: https://libbsd.freedesktop.org/releases/libbsd-{version}.tar.xz
depends: [glibc, libmd]
make_depends: [git]
---
# Get Package

# Build
autoreconf -fi
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
rm $PKG_DIR/usr/lib/libbsd.a
