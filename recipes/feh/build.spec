---
name: feh
version: 3.12.1
src: https://github.com/derf/feh/archive/refs/tags/{version}.tar.gz
depends: [xorg]
make_depends: [imlib2]
---
#NLFS

# Get Package

# Build

make PREFIX=/usr 

# Install
sudo make PREFIX=/usr DESTDIR=$PKG_DIR install
sudo make PREFIX=/usr install
