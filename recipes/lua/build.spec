---
name: lua
version: 5.4.8
src: https://www.lua.org/ftp/lua-{version}.tar.gz
patches:
  - lua-5.4.8-shared_library-1.patch
---
#HOLD_TUCANA

# Get Package

# Build

cp ../lua.pc lua.pc
make linux 

# Install
make INSTALL_TOP=$PKG_DIR/usr                \
     INSTALL_DATA="cp -d"            \
     INSTALL_MAN=/usr/share/man/man1 \
     TO_LIB="liblua.so liblua.so.5.4 liblua.so.$PKG_VER" \
     install
install -v -m644 -D lua.pc $PKG_DIR/usr/lib/pkgconfig/lua.pc

cp -rpv $PKG_DIR/* /
