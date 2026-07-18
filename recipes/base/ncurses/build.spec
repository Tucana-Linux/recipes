---
name: ncurses
version: 6.6
src: https://invisible-mirror.net/archives/ncurses/ncurses-{version}.tar.gz
depends: [glibc]
make_depends: [bash, binutils, coreutils, diffutils, gawk, gcc, glibc, grep, make, patch, sed]
---
# Get Package

# Build

./configure --prefix=/usr           \
            --mandir=/usr/share/man \
            --with-shared           \
            --without-debug         \
            --without-normal        \
            --with-cxx-shared       \
            --enable-pc-files       \
            --enable-widec          \
            --with-pkg-config-libdir=/usr/lib/pkgconfig

make 

make DESTDIR=$PWD/dest install

# Install

cp -pv  dest/usr/lib/libncursesw.so.$PKG_VER /
mv -v /libncursesw.so.$PKG_VER /usr/lib
cp -av dest/* /

mkdir -p /pkgs/ncurses/usr/lib
install -vm755 dest/usr/lib/libncursesw.so.$PKG_VER /pkgs/ncurses/usr/lib
rm -v  dest/usr/lib/libncursesw.so.$PKG_VER
cp -av dest/* /pkgs/ncurses

for lib in ncurses form panel menu ; do
    rm -vf                    /usr/lib/lib${lib}.so
    echo "INPUT(-l${lib}w)" > /usr/lib/lib${lib}.so
    ln -sfv ${lib}w.pc        /usr/lib/pkgconfig/${lib}.pc
done

for lib in ncurses form panel menu ; do
    rm -vf                    /pkgs/ncurses/usr/lib/lib${lib}.so
    echo "INPUT(-l${lib}w)" > /pkgs/ncurses/usr/lib/lib${lib}.so
    ln -sfv ${lib}w.pc        /pkgs/ncurses/usr/lib/pkgconfig/${lib}.pc
done

rm -vf                     /usr/lib/libcursesw.so
echo "INPUT(-lncursesw)" > /usr/lib/libcursesw.so
ln -sfv libncurses.so      /usr/lib/libcurses.so

rm -vf                    /pkgs/ncurses/usr/lib/libcursesw.so
echo "INPUT(-lncursesw)" > /pkgs/ncurses/usr/lib/libcursesw.so
ln -sfv libncurses.so      /pkgs/ncurses/usr/lib/libcurses.so

mkdir -pv      /usr/share/doc/ncurses
cp -v -R doc/* /usr/share/doc/ncurses

mkdir -pv      /pkgs/ncurses/usr/share/doc/ncurses
cp -v -R doc/* /pkgs/ncurses/usr/share/doc/ncurses
