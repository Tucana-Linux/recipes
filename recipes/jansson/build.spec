---
name: jansson
version: 2.15.0
src: https://github.com/akheron/jansson/releases/download/v{version}/jansson-{version}.tar.bz2
---
# Get Package

# Build

sed -e "/DT/s;| sort;| sed 's/@@libjansson.*//' &;" \
    -i test/suites/api/check-exports
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
