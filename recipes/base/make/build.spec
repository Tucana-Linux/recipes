---
name: make
version: 4.4.1
src: https://gnu.mirror.constant.com/make/make-{version}.tar.gz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build

sed -e '/ifdef SIGPIPE/,+2 d' \
    -e '/undef  FATAL_SIG/i FATAL_SIG (SIGPIPE);' \
    -i src/main.c

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
