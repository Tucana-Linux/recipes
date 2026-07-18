---
name: perl-xml-parser
version: 2.47
src: https://cpan.metacpan.org/authors/id/T/TO/TODDR/XML-Parser-{version}.tar.gz
depends: [perl, expat, glibc]
make_depends: [bash, binutils, coreutils, expat, gcc, glibc, make, perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
