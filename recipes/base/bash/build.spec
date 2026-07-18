---
name: bash
version: 5.3
src: https://gnu.mirror.constant.com/bash/bash-{version}.tar.gz
depends: [glibc, readline, ncurses]
make_depends: [bash, binutils, bison, coreutils, diffutils, gawk, gcc, glibc, grep, make, ncurses, patch, readline, sed, texinfo]
---
# Get Package

# Build

./configure --prefix=/usr                      \
            --docdir=/usr/share/doc/bash \
            --without-bash-malloc              \
            --with-installed-readline

make 

# Install
sudo make DESTDIR=$PKG_DIR install
ln -sfv /usr/bin/bash $PKG_DIR/usr/bin/sh

mkdir -p $PKG_DIR/etc
# Create bash configuration files
cp ../profile $PKG_DIR/etc/profile
install --directory --mode=0755 --owner=root --group=root $PKG_DIR/etc/profile.d

cp ../bashrc $PKG_DIR/etc/bashrc

mkdir -p $PKG_DIR/etc/skel
cp ../.bashrc $PKG_DIR/etc/skel/.bashrc

cp ../.profile $PKG_DIR/etc/skel/.profile

cp ../.bash_profile $PKG_DIR/etc/skel/.bash_profile

cp ../umask.sh $PKG_DIR/etc/profile.d/umask.sh
