---
name: inetutils
version: 2.6
src: https://gnu.mirror.constant.com/inetutils/inetutils-{version}.tar.xz
depends: [glibc, ncurses, readline, libgcc, iana-etc, libxcrypt]
make_depends: [bash, binutils, coreutils, gcc, glibc, grep, make, ncurses, patch, sed, texinfo, zlib]
---
# Get Package

# Build
# gcc-14 fix (lfs)
sed -i 's/def HAVE_TERMCAP_TGETENT/ 1/' telnet/telnet.c
./configure --prefix=/usr        \
            --bindir=/usr/bin    \
            --localstatedir=/var \
            --disable-logger     \
            --disable-whois      \
            --disable-rcp        \
            --disable-rexec      \
            --disable-rlogin     \
            --disable-rsh        \
            --disable-servers

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
mkdir -p /pkgs/inetutils/usr/sbin
mv -v /usr/{,s}bin/ifconfig
mv -v /pkgs/inetutils/usr/{,s}bin/ifconfig
