---
name: bubblewrap
version: 0.11.1
src: https://github.com/containers/bubblewrap/releases/download/v{version}/bubblewrap-{version}.tar.xz
depends: [glibc, libcap]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
