---
name: groff
version: 1.24.1
src: https://gnu.mirror.constant.com/groff/groff-{version}.tar.gz
depends: [glibc, libgcc, perl]
make_depends: [bash, binutils, bison, coreutils, gawk, gcc, glibc, grep, make, patch, sed, texinfo]
---
# Get Package

# Build
PAGE=letter ./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
