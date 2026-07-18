---
name: protobuf-c
version: 1.5.2
src: https://github.com/protobuf-c/protobuf-c/releases/download/v{version}/protobuf-c-{version}.tar.gz
depends: [protobuf]
---
# Get Package

# Build

autoreconf -fi
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
