---
name: tar
version: 1.35
src: https://gnu.mirror.constant.com/tar/tar-{version}.tar.xz
depends: [glibc, bzip2, gzip, xz, zstd, acl, attr]
---
# Get Package

# Build

# These scripts are expected to be run as root
FORCE_UNSAFE_CONFIGURE=1  \
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
make DESTDIR=/pkgs/tar -C doc install-html docdir=/usr/share/doc/tar-$PKG_VER
sudo make install
