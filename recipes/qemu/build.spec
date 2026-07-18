---
name: qemu
version: 10.2.0
src: https://download.qemu.org/qemu-{version}.tar.xz
depends: [glib]
make_depends: [xkeyboard-config, pulseaudio, alsa-lib]
---
# Get Package

# Build

mkdir -vp build &&
cd        build &&

../configure --prefix=/usr               \
             --sysconfdir=/etc           \
             --localstatedir=/var        \
             --target-list=x86_64-softmmu   \
             --audio-drv-list=pa       \
             --disable-vnc-sasl \
             --disable-vte \
             --enable-slirp

make 

# Install
sudo make DESTDIR=$PKG_DIR install

chgrp kvm  /pkgs/qemu/usr/libexec/qemu-bridge-helper &&
chmod 4750 /pkgs/qemu/usr/libexec/qemu-bridge-helper

sudo make install

chgrp kvm  /usr/libexec/qemu-bridge-helper &&
chmod 4750 /usr/libexec/qemu-bridge-helper
