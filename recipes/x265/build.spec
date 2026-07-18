---
name: x265
version: 4.1
src: https://bitbucket.org/multicoreware/x265_git/downloads/x265_{version}.tar.gz
---
# Get Package

# Build

mkdir bld &&
cd    bld &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DGIT_ARCHETYPE=1 ../source 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
