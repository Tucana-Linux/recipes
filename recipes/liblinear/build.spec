---
name: liblinear
version: 250
src: https://github.com/cjlin1/liblinear/archive/v{version}/liblinear-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

make lib

# Install
install -Dvm644 linear.h $PKG_DIR/usr/include &&
install -Dvm755 liblinear.so.6 $PKG_DIR/usr/lib &&
ln -sfv liblinear.so.6 /usr/lib/liblinear.so
