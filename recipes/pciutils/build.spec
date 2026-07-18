---
name: pciutils
version: 3.15.0
src: https://www.kernel.org/pub/software/utils/pciutils/pciutils-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

sed -r '/INSTALL/{/PCI_IDS|update-pciids /d; s/update-pciids.8//}' \
    -i Makefile
make PREFIX=/usr                \
     SHAREDIR=/usr/share/hwdata \
     SHARED=yes

# Install
make PREFIX=/usr                \
     SHAREDIR=/usr/share/hwdata \
     SHARED=yes DESTDIR=$PKG_DIR                 \
     install install-lib        &&

chmod -v 755 /pkgs/pciutils/usr/lib/libpci.so

sudo
