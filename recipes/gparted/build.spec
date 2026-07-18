---
name: gparted
version: 1.8.1
src: https://sourceforge.net/projects/gparted/files/gparted/gparted-{version}/gparted-{version}.tar.gz
depends: [dosfstools, parted, gtkmm3, polkit-gnome, mtools, exfatprogs]
---
# Get Package

# Build

  ./configure --prefix=/usr \
      --sbindir=/usr/bin \
      --libexecdir=/usr/lib/gparted \
      --enable-online-resize \
      --enable-libparted-dmraid \
      --enable-xhost-root

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
