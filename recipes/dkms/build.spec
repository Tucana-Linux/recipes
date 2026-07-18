---
name: dkms
version: 3.1.8
src: https://github.com/dell/dkms/archive/refs/tags/v{version}.tar.gz
---
# Get Package

# Install
make \
  DESTDIR="$PKG_DIR" \
  SBIN=/usr/bin \
  KCONF=/../trash \
  LIBDIR=/../trash \
  MODDIR=/usr/lib/modules \
install
