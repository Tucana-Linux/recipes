---
name: libmng
version: 2.0.3
src: https://downloads.sourceforge.net/libmng/libmng-{version}.tar.xz
depends: [lcms, libjpeg-turbo]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
install -v -m755 -d        $PKG_DIR/usr/share/doc/libmng &&
install -v -m644 doc/*.txt $PKG_DIR/usr/share/doc/libmng
sudo make install
