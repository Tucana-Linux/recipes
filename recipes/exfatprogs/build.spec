---
name: exfatprogs
version: 1.3.2
src: https://github.com/exfatprogs/exfatprogs/releases/download/{version}/exfatprogs-{version}.tar.gz
depends: [glibc]
---
#NLFS

# Get Package

# Build

./configure --prefix=/usr --sbindir=/usr/sbin

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
