---
name: gnome-keyring
version: 48.0
src: https://download.gnome.org/sources/gnome-keyring/{major}/gnome-keyring-{version}.tar.xz
depends: [dbus, gcr-4, libxslt, gnupg, pam]
make_depends: [openssh]
---
# Get Package

# Build
sed -i 's:"/desktop:"/org:' schema/*.xml
mkdir gbuild
cd gbuild
meson setup --prefix=/usr --buildtype=release -Dssh-agent=true ..
ninja

# Install
ninja install
DESTDIR=$PKG_DIR ninja install
