---
name: redshift
version: 1.12
src: https://github.com/jonls/redshift/releases/download/v{version}/redshift-{version}.tar.xz
depends: [geoclue, xorg, gtk3, gtk2, atk, librsvf, hicolor-icons, xcb-xrm, pygobject2, pygobject3]
---
# Get Package

# Build

./configure --prefix=/usr
make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
