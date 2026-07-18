---
name: linux-api-headers
version: 7.1.0
src: https://www.kernel.org/pub/linux/kernel/v6.x/linux-{version}.tar.xz
---
# Get Package

# Build

make  headers 
find usr/include -type f ! -name '*.h' -delete

# Install
cp -rv usr/include /usr
mkdir -p $PKG_DIR/usr
cp -rv usr/include $PKG_DIR/usr
