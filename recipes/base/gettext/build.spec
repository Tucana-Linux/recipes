---
name: gettext
version: 1.0
src: https://gnu.mirror.constant.com/gettext/gettext-{version}.tar.xz
depends: [acl, bash, glibc, libgcc, libunistring]
make_depends: [bash, binutils, coreutils, gawk, gcc, glibc, grep, make, ncurses, sed, texinfo]
---
# Get Package

# Build
./configure --prefix=/usr    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

chmod -v 0755 /usr/lib/preloadable_libintl.so
chmod -v 0755 $PKG_DIR/usr/lib/preloadable_libintl.so
