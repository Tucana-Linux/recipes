---
name: lib32-glibc
version: 2.42
src: https://gnu.mirror.constant.com/glibc/glibc-{version}.tar.xz
depends: [linux-api-headers, gcc, lib32-libgcc]
patches:
  - https://www.linuxfromscratch.org/patches/lfs/development/glibc-$PKG_VER-fhs-1.patch
---
# Get Package

# Build
mkdir -v build
cd       build

# Lib32
