---
name: perl-xml-simple
version: 2.25
src: https://www.cpan.org/authors/id/G/GR/GRANTM/XML-Simple-{version}.tar.gz
depends: [perl-xml-parser]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
