---
name: gawk
version: 5.4.0
src: https://gnu.mirror.constant.com/gawk/gawk-{version}.tar.xz
depends: [bash, glibc, mpfr]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, gmp, grep, make, mpfr, patch, readline, sed, texinfo]
---
# Get Package

# Build

sed -i 's/extras//' Makefile.in
sed -i -i '241i UPREF(m);' interpret.h
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
