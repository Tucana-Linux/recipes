---
name: sgml-common
version: 0.6.3
src: https://sourceware.org/ftp/docbook-tools/new-trials/SOURCES/sgml-common-{version}.tgz
depends: [glibc]
patches:
  - sgml-common-$PKG_VER-manpage-1.patch
---
# Get Package

# Build
autoreconf -i
./configure --prefix=/usr --sysconfdir=/etc

make 

# Install
sudo make docdir=/usr/share/doc DESTDIR=$PKG_DIR install
install-catalog --add $PKG_DIR/etc/sgml/sgml-ent.cat \
    $PKG_DIR/usr/share/sgml/sgml-iso-entities-8879.1986/catalog &&

install-catalog --add $PKG_DIR/etc/sgml/sgml-docbook.cat \
    $PKG_DIR/etc/sgml/sgml-ent.cat
