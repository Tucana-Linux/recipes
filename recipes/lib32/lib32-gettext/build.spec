---
name: lib32-gettext
version: 1.0
src: https://gnu.mirror.constant.com/gettext/gettext-{version}.tar.xz
depends: [gettext, lib32-glibc, lib32-libgcc]
make_depends: [bash, binutils, coreutils, gawk, gcc, lib32-glibc, glibc, grep, make, ncurses, sed, texinfo]
---
# Get Package

# Build
export CC="gcc -m32"
export CXX="g++ -m32"
export PKG_CONFIG_PATH="/usr/lib32/pkgconfig"

./configure --prefix=/usr    \
            --disable-static \
	    --libdir=/usr/lib32 \

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /

chmod -v 0755 $PKG_DIR/usr/lib32/preloadable_libintl.so

cp -rpv $PKG_DIR/* /
