---
name: cracklib
version: 2.10.3
src: https://github.com/cracklib/cracklib/releases/download/v{version}/cracklib-{version}.tar.xz
depends: [zlib]
---
URL2=https://github.com/cracklib/cracklib/releases/download/v$PKG_VER/cracklib-words-$PKG_VER.xz

# Get Package

# Build

CPPFLAGS+=' -I /usr/include/python3.13' \
./configure --prefix=/usr               \
            --disable-static            \
            --with-default-dict=/usr/lib/cracklib/pw_dict

make 

# Install
sudo make DESTDIR=$PKG_DIR install
xzcat ../cracklib-words-$PKG_VER.xz > $PKG_DIR/usr/share/dict/cracklib-words
ln -v -sf cracklib-words $PKG_DIR/usr/share/dict/words

install -v -m755 -d $PKG_DIR/usr/lib/cracklib

create-cracklib-dict $PKG_DIR/usr/share/dict/cracklib-words $PKG_DIR/usr/share/dict/cracklib-extra-words
