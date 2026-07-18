---
name: bluez
version: 5.86
src: https://www.kernel.org/pub/linux/bluetooth/bluez-{version}.tar.xz
depends: [dbus, glib, libical]
---
# Get Package

# Build

./configure --prefix=/usr         \
            --sysconfdir=/etc     \
            --localstatedir=/var  \
            --disable-manpages    \
            --enable-library   

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/usr/sbin
ln -svf ../libexec/bluetooth/bluetoothd $PKG_DIR/usr/sbin
install -v -dm755 $PKG_DIR/etc/bluetooth &&
install -v -m644 src/main.conf $PKG_DIR/etc/bluetooth/main.conf

sudo
