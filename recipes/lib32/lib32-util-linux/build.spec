---
name: lib32-util-linux
version: 2.41.3
src: https://www.kernel.org/pub/linux/utils/util-linux/v2.41/util-linux-{version}.tar.xz
depends: [util-linux, lib32-glibc]
make_depends: [bash, binutils, coreutils, diffutils, findutils, gawk, libgcc, gettext, glibc, grep, libcap, make, ncurses, sed, zlib]
---
# Get Package
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build
export PKG_CONFIG_PATH="/usr/lib32/pkgconfig"
./configure ADJTIME_PATH=/var/lib/hwclock/adjtime   \
            --bindir=/usr/bin    \
            --libdir=/usr/lib32    \
            --sbindir=/usr/sbin  \
            --disable-chfn-chsh  \
            --disable-login      \
            --disable-nologin    \
            --disable-su         \
            --disable-setpriv    \
	    --disable-liblastlog2 \
            --disable-runuser    \
            --disable-pylibmount \
            --disable-static     \
            --without-python \
	    --host=i686-pc-linux-gnu \

make lib{uuid,blkid,fdisk,mount,smartcols}.la 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR    install-usrlib_execLTLIBRARIES install-pkgconfigDATA
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
