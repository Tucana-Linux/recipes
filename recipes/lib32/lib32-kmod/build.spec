---
name: lib32-kmod
version: 32
src: https://www.kernel.org/pub/linux/utils/kernel/kmod/kmod-{version}.tar.xz
depends: [kmod, lib32-glibc, lib32-libgcc, lib32-zlib, lib32-xz]
make_depends: [bash, binutils, bison, coreutils, flex, gcc, gettext, glibc, gzip, make, openssl, pkgconf, sed, xz, zlib]
---
# Get Package

# Build
export CC="gcc -m32"
autoreconf -fi
./configure --prefix=/usr          \
            --sysconfdir=/etc      \
            --with-openssl         \
	    --disable-manpages \
            --with-xz              \
            --with-zstd            \
            --with-zlib \
	    --with-rootlibdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
