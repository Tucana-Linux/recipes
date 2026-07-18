---
name: iana-etc
version: 20260409
src: https://github.com/Mic92/iana-etc/releases/download/{version}/iana-etc-{version}.tar.gz
make_depends: [coreutils]
---
# Get Package

# Build

cp services protocols /etc

# Install
mkdir -p $PKG_DIR/etc
cp services protocols $PKG_DIR/etc
