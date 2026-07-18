---
name: perl-parse-yapp
version: 1.21
src: https://www.cpan.org/authors/id/W/WB/WBRASWELL/Parse-Yapp-{version}.tar.gz
depends: [perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
