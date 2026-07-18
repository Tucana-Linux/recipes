---
name: libsrtp
version: 2.8.0
src: https://github.com/cisco/libsrtp/archive/refs/tags/v{version}.tar.gz
depends: [nspr, nss]
make_depends: [doxygen]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
