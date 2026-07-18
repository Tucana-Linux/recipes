---
name: lib32-libelf
version: 0.192
src: https://sourceware.org/ftp/elfutils/{version}/elfutils-{version}.tar.bz2
depends: [lib32-bzip2, lib32-libgcc, lib32-xz, lib32-zlib, lib32-zstd, libelf]
---
# Get Package

# Build
export CC="gcc -m32"
./configure --prefix=/usr                \
            --disable-debuginfod         \
            --enable-libdebuginfod=dummy \
	    --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \

make 

# Install
make DESTDIR=$PWD/DESTDIR -C libelf install
mkdir -p $PKG_DIR/usr/lib32
install -vDm644 config/libelf.pc DESTDIR/usr/lib32/pkgconfig/libelf.pc
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /

cp -rpv $PKG_DIR/* /
