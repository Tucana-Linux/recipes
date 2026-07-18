---
name: fontconfig
version: 2.17.1
src: https://gitlab.freedesktop.org/fontconfig/fontconfig/-/archive/{version}/fontconfig-{version}.tar.gz
depends: [freetype2]
---
# Get Package

# Build
autoreconf -i
./configure --prefix=/usr        \
	    --sysconfdir=/etc    \
	    --localstatedir=/var \
	    -disable-docs       \

make 

# Install
sudo make DESTDIR=$PKG_DIR install

install -v -dm755 \
$PKG_DIR/usr/share/{man/man{1,3,5},doc/fontconfig/fontconfig-devel} &&
install -v -m644 fc-*/*.1         $PKG_DIR/usr/share/man/man1 &&
install -v -m644 doc/*.3          $PKG_DIR/usr/share/man/man3 &&
install -v -m644 doc/fonts-conf.5 $PKG_DIR/usr/share/man/man5 &&
install -v -m644 doc/fontconfig-devel/* \
  $PKG_DIR/usr/share/doc/fontconfig/fontconfig-devel &&
install -v -m644 doc/*.{pdf,sgml,txt,html} \
  $PKG_DIR/usr/share/doc/fontconfig

sudo make install
