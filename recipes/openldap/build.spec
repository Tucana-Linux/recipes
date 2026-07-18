---
name: openldap
version: 2.6.13
src: https://www.openldap.org/software/download/OpenLDAP/openldap-release/openldap-{version}.tgz
patches:
  - openldap-$PKG_VER-consolidated-1.patch
subpackage:
  openldap-client:
    depends: [glibc, pam, cyrus-sasl]
  slapd:
    depends: [mariadb, cyrus-sasl, pam, coreutils, iproute2]
---
# Client
# Get Package

# Build
autoconf

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --disable-static  \
            --enable-dynamic  \
            --enable-versioning=yes  \
            --disable-debug   \
            --disable-slapd \

make 

# Install
sudo make DESTDIR=$OPENLDAP_CLIENT_DIR install
sudo make install

# Cleanup
make distclean 

# Build the Server

autoconf &&

./configure --prefix=/usr         \
            --sysconfdir=/etc     \
            --localstatedir=/var  \
            --libexecdir=/usr/lib \
            --disable-static      \
            --enable-versioning=yes \
            --disable-debug       \
            --with-tls=openssl    \
            --with-cyrus-sasl     \
            --enable-dynamic      \
            --enable-crypt        \
            --enable-spasswd      \
            --enable-slapd        \
            --enable-modules      \
            --enable-rlookups     \
            --enable-backends=mod \
            --disable-sql         \
            --disable-wt          \
            --enable-overlays=mod

make depend 
make 

# Install
sudo make DESTDIR=$SLAPD_DIR install

rm -rf $DIR
# Meta
mkdir -p $PACKAGE/var/cache/neptune/meta-pkgs
# Most of the time you only need the client
echo "openldap-client" > $PACKAGE/var/cache/neptune/meta-pkgs/openldap
echo "openldap-client" > $PACKAGE/depends
tar -cvapf $PACKAGE.tar.xz $PACKAGE
cp $PACKAGE.tar.xz /finished
