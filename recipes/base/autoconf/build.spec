---
name: autoconf
version: 2.73
src: https://gnu.mirror.constant.com/autoconf/autoconf-{version}.tar.xz
depends: [bash, coreutils, grep, m4, make, perl, sed, texinfo]
make_depends: [bash, coreutils, grep, m4, make, perl, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
