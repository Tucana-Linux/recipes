---
name: psmisc
version: 23.7
src: https://sourceforge.net/projects/psmisc/files/psmisc/psmisc-{version}.tar.xz
depends: [glibc, ncurses]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, libffi, make, ncurses, sed]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
