---
name: zstd
version: 1.5.7
src: https://github.com/facebook/zstd/releases/download/v{version}/zstd-{version}.tar.gz
depends: [lz4]
---
# Get Package

# Build

make prefix=/usr 

# Install
sudo make prefix=/usr DESTDIR=$PKG_DIR install
sudo make prefix=/usr install
rm -v /usr/lib/libzstd.a
rm -v /pkgs/zstd/usr/lib/libzstd.a
