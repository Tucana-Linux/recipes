---
name: libblockdev
version: 3.4.0
src: https://github.com/storaged-project/libblockdev/releases/download/{version}/libblockdev-{version}.tar.gz
depends: [glib, cryptsetup, keyutils, smartmontools, volume-key, libatasmart, libbytesize, libnvme, lvm, parted]
make_depends: [gtk-doc, json-glib]
---
# Get Package

# Build

./configure --prefix=/usr      \
            --sysconfdir=/etc  \
            --with-python3     \
            --without-escrow   \
            --without-nvdimm   \
            --without-tools   

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
