---
name: inih
version: r62
src: https://github.com/benhoyt/inih/archive/{version}/inih-{version}.tar.gz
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
