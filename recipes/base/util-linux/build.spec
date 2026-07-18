---
name: util-linux
version: 2.42
src: https://www.kernel.org/pub/linux/utils/util-linux/v$(echo {version} | sed '/\..*\./ s/\.[^.]*$//')/util-linux-{version}.tar.xz
depends: [libxcrypt, glibc, libcap, ncurses, readline, zlib]
make_depends: [bash, binutils, coreutils, diffutils, findutils, gawk, libgcc, gettext, glibc, grep, libcap, make, ncurses, sed, zlib]
---
# changed from the usual because they don't do .0 versions

# Get Package

# Build

./configure ADJTIME_PATH=/var/lib/hwclock/adjtime   \
            --bindir=/usr/bin    \
            --libdir=/usr/lib    \
            --sbindir=/usr/sbin  \
            --disable-chfn-chsh  \
            --disable-login      \
            --disable-nologin    \
            --disable-su         \
            --disable-setpriv    \
            --disable-pylibmount \
            --disable-static     \
            --without-python

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
# Runuser pam configs
mkdir -p $PKG_DIR/etc/pam.d
cp ../runuser $PKG_DIR/etc/pam.d/runuser
cp ../runuser-l $PKG_DIR/etc/pam.d/runuser-l
