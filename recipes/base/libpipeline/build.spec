---
name: libpipeline
version: 1.5.8
src: https://download.savannah.gnu.org/releases/libpipeline/libpipeline-{version}.tar.gz
depends: [glibc]
make_depends: [bash, binutils, coreutils, diffutils, gawk, gcc, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
