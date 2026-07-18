---
name: highlight
version: 4.19
src: http://www.andre-simon.de/zip/highlight-{version}.tar.bz2
depends: [boost, lua]
make_depends: [qt5]
subpackage:
  highlight-gui:
    depends: [highlight, qt5]
---
#ARCH_PKG=highlight
#ARCH_VAR=pkgver
# Get Package

# Build

make 

# Build GUI
make doc_dir=/usr/share/doc/highlight-$PKG_VER/ gui

# Install
sudo make doc_dir=/usr/share/doc/highlight-$PKG_VER/ DESTDIR=$PKG_DIR install
sudo mkdir -p $HIGHLIGHT_GUI_DIR/usr/bin
sudo make DESTDIR=$HIGHLIGHT_GUI_DIR install-gui
sudo make install
sudo make install-gui
