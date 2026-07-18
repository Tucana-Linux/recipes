---
name: lib32-ncurses
version: 6.6
src: https://invisible-mirror.net/archives/ncurses/ncurses-{version}.tar.gz
depends: [ncurses, lib32-glibc, lib32-libgcc]
make_depends: [bash, binutils, coreutils, diffutils, gawk, gcc, glibc, grep, make, patch, sed]
---
# Get Package

# Build

export CC="gcc -m32" CXX="g++ -m32" 
./configure --prefix=/usr           \
            --mandir=/usr/share/man \
            --with-shared           \
            --without-debug         \
	    --without-ada \
            --without-normal        \
            --with-cxx-shared       \
            --enable-pc-files       \
            --enable-widec          \
            --with-pkg-config-libdir=/usr/lib/pkgconfig \
	    --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \
	    --with-pkg-config-libdir=/usr/lib32/pkgconfig \

make 

make DESTDIR=$PWD/dest install

# Install

make DESTDIR=$PWD/DESTDIR install
mkdir -p DESTDIR/usr/lib32/pkgconfig
for lib in ncurses form panel menu ; do
    rm -vf                    DESTDIR/usr/lib32/lib${lib}.so
    echo "INPUT(-l${lib}w)" > DESTDIR/usr/lib32/lib${lib}.so
    ln -svf ${lib}w.pc        DESTDIR/usr/lib32/pkgconfig/$lib.pc
done
rm -vf                     DESTDIR/usr/lib32/libcursesw.so
echo "INPUT(-lncursesw)" > DESTDIR/usr/lib32/libcursesw.so
ln -sfv libncurses.so      DESTDIR/usr/lib32/libcurses.so
cp -Rv DESTDIR/usr/lib32/* /usr/lib32
mkdir -p $PKG_DIR/usr/lib32
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
