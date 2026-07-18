---
name: libpciaccess
version: 0.19
src: https://www.x.org/pub/individual/lib/libpciaccess-{version}.tar.xz
depends: [zlib]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
DESTDIR=$PKG_DIR ninja install
