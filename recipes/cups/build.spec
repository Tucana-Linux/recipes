---
name: cups
version: 2.4.16
src: https://github.com/OpenPrinting/cups/releases/download/v{version}/cups-{version}-source.tar.gz
depends: [cups-filters, cups-browsed, gnutls, colord, dbus, libusb, pam, xdg-utils, avahi]
---
# Get Package

# Build

getent passwd polkitd > /dev/null

if [ $? -eq 0 ]; then
    :
else
     groupadd -g 19 lpadmin
      useradd -c "Print Service User" -d /var/spool/cups -g lp -s /bin/false -u 9 lp
fi

sed -i 's#@CUPS_HTMLVIEW@#firefox#' desktop/cups.desktop.in
./configure --libdir=/usr/lib            \
            --disable-systemd            \
            --with-rcdir=/tmp/cupsinit   \
            --with-system-groups=lpadmin \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
rm -r $PKG_DIR/tmp

sudo
