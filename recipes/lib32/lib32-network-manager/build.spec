---
name: lib32-network-manager
version: 1.54.2
src: https://gitlab.freedesktop.org/NetworkManager/NetworkManager/-/releases/{version}/downloads/NetworkManager-{version}.tar.xz
depends: [network-manager, lib32-libndp, lib32-zlib, lib32-systemd]
make_depends: [lib32-polkit]
---
# Get Package

# Build

mkdir build
cd build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

meson setup --prefix=/usr              \
    --libdir=/usr/lib32 \
    -Dcrypto=gnutls \
    -Ddbus_conf_dir=/usr/share/dbus-1/system.d \
    -Dlibaudit=no \
    -Dsession_tracking_consolekit=false \
    -Dsuspend_resume=systemd \
    -Dmodify_system=true \
    -Dselinux=false \
    -Dbluez5_dun=false \
    -Dlibpsl=false \
    -Dconcheck=false \
    -Debpf=false \
    -Diwd=false \
    -Dmodem_manager=false \
    -Dnm_cloud_setup=false \
    -Dnmcli=false \
    -Dnmtui=false \
    -Dovs=false \
    -Dppp=false \
    -Dteamdctl=false \
    -Dconfig_plugins_default=keyfile \
    -Difcfg_rh=false \
    -Difupdown=false \
    -Dnetconfig=no \
    -Dconfig_dns_rc_manager_default=symlink \
    -Dvapi=false \
    -Ddocs=false \
    -Dintrospection=false \
    -Dtests=no \
    -Dmore_asserts=no \
    -Dmore_logging=false \
    -Dqt=false \
      ..
ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
