---
name: attr
version: 2.5.2
src: https://download.savannah.gnu.org/releases/attr/attr-{version}.tar.xz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, m4, make, perl, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr     \
            --disable-static  \
            --sysconfdir=/etc \
            --docdir=/usr/share/doc/attr-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
