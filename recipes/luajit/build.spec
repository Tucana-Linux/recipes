---
name: luajit
version: 20260330
src: https://github.com/LuaJIT/LuaJIT.git
---
# Get Package

git clone $URL

# Build

make PREFIX=/usr amalg

# Install
sudo make PREFIX=/usr DESTDIR=$PKG_DIR install

rm -rf $DIR
