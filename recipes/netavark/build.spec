---
name: netavark
version: 1.17.2
src: https://github.com/containers/netavark/archive/refs/tags/v{version}.tar.gz
depends: [libgcc, aardvark-dns]
make_depends: [go-md2man, rustc, git, protobuf]
---
# Get Package

# Build

make PREFIX=/usr build 

# Install
make PREFIX=/usr DESTDIR=$PKG_DIR install

# Method 2 install
cp -rpv $PKG_DIR/* /
