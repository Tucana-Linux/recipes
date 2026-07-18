---
name: enchant
version: 2.8.15
src: https://github.com/AbiWord/enchant/releases/download/v{version}/enchant-{version}.tar.gz
depends: [glib, dbus-glib, aspell]
make_depends: [groff]
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --docdir /usr/share/doc/enchant-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
