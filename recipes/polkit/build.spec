---
name: polkit
version: 127
src: https://github.com/polkit-org/polkit/archive/{version}/polkit-{version}.tar.gz
depends: [duktape, glib, gobject-introspection, pam, systemd]
---
# Get Package

getent passwd polkitd > /dev/null

if [ $? -eq 0 ]; then
    :
else
     groupadd -fg 27 polkitd
     useradd -c "PolicyKit Daemon Owner" -d /etc/polkit-1 -u 27 -g polkitd -s /bin/false polkitd
fi

# Build

mkdir build
cd build

meson --prefix=/usr                 \
      --buildtype=release           \
      -Dman=true                    \
      -Dsession_tracking=logind \
      -Dtests=true                  \
      ..         

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

cp ../polkit-1 /etc/pam.d/polkit-1
mkdir -p $PKG_DIR/etc/pam.d/
cp ../polkit-1 $PKG_DIR/etc/pam.d/polkit-1

sudo
