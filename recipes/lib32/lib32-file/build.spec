---
name: lib32-file
version: 5.46
src: https://astron.com/pub/file/file-{version}.tar.gz
depends: [glibc, bzip2, xz, zlib]
---
<<<<<<< HEAD
=======
>>>>>>> parent of 413af360a (Update lib32-file to 5.47)
 
# Get Package

# Build

export CC="gcc -m32"
./configure --prefix=/usr    --libdir=/usr/lib32  --host=i686-pc-linux-gnu

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
