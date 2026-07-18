---
name: URI
version: 5.34
src: https://www.cpan.org/authors/id/O/OA/OALDERS/URI-{version}.tar.gz
depends: [perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
