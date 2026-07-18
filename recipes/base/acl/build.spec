---
name: acl
version: 2.3.2
src: https://download.savannah.gnu.org/releases/acl/acl-{version}.tar.xz
depends: [attr, glibc]
make_depends: [attr, bash, binutils, coreutils, gcc, gettext, grep, m4, make, perl, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr         \
            --disable-static      \
            --docdir=/usr/share/doc/acl-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
