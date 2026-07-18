---
name: perl-json
version: 4.10
src: https://www.cpan.org/modules/by-module/JSON/JSON-{version}.tar.gz
depends: [perl]
make_depends: [bash, binutils, coreutils, expat, gcc, glibc, make, perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
