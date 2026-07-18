---
name: gtk2
version: 2.24.33
src: https://download.gnome.org/sources/gtk+/2.24/gtk+-{version}.tar.xz
depends: [atk, gdk-pixbuf, pango, hicolor-icons]
patches:
  - 0002-Stop-looking-for-modules-in-cwd.patch
---
# Get Package

# Build

sed -i '/AM_INIT_AUTOMAKE/s/]/ foreign]/' configure.ac
autoreconf -fvi

./configure --prefix=/usr --sysconfdir=/etc --disable-gtk-doc --with-xinput=yes

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

sudo
