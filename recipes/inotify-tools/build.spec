---
name: inotify-tools
version: 4.25.9.0
src: https://github.com/inotify-tools/inotify-tools/archive/refs/tags/{version}.tar.gz
make_depends: [doxygen]
---
# Get Package

# Build

./autogen.sh
./configure --prefix=/usr --enable-fanotify

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
