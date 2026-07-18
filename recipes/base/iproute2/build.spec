---
name: iproute2
version: 6.19.0
src: https://www.kernel.org/pub/linux/utils/net/iproute2/iproute2-{version}.tar.xz
depends: [bash, coreutils, glibc, libcap, libelf, zlib]
make_depends: [bash, bison, coreutils, flex, gcc, glibc, make, libcap, libelf, linux-api-headers, zlib]
---
# Get Package

# Build

make NETNS_RUN_DIR=/run/netns 

# Install
sudo make SBINDIR=/usr/sbin  DESTDIR=$PKG_DIR install
sudo make SBINDIR=/usr/sbin  install
