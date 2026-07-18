---
name: lvm
version: 2.03.22
src: https://sourceware.org/ftp/lvm2/LVM2.{version}.tgz
depends: [libaio]
---
# Get Package

# Build

PATH+=:/usr/sbin                \
./configure --prefix=/usr       \
            --enable-cmdlib     \
            --enable-pkgconfig  \
            --enable-udev_sync 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
rm -fv $PKG_DIR/usr/lib/udev/rules.d/69-dm-lvm.rules
