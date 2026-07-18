---
name: libnet
version: 1.3
src: https://github.com/libnet/libnet/releases/download/v{version}/libnet-{version}.tar.gz
depends: [glibc, bash]
make_depends: [doxygen, graphviz]
patches:
  - libnet-config.patch
---
# Get Package

# Build
echo "$PKG_VER" > VERSION
autoreconf -vfi
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
