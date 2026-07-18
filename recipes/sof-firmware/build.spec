---
name: sof-firmware
version: 2025.12.2
src: https://github.com/thesofproject/sof-bin/releases/download/v{version}/sof-bin-{version}.tar.gz
make_depends: [coreutils, util-linux]
---
# Get Package

# Build

# Install
mkdir -p $PKG_DIR/usr/lib/firmware/intel
cp -a sof* $PKG_DIR/usr/lib/firmware/intel
