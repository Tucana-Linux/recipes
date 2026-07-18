---
name: vim
version: 9.2.0338
src: https://github.com/vim/vim/archive/v{version}/vim-{version}.tar.gz
depends: [gpm, ncurses, glibc, tcl, python, attr, acl]
---
# This is the non-xorg version, for the xorg version install vim-xorg

# Get Package

# Build

echo '#define SYS_VIMRC_FILE "/etc/vimrc"' >> src/feature.h
# A warning will popup about unrecognized options but it will effect the make. 
./configure --prefix=/usr --with-compiledby='Tucana Linux' --with-x=no  --disable-gui --disable-canberra --disable-vorbis --disable-mvec

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo ln -sfv /usr/bin/vim $PKG_DIR/usr/bin/vi
