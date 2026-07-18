---
name: lib32-readline
version: 8.3
src: https://gnu.mirror.constant.com/readline/readline-{version}.tar.gz
depends: [glibc, ncurses]
---
# Get Package

# Build

sed -i '/MV.*old/d' Makefile.in
sed -i '/{OLDSUFF}/c:' support/shlib-install
export CC="gcc -m32"
./configure --prefix=/usr    \
            --disable-static \
            --with-curses    \
	    --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu

make SHLIB_LIBS="-lncursesw" 

# Install
mkdir -p $PKG_DIR/usr/lib32
sudo make SHLIB_LIBS="-lncursesw" DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
