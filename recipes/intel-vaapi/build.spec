---
name: intel-vaapi
version: 2.4.1
src: https://github.com/intel/intel-vaapi-driver/releases/download/{version}/intel-vaapi-driver-{version}.tar.bz2
depends: [mesa, libdrm]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
