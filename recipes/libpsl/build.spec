---
name: libpsl
version: 0.21.5
src: https://github.com/rockdaboot/libpsl/releases/download/{version}/libpsl-{version}.tar.gz
depends: [libidn2]
---
# Get Package

# Build
sed -i 's/env python/&3/' src/psl-make-dafsa    
./configure --prefix=/usr --disable-static PYTHON=python3 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
