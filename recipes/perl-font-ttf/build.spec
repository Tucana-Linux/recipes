---
name: perl-font-ttf
version: 1.06
src: https://www.cpan.org/modules/by-module/Font/Font-TTF-{version}.tar.gz
depends: [perl-io-string]
make_depends: [bash, binutils, coreutils, expat, gcc, glibc, make, perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
