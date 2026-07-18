---
name: udisks
version: 2.11.1
src: https://github.com/storaged-project/udisks/releases/download/udisks-{version}/udisks-{version}.tar.bz2
depends: [libatasmart, lvm, libblockdev, libgudev, polkit, glib]
make_depends: [gtk-doc, libxslt]
---
# Get Package

# Build

./configure --prefix=/usr        \
            --sysconfdir=/etc    \
            --localstatedir=/var \
            --disable-static     \
            --enable-available-module

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
