---
name: lib32-attr
version: 2.5.2
src: https://download.savannah.gnu.org/releases/attr/attr-{version}.tar.xz
depends: [attr, lib32-glibc, lib32-libgcc]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, m4, make, perl, sed, texinfo]
---
# Get Package

# Build
export CC="gcc -m32"
./configure --prefix=/usr     \
            --disable-static  \
            --sysconfdir=/etc \
            --docdir=/usr/share/doc/attr-2.5.1 \
	    --host=i686-pc-linux-gnu \
	    --libdir=/usr/lib32 \

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
