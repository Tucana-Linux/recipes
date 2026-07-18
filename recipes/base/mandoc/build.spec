---
name: mandoc
version: 1.14.6
src: https://mandoc.bsd.lv/snapshots/mandoc-{version}.tar.gz
depends: [zlib]
---
# Get Package

# Build

./configure 

make mandoc 

# Install
install -vDm755 mandoc   /pkgs/mandoc/usr/bin
install -vDm644 mandoc.1 /pkgs/mandoc/usr/share/man/man1
