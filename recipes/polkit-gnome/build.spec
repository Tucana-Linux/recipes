---
name: polkit-gnome
version: 0.105
src: https://download.gnome.org/sources/polkit-gnome/{version}/polkit-gnome-{version}.tar.xz
depends: [accountsservice, gtk3, polkit]
patches:
  - polkit-gnome-$PKG_VER-consolidated_fixes-1.patch
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
mkdir -p $PKG_DIR/etc/xdg/autostart &&
cp ../polkit-gnome-authentication-agent-1.desktop $PKG_DIR/etc/xdg/autostart/polkit-gnome-authentication-agent-1.desktop
sudo make DESTDIR=$PKG_DIR install
sudo make install
