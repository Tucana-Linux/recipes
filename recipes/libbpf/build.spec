---
name: libbpf
version: 1.7.0
src: https://github.com/libbpf/libbpf/archive/refs/tags/v{version}.tar.gz
depends: [linux-api-headers, libelf, zlib, glibc]
---
# Get Package

# Build

make -C src 

# Install
sudo make -C src DESTDIR=$PKG_DIR LIBSUBDIR=lib install install_headers
