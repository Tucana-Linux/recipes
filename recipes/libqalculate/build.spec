---
name: libqalculate
version: 5.10.0
src: https://github.com/Qalculate/libqalculate/releases/download/v{version}/libqalculate-{version}.tar.gz
depends: [icu, curl]
make_depends: [icu, curl, intltool, libxml2]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
