---
name: pkgconf
version: 2.5.1
src: https://github.com/pkgconf/pkgconf/archive/refs/tags/pkgconf-{version}.tar.gz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gawk, gcc, glibc, make, grep, sed, autoconf, automake]
---
# Get Package
# Credit to archlinux for personality files

# Build
./autogen.sh
sed -i 's/str\(cmp.*package\)/strn\1, strlen(pkg->why)/' cli/main.c
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install

mkdir -p $PACKAGE/usr/share/pkgconfig/personality.d
#Lib32 Stuff
echo "Triplet: i686-pc-linux-gnu
SysrootDir: /
DefaultSearchPaths: /usr/lib32/pkgconfig:/usr/share/pkgconfig
SystemIncludePaths: /usr/include
SystemLibraryPaths: /usr/lib32" > $PACKAGE/usr/share/pkgconfig/personality.d/i686-pc-linux-gnu.personality

echo "Triplet: x86_64-pc-linux-gnu
SysrootDir: /
DefaultSearchPaths: /usr/lib/pkgconfig:/usr/share/pkgconfig
SystemIncludePaths: /usr/include
SystemLibraryPaths: /usr/lib" > $PACKAGE/usr/share/pkgconfig/personality.d/x86_64-pc-linux-gnu.personality

sudo ln -s pkgconf $PACKAGE/usr/bin/pkg-config
sudo ln -s pkgconf $PACKAGE/usr/bin/i686-pc-linux-gnu-pkg-config
sudo ln -s pkgconf $PACKAGE/usr/bin/x86_64-pc-linux-gnu-pkg-config

cp -rpv $PKG_DIR/* /
