---
name: lm-sensors
version: 3-6-0
src: https://github.com/lm-sensors/lm-sensors/archive/V{version}/lm-sensors-{version}.tar.gz
depends: [which]
---
# Get Package

# Build

make PREFIX=/usr        \
     BUILD_STATIC_LIB=0 \
     MANDIR=/usr/share/man 

# Install
sudo make PREFIX=$PKG_DIR/usr        \
     BUILD_STATIC_LIB=0 \
     MANDIR=/usr/share/man \
     install
