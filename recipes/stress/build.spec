---
name: stress
version: 1.0.7
src: https://github.com/resurrecting-open-source-projects/stress/releases/download/{version}/stress-{version}.tar.gz
---
# Get Package

# Build

autoreconf -fi
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
