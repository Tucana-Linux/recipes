---
name: numactl
version: 2.0.19
src: https://github.com/numactl/numactl/releases/download/v{version}/numactl-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

autoreconf -fiv
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
