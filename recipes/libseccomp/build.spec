---
name: libseccomp
version: 2.6.0
src: https://github.com/seccomp/libseccomp/releases/download/v{version}/libseccomp-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
