---
name: mitkrb
version: 1.22.2
src: https://kerberos.org/dist/krb5/1.22/krb5-{version}.tar.gz
depends: [openldap-client, keyutils]
---
# Get Package

# Build

cd src &&

sed -i -e '/eq 0/{N;s/12 //}'    plugins/kdb/db2/libdb2/test/run.test &&
sed -i '/t_kadm5.py/d'           lib/kadm5/Makefile.in                &&

./configure --prefix=/usr            \
            --sysconfdir=/etc        \
            --localstatedir=/var/lib \
            --runstatedir=/run       \
            --with-system-et         \
            --with-system-ss         \
            --with-system-verto=no   \
	    --with-system-mitkrb5    \
            --enable-dns-for-real

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
