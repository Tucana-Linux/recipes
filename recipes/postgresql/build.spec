---
name: postgresql
version: 17.3
src: https://ftp.postgresql.org/pub/source/v{version}/postgresql-{version}.tar.bz2
depends: [icu, openldap, pam]
---
# do not use still needs sysd unit

# Get Package

# Build

sed -i '/DEFAULT_PGSOCKET_DIR/s@/tmp@/run/postgresql@' src/include/pg_config_manual.h &&
./configure --prefix=/usr

make 
make -C contrib 

# Install
make DESTDIR=$PKG_DIR install
make DESTDIR=$PKG_DIR -C contrib install
make DESTDIR=$PKG_DIR install-docs
mkdir -p $PKG_DIR/usr/lib/systemd/system/

cat >> $PKG_DIR/postinst << EOF
groupadd -g 41 postgres &&
useradd -c "PostgreSQL Server" -g postgres -d /srv/pgsql/data \
        -u 41 postgres
EOF
