---
name: cmatrix
version: 2.0
src: https://github.com/abishekvashok/cmatrix/releases/download/v{version}/cmatrix-v{version}-Butterscotch.tar
depends: [ncurses]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
