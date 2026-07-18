---
name: smartmontools
version: 7.5
src: https://downloads.sourceforge.net/smartmontools/smartmontools-{version}.tar.gz
---
#NLFS

# Get Package

# Build

./configure --prefix=/usr           \
            --sysconfdir=/etc       \
            --with-initscriptdir=no \
            --with-libsystemd=no    \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
