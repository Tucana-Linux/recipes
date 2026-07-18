---
name: libisoburn
version: 1.5.8
src: https://files.libburnia-project.org/releases/libisoburn-{version}.tar.gz
depends: [libburn, libisofs]
---
# Get Package

# Build

./configure --prefix=/usr              \
            --disable-static           \
            --enable-pkg-check-modules

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
