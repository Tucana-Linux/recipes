---
name: distcc
version: 3.4
src: https://github.com/distcc/distcc/releases/download/v{version}/distcc-{version}.tar.gz
depends: [avahi, popt, python]
make_depends: [gtk3]
---
# Get Package

# Build
export CFLAGS+=' -DPY_SSIZE_T_CLEAN -fcommon'
export NATIVE_COMPILER_TRIPLE=x86_64-pc-linux-gnu-gcc

./configure --prefix=/usr --sbindir=/usr/bin --mandir=/usr/share/man --sysconfdir=/etc --with-gtk --without-libiberty

make WERROR_CFLAGS= INCLUDESERVER_PYTHON=/usr/bin/python 

# Install
sudo make INCLUDESERVER_PYTHON=/usr/bin/python DESTDIR=$PKG_DIR install

mkdir -p $PKG_DIR/etc/conf.d/
# Credit: Arch for this sample config
cp ../distccd $PKG_DIR/etc/conf.d/distccd

mkdir -p $PKG_DIR/usr/lib/systemd/system

cp ../distccd.service $PKG_DIR/usr/lib/systemd/system/distccd.service

# Make symlinks for the whitelist
TARGETS="cc c++ gcc g++ clang clang++ cpp x86_64-pc-linux-gnu-gcc x86_64-pc-linux-gnu-g++ x86_64-pc-linux-gnu-gcc-13.2.0"
install -d "$PKG_DIR/usr/lib/distcc"
for target in $TARGETS; do
   ln -sfv /usr/bin/distcc $PKG_DIR/usr/lib/distcc/$target
done

mkdir -p $PKG_DIR/usr/lib/sysusers.d
cp ../distccd.conf $PKG_DIR/usr/lib/sysusers.d/distccd.conf

sudo
