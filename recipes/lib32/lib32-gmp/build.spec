---
name: lib32-gmp
version: 6.2.1
src: https://gnu.mirror.constant.com/gmp/gmp-{version}.tar.xz
depends: [lib32-glibc, gmp, lib32-libgcc]
---
# Get Package

# Build
export ABI="32" 
cp -v configfsf.guess config.guess
cp -v configfsf.sub   config.sub

./configure --prefix=/usr    \
            --enable-cxx     \
            --disable-static \
	    --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \
	    --includedir=/usr/include/m32/gmp
sed -i 's/$(exec_prefix)\/include/$\(includedir\)/' Makefile
make 

# Install

mkdir -p $PKG_DIR/usr/lib32
mkdir -p $PKG_DIR/usr/include/m32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/include/m32/* /usr/include/m32/
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
