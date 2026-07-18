---
name: alsa-ucm-conf
version: 1.2.15.3
src: https://www.alsa-project.org/files/pub/lib/alsa-ucm-conf-{version}.tar.bz2
---
# Get Package

# Build

# Install
mkdir -p $PKG_DIR/usr/share/alsa/
cp -av ucm2 $PKG_DIR/usr/share/alsa/
install -vDm 644 README.md -t $PKG_DIR/usr/share/doc/$PACKAGE/
install -vDm 644 README.md -t $PKG_DIR/usr/share/doc/$PACKAGE/ucm2
