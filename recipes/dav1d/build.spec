---
name: dav1d
version: 1.5.3
src: http://downloads.videolan.org/videolan/dav1d/{version}/dav1d-{version}.tar.xz
depends: [glibc]
make_depends: [doxygen, glibc, graphviz, meson, nasm, ninja, xxhash]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Denable_docs=true ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
