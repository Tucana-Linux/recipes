---
name: libcdio
version: 2.1.0
src: https://gnu.mirror.constant.com/libcdio/libcdio-{version}.tar.bz2
extra_src:
  - https://gnu.mirror.constant.com/libcdio/libcdio-paranoia-10.2+2.0.1.tar.bz2
---
# Get Package

# Build
./configure --prefix=/usr --disable-static
make 

tar -xf ../libcdio-paranoia-10.2+2.0.1.tar.bz2 &&
cd libcdio-paranoia-10.2+2.0.1 &&

./configure --prefix=/usr --disable-static 

make 

# Install
cd ../

sudo make DESTDIR=$PKG_DIR install
sudo make install
pwd
cd "libcdio-paranoia-10.2+2.0.1"
make DESTDIR=$PKG_DIR install
