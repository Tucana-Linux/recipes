---
name: exim
version: 4.99.1
src: https://ftp.exim.org/pub/exim/exim4/exim-{version}.tar.xz
depends: [libnsl, perl-file-fcntllock, pcre2, cyrus-sasl, libidn2, pam]
make_depends: [perl-file-fcntllock, pcre2, cyrus-sasl, libidn2, pam, mariadb, openldap]
---
# Get Package

# Build

sed -e 's,^BIN_DIR.*$,BIN_DIRECTORY=/usr/sbin,'    \
    -e 's,^CONF.*$,CONFIGURE_FILE=/etc/exim.conf,' \
    -e 's,^EXIM_USER.*$,EXIM_USER=exim,'           \
    -e '/# USE_OPENSSL/s,^#,,' src/EDITME > Local/Makefile &&
sed -i '/# SUPPORT_PAM=yes/s,^#,,' Local/Makefile
echo "EXTRALIBS=-lpam" >> Local/Makefile

printf "USE_GDBM = yes\nDBMLIB = -lgdbm\n" >> Local/Makefile

make 

# Install
install -vdm 755    $PKG_DIR/usr/share/doc/exim
cp -Rv doc/*   $PKG_DIR/usr/share/doc/exim

sudo mkdir -p $PKG_DIR/usr/sbin
ln -sfv exim $PKG_DIR/usr/sbin/sendmail
install -v -d -m750 -o exim -g exim $PKG_DIR/var/spool/exim
sudo make DESTDIR=$PKG_DIR install

cp ../postinst $PKG_DIR/postinst
