---
name: gdbm
version: 1.26
src: https://gnu.mirror.constant.com/gdbm/gdbm-{version}.tar.gz
depends: [bash, glibc, readline]
make_depends: [bash, binutils, coreutils, diffutils, gawk, gcc, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --enable-libgdbm-compat

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
