---
name: mariadb
version: 12.2.2
src: https://rsync.osuosl.org/pub/mariadb/mariadb-{version}/source/mariadb-{version}.tar.gz
depends: [bzip2, libxml2, lz4, systemd]
---
#ARCH_PKG=mariadb
#ARCH_VAR=pkgver
# Get Package

# Build
sed -e "s/BASE_BUFFER_SIZE/__XML_TREE_H__/" \
    -i storage/connect/plgxml.h
mkdir build &&
cd    build &&

cmake -DCMAKE_BUILD_TYPE=Release                      \
      -DCMAKE_INSTALL_PREFIX=/usr                     \
      -DINSTALL_MANDIR=share/man                      \
      -DINSTALL_MYSQLSHAREDIR=share/mariadb             \
      -DINSTALL_SYSTEMD_UNITDIR=lib/systemd/system/ \
      -DWITH_SYSTEMD=yes \
      -DINSTALL_MYSQLTESTDIR=share/mariadb/test         \
      -DINSTALL_PLUGINDIR=lib/mariadb/plugin            \
      -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
      -DINSTALL_SBINDIR=sbin                          \
      -DINSTALL_SCRIPTDIR=bin                         \
      -DINSTALL_SQLBENCHDIR=share/mariadb/bench         \
      -DINSTALL_SUPPORTFILESDIR=share/mariadb           \
      -DMYSQL_DATADIR=/srv/mariadb                      \
      -DMYSQL_UNIX_ADDR=/run/mariadb/mariadb.sock       \
      -DWITH_EXTRA_CHARSETS=complex                   \
      -DWITH_EMBEDDED_SERVER=ON                       \
      -DSKIP_TESTS=ON                                 \
      -DTOKUDB_OK=0                                   \
      .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install

install -v -dm 755 $PKG_DIR/etc/mariadb &&
cp ../my.cnf $PKG_DIR/etc/mariadb/my.cnf
cp -rpv $PKG_DIR/* /
# Install systemd unit

# Done

rm $PKG_DIR/usr/lib/*.a

sudo 

# Install onto host
