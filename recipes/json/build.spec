---
name: json
version: 4.11
src: https://www.cpan.org/authors/id/I/IS/ISHIGAKI/JSON-{version}.tar.gz
---
#ARCH_PKG=perl-json
#ARCH_VAR=pkgver

# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
