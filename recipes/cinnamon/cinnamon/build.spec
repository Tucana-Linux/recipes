---
name: cinnamon
version: 6.2.1
src: https://github.com/linuxmint/cinnamon/archive/{version}.tar.gz
depends: [gnome-backgrounds, webp-pixbuf-loader, adwaita, nm-applet, caribou, python-requests, python-pillow, python3-xapp, xapp, pygobject3, pycairo, python-six, python-pam, python-pexpect, python-setproctitle, python-pytz, python-psutil, python-ptyprocess, python-distro, timezonemap, libgnomekbd, cinnamon-control-center, nemo, cinnamon-menus, cinnamon-settings-daemon, cjs, muffin, nemo, cinnamon-desktop, libunwind, cinnamon-session, cinnamon-screensaver, polkit-gnome, gsound]
make_depends: [intltool]
patches:
  - default-theme.patch
---
# Get Package

# Build
sed -i 's/mintinstall.desktop/org.gnome.Software.desktop/' data/org.cinnamon.gschema.xml
sed -i 's/RequiredComponents=\(.*\)$/RequiredComponents=\1polkit-gnome-authentication-agent-1;/' \
      cinnamon*.session.in

sed -i 's|/usr/share/cinnamon-background-properties|/usr/share/gnome-background-properties|' \
      files/usr/share/cinnamon/cinnamon-settings/modules/cs_backgrounds.py
sed -i 's|ANTIALIAS|LANCZOS|g' \
   files/usr/share/cinnamon/cinnamon-settings-users/cinnamon-settings-users.py \
   files/usr/share/cinnamon/cinnamon-settings/bin/imtools.py \
   files/usr/share/cinnamon/cinnamon-settings/modules/cs_backgrounds.py \
   files/usr/share/cinnamon/cinnamon-settings/modules/cs_user.py \

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
