---
name: gdb
version: 17.1
src: https://gnu.mirror.constant.com/gdb/gdb-{version}.tar.xz
---
# Get Package

# Build
sed '/return/s/rl.*characters/(char *) &/' -i gdb/completer.c
mkdir build &&
cd    build &&

../configure --prefix=/usr          \
             --with-system-readline \
             --with-python=/usr/bin/python3

make 

# Install
sudo make DESTDIR=$PKG_DIR install
strip $PKG_DIR/usr/bin/gdb
strip $PKG_DIR/usr/bin/gdbserver
