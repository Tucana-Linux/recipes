---
name: perl-archive-zip
version: 1.68
src: https://www.cpan.org/authors/id/P/PH/PHRED/Archive-Zip-{version}.tar.gz
depends: [unzip, perl]
---
# Get Package

# Build

perl Makefile.PL
make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
