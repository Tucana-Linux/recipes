---
name: tcl
version: 8.6.16
src: https://downloads.sourceforge.net/tcl/tcl{version}-src.tar.gz
depends: [glibc, zlib]
extra_src:
  - https://downloads.sourceforge.net/tcl/tcl$PKG_VER-html.tar.gz
---
#HOLD_TUCANA
#ARCH_PKG=tcl
#ARCH_VAR=pkgver
OTHER_VER=1.1.10
OTHER_VER2=4.3.2

# Get Package

# Build

tar -xf ../tcl$PKG_VER-html.tar.gz --strip-components=1
SRCDIR=$(pwd)
cd unix
./configure --prefix=/usr           \
            --mandir=/usr/share/man

make 

sed -e "s|$SRCDIR/unix|/usr/lib|" \
    -e "s|$SRCDIR|/usr/include|"  \
    -i tclConfig.sh

sed -e "s|$SRCDIR/unix/pkgs/tdbc$OTHER_VER|/usr/lib/tdbc$OTHER_VER|" \
    -e "s|$SRCDIR/pkgs/tdbc$OTHER_VER/generic|/usr/include|"    \
    -e "s|$SRCDIR/pkgs/tdbc$OTHER_VER/library|/usr/lib/tcl8.6|" \
    -e "s|$SRCDIR/pkgs/tdbc$OTHER_VER|/usr/include|"            \
    -i pkgs/tdbc$OTHER_VER/tdbcConfig.sh

sed -e "s|$SRCDIR/unix/pkgs/itcl$OTHER_VER2|/usr/lib/itcl$OTHER_VER2|" \
    -e "s|$SRCDIR/pkgs/itcl$OTHER_VER2/generic|/usr/include|"    \
    -e "s|$SRCDIR/pkgs/itcl$OTHER_VER2|/usr/include|"            \
    -i pkgs/itcl$OTHER_VER2/itclConfig.sh

unset SRCDIR

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

chmod -v u+w /pkgs/tcl/usr/lib/libtcl8.6.so
chmod -v u+w /usr/lib/libtcl8.6.so

make install-private-headers
make DESTDIR=$PKG_DIR install-private-headers
ln -sfv tclsh8.6 /usr/bin/tclsh
ln -sfv tclsh8.6 /pkgs/tcl/usr/bin/tclsh
mv /usr/share/man/man3/{Thread,Tcl_Thread}.3
mv /pkgs/tcl/usr/share/man/man3/{Thread,Tcl_Thread}.3
