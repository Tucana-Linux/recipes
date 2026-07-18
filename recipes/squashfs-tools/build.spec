---
name: squashfs-tools
version: 4.7.5
src: https://github.com/plougher/squashfs-tools/archive/refs/tags/{version}.tar.gz
depends: [lzo, lz4, zstd, xz, zlib, libgcc]
make_depends: [lzo, lz4, zstd, xz, zlib, libgcc]
---
# Get Package

# Build

cd squashfs-tools

make \
 GZIP_SUPPORT=1 \
 XZ_SUPPORT=1 \
 ZSTD_SUPPORT=1 \
 LZMA_XZ_SUPPORT=1 \
 XZ_SUPPORT=1 \
 LZ4_SUPPORT=1 \
 XATTR_SUPPORT=1 \
 

# Install
sudo make INSTALL_PREFIX=$PKG_DIR/usr install
sudo make install
