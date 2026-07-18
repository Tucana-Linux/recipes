---
name: ocl-icd
version: 2.3.4
src: https://github.com/OCL-dev/ocl-icd/archive/refs/tags/v{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build
CFLAGS+=' -fcommon' 
autoreconf -fi
./configure --prefix=/usr 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
