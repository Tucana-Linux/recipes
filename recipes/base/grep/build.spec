---
name: grep
version: 3.12
src: https://gnu.mirror.constant.com/grep/grep-{version}.tar.xz
depends: [pcre, glibc]
make_depends: [bash, binutils, coreutils, diffutils, gcc, gettext, glibc, grep, make, patch, sed, texinfo, pcre]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
