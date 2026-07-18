---
name: btrfs-progs
version: 6.17.1
src: https://www.kernel.org/pub/linux/kernel/people/kdave/btrfs-progs/btrfs-progs-v{version}.tar.xz
depends: [lzo]
make_depends: [lvm, python-sphinx, python-sphinx-rtd-theme]
---
# Get Package

# Build

./configure --prefix=/usr           \
            --disable-static        \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
