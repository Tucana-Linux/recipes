---
name: flac
version: 1.5.0
src: https://github.com/xiph/flac/releases/download/{version}/flac-{version}.tar.xz
depends: [libogg]
make_depends: [doxygen]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
