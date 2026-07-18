---
name: perl-file-fcntllock
version: 0.22
src: https://www.cpan.org/authors/id/J/JT/JTT/File-FcntlLock-{version}.tar.gz
depends: [perl]
---
# Get Package

# Build

perl Makefile.PL

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
