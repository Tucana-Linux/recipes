---
name: perl-net-ssleay
version: 1.96
src: https://cpan.metacpan.org/authors/id/C/CH/CHRISN/Net-SSLeay-{version}.tar.gz
depends: [openssl, perl]
make_depends: [bash, binutils, coreutils, expat, gcc, glibc, make, perl]
---
# Get Package

# Build

PERL_MM_USE_DEFAULT=1 perl Makefile.PL INSTALLDIRS=vendor

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
