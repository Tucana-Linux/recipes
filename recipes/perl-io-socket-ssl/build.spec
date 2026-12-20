---
name: perl-io-socket-ssl
version: 2.098
src: https://www.cpan.org/authors/id/S/SU/SULLR/IO-Socket-SSL-{version}.tar.gz
depends: [perl, perl-net-ssleay, URI]
make_depends: [bash, binutils, coreutils, expat, gcc, glibc, make, perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
