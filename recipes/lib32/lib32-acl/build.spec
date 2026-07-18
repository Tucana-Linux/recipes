---
name: lib32-acl
version: 2.3.2
src: https://download.savannah.gnu.org/releases/acl/acl-{version}.tar.xz
depends: [lib32-attr, lib32-glibc]
make_depends: [attr, bash, binutils, coreutils, gcc, gettext, grep, m4, make, perl, sed, texinfo]
---
# Get Package

# Build

export CC="gcc -m32"
./configure --prefix=/usr         \
            --disable-static      \
            --docdir=/usr/share/doc/acl-2.3.1 \
	    --libdir=/usr/lib32 \
	    --libexecdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
