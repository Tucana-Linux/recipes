---
name: libstemmer
version: 3.0.1
src: https://github.com/snowballstem/snowball/archive/refs/tags/v{version}.tar.gz
patches:
  - snowball-sharedlib.patch
---
#NLFS

# Get Package

# Build

make 

# Install
mkdir -p $PKG_DIR/usr/{include,lib}
cp include/libstemmer.h $PKG_DIR/usr/include
cp libstemmer.so.0 $PKG_DIR/usr/lib/libstemmer.so.0.0.0
ln -sf libstemmer.so.0.0.0 $PKG_DIR/usr/lib/libstemmer.so.0
ln -sf libstemmer.so.0 $PKG_DIR/usr/lib/libstemmer.so
