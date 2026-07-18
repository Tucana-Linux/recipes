---
name: libdbusmenu-gtk2
version: 16.04.0
src: https://launchpad.net/libdbusmenu/16.04/{version}/+download/libdbusmenu-{version}.tar.gz
depends: [gtk2, libdbusmenu]
patches:
  - 0001-configure-Fix-HAVE_VALGRIND-not-being-defined-when-t.patch
---
#ARCH_PKG=libdbusmenu
#ARCH_VAR=_bzrtag
# Get Package

# Build
sed -i 's/-Werror//' libdbusmenu*/Makefile.{am,in}
autoreconf -fiv
./configure --prefix=/usr --sysconfdir=/etc --localstatedir=/var --disable-tests --disable-static --disable-dumper --with-gtk=2 --disable-valgrind --disable-werror

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
