---
name: aspell
version: 20101122
src: https://gnu.mirror.constant.com/aspell/aspell-{version}.tar.gz
depends: [which]
extra_src:
  - https://gnu.mirror.constant.com/aspell/dict/en/aspell6-en-2020.12.07-0.tar.bz2
---
# Get Package

# Build

./configure --prefix=/usr 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
ln -svfn aspell-0.60 $PKG_DIR/usr/lib/aspell &&

install -v -m755 -d $PKG_DIR/usr/share/doc/aspell-$PKG_VER/aspell{,-dev}.html &&

install -v -m644 manual/aspell.html/* \
    $PKG_DIR/usr/share/doc/aspell-$PKG_VER/aspell.html &&

install -v -m644 manual/aspell-dev.html/* \
    $PKG_DIR/usr/share/doc/aspell-$PKG_VER/aspell-dev.html
mkdir -p $PKG_DIR/usr/bin
install -v -m 755 scripts/ispell $PKG_DIR/usr/bin/
install -v -m 755 scripts/spell /usr/bin/

# Install english spell check
tar xf aspell6-en-2020.12.07-0.tar.bz2

cd aspell6-en-2020.12.07-0
./configure
make
make DESTDIR=$PKG_DIR install
