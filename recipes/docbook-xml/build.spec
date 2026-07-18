---
name: docbook-xml
version: 4.5
src: https://www.docbook.org/xml/{version}/docbook-xml-{version}.zip
depends: [libxml2]
make_depends: [unzip]
---
#HOLD_TUCANA

# Get Package

mkdir -p docbook-xml
cd $PACKAGE
unzip ../$TAR

# Build
mkdir -p $PKG_DIR
install -v -d -m755 $PKG_DIR/usr/share/xml/docbook/xml-dtd-$PKG_VER &&
install -v -d -m755 $PKG_DIR/etc/xml
cp -v -af --no-preserve=ownership docbook.cat *.dtd ent/ *.mod \
    $PKG_DIR/usr/share/xml/docbook/xml-dtd-$PKG_VER

# Install
cp ../postinst $PKG_DIR/postinst
