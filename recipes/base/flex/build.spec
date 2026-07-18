---
name: flex
version: 2.6.4
src: https://github.com/westes/flex/releases/download/v{version}/flex-{version}.tar.gz
depends: [glibc, m4]
---
# Get Package

# Build

./configure --prefix=/usr \
            --docdir=/usr/share/doc/flex-$PKG_VER \
            --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

ln -sfv flex /usr/bin/lex
ln -sfv flex /pkgs/flex/usr/bin/lex
