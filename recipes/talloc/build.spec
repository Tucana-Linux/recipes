---
name: talloc
version: 2.4.4
src: https://www.samba.org/ftp/talloc/talloc-{version}.tar.gz
depends: [libbsd]
make_depends: [libbsd]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
