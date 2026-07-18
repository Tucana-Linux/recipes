---
name: libunwind
version: 1.8.3
src: https://github.com/libunwind/libunwind/releases/download/v{version}/libunwind-{version}.tar.gz
---
# Get Package

# Build
sed -i '/func.s/s/s//' tests/Gtest-nomalloc.c

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
