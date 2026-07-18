---
name: lightdm
version: 1.32.0
src: https://github.com/CanonicalLtd/lightdm/releases/download/{version}/lightdm-{version}.tar.xz
depends: [exo, libgcrypt, itstool, gobject-introspection, vala, libxklavier, accounts-service, inetutils, libxkbcommon]
extra_src:
  - https://github.com/Xubuntu/lightdm-gtk-greeter/releases/download/lightdm-gtk-greeter-2.0.8/lightdm-gtk-greeter-2.0.8.tar.gz
  - https://www.linuxfromscratch.org/blfs/downloads/systemd/blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
---
# Get Package

# Build
./configure --prefix=/usr                 \
            --libexecdir=/usr/lib/lightdm \
            --localstatedir=/var          \
            --sbindir=/usr/bin            \
            --sysconfdir=/etc             \
            --disable-static              \
            --disable-tests               \
            --with-greeter-user=lightdm   \
            --with-greeter-session=lightdm-gtk-greeter \
            --docdir=/usr/share/doc/lightdm-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make DESTDIR=$PKG_DIR -C liblightdm-qt uninstall
sudo make install
mkdir -p $PKG_DIR/usr/bin
cp tests/src/lightdm-session $PKG_DIR/usr/bin                         &&
sed -i '1 s/sh/bash --login/' $PKG_DIR//usr/bin/lightdm-session        &&
rm -rf /etc/init                                              &&
install -v -dm755 -o lightdm -g lightdm $PKG_DIR/var/lib/lightdm      &&
install -v -dm755 -o lightdm -g lightdm $PKG_DIR/var/lib/lightdm-data &&
install -v -dm755 -o lightdm -g lightdm $PKG_DIR/var/cache/lightdm    &&
install -v -dm770 -o lightdm -g lightdm $PKG_DIR/var/log/lightdm

tar -xf ../lightdm-gtk-greeter-2.0.8.tar.gz &&
cd lightdm-gtk-greeter-2.0.8 &&

./configure --prefix=/usr                 \
            --libexecdir=/usr/lib/lightdm \
            --sbindir=/usr/bin            \
            --sysconfdir=/etc             \
            --with-libxklavier            \
            --enable-kill-on-sigterm      \
            --disable-libido              \
            --disable-libindicator        \
            --disable-static              \
            --disable-maintainer-mode     \
            --docdir=/usr/share/doc/lightdm-gtk-greeter-2.0.8 &&
make

make DESTDIR=$PKG_DIR install

tar -xf /blfs/builds/blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
cd blfs-systemd-units-$BLFS_SYSTEMD_VER
make DESTDIR=$PKG_DIR install-lightdm

# Add Xsession stuff
cd $PKG_DIR/etc/lightdm
