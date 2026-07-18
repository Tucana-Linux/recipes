---
name: perl-io-string
version: 1.08
src: https://www.cpan.org/authors/id/G/GA/GAAS/IO-String-{version}.tar.gz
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
