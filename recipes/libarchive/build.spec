---
name: libarchive
version: 3.8.6
src: https://github.com/libarchive/libarchive/releases/download/v{version}/libarchive-{version}.tar.xz
depends: [libxml2]
---
# Uncomment Glibc 2.36 below

# Get Package

# Build
# Glibc 2.36
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sed -i "s/iconv //" $PKG_DIR/usr/lib/pkgconfig/libarchive.pc
cp -rpv $PKG_DIR/* /
