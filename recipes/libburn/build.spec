---
name: libburn
version: 1.5.8
src: https://files.libburnia-project.org/releases/libburn-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr              \
            --disable-static           \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
