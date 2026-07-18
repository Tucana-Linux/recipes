---
name: samba
version: 4.23.3
src: https://download.samba.org/pub/samba/stable/samba-{version}.tar.gz
depends: [gnutls, jansson, libtirpc, lmdb, rpcsvc-proto, fuse3, gpgme, icu, perl-parse-yapp, openldap, avahi, cups-filters, cups, cyrus-sasl, libarchive, mitkrb, nss, popt, vala, talloc]
make_depends: [libbsd, lmdb, perl-parse-yapp]
extra_src:
  - https://www.linuxfromscratch.org/blfs/downloads/systemd/blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
---
# Credits: Systemd units come from LFS
# Get Package

# Build

python3 -m venv pyvenv &&
./pyvenv/bin/pip3 install cryptography pyasn1 iso8601
PYTHON=$PWD/pyvenv/bin/python3             \
CPPFLAGS="-I/usr/include/tirpc"            \
LDFLAGS="-ltirpc"                          \
./configure                                \
    --prefix=/usr                          \
    --sysconfdir=/etc                      \
    --localstatedir=/var                   \
    --with-piddir=/run/samba               \
    --with-pammodulesdir=/usr/lib/security \
    --enable-fhs                           \
    --without-ad-dc                        \
    --enable-selftest

make 

sed '1s@^.*$@#!/usr/bin/python3@' \
    -i ./bin/default/source4/scripting/bin/*.inst
# Install
sudo make DESTDIR=$PKG_DIR install

install -v -m644    examples/smb.conf.default $PKG_DIR/etc/samba &&

sed -e "s;log file =.*;log file = /var/log/samba/%m.log;" \
    -e "s;path = /usr/spool/samba;path = /var/spool/samba;" \
    -i $PKG_DIR/etc/samba/smb.conf.default &&

mkdir -pv $PKG_DIR/etc/openldap/schema                        &&

install -v -m644    examples/LDAP/README              \
                    $PKG_DIR/etc/openldap/schema/README.LDAP  &&

install -v -m644    examples/LDAP/samba*              \
                    $PKG_DIR/etc/openldap/schema              &&

install -v -m755    examples/LDAP/{get*,ol*} \
                    $PKG_DIR/etc/openldap/schema

install -dvm 755 $PKG_DIR/usr/lib/cups/backend &&
ln -v -sf /usr/bin/smbspool $PKG_DIR/usr/lib/cups/backend/smb

tar -xvf blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
cd blfs-systemd-units-$BLFS_SYSTEMD_VER
sudo make install-samba
sudo make install-winbindd
make DESTDIR=$PKG_DIR install-samba
make DESTDIR=$PKG_DIR install-winbindd

rm -r $PKG_DIR/var/run
cp -rpv samba/* /
