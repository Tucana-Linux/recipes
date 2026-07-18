---
name: volume-key
version: 0.3.12
src: https://pagure.io/volume_key/archive/volume_key-{version}/volume_key-volume_key-{version}.tar.gz
depends: [glib, gpgme, nspr, nss, cryptsetup]
---
#HOLD_TUCANA
#NO_CURRENCY
# This hasn't been updated in 6 years

# Get Package

# Build
# credit archlinux
autoreconf -fiv
# fix build error
find . -name ".pyc" -delete
export CFLAGS+=" $(python3-config --includes)"
./configure --prefix=/usr
sed -i -e 's/ -shared / -Wl,-O1,--as-needed\0/g' libtool

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
