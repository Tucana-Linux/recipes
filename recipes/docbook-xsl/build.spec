---
name: docbook-xsl
version: 1.79.2
src: https://github.com/docbook/xslt10-stylesheets/releases/download/release/{version}/docbook-xsl-nons-{version}.tar.bz2
depends: [libxml2]
patches:
  - docbook-xsl-nons-1.79.2-stack_fix-1.patch
---
# Get Package

# Build
mkdir -p $PKG_DIR/etc

install -v -m755 -d $PKG_DIR/usr/share/xml/docbook/xsl-stylesheets-nons-1.79.2 &&

cp -v -R VERSION assembly common eclipse epub epub3 extensions fo        \
         highlighting html htmlhelp images javahelp lib manpages params  \
         profiling roundtrip slides template tests tools webhelp website \
         xhtml xhtml-1_1 xhtml5                                          \
    $PKG_DIR/usr/share/xml/docbook/xsl-stylesheets-nons-1.79.2 &&

ln -s VERSION $PKG_DIR/usr/share/xml/docbook/xsl-stylesheets-nons-1.79.2/VERSION.xsl &&

install -v -m644 -D README \
                    $PKG_DIR/usr/share/doc/docbook-xsl-nons-1.79.2/README.txt &&
install -v -m644    RELEASE-NOTES* NEWS* \
                    $PKG_DIR/usr/share/doc/docbook-xsl-nons-1.79.2

# Install
rm -r $PKG_DIR/etc/
