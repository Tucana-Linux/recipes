---
name: readline
version: 8.3
src: https://gnu.mirror.constant.com/readline/readline-{version}.tar.gz
depends: [glibc, ncurses]
---
# Get Package

# Build

sed -i '/MV.*old/d' Makefile.in
sed -i '/{OLDSUFF}/c:' support/shlib-install

./configure --prefix=/usr    \
            --disable-static \
            --with-curses    \
            --docdir=/usr/share/doc/readline-8.1.2

make SHLIB_LIBS="-lncursesw" 

# Install
sudo make SHLIB_LIBS="-lncursesw" DESTDIR=$PKG_DIR install
sudo make SHLIB_LIBS="-lncursesw" install
install -v -m644 doc/*.{ps,pdf,html,dvi} /usr/share/doc/readline-8.1.2
mkdir -p /pkgs/readline/usr/share/doc
install -v -m644 doc/*.{ps,pdf,html,dvi} /pkgs/readline/usr/share/doc/readline-8.1.2
