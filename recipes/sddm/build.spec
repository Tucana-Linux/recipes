---
name: sddm
version: 0.21.0
src: https://github.com/sddm/sddm/archive/v{version}/sddm-{version}.tar.gz
depends: [qt6, upower]
make_depends: [ecm, cmake, python-docutils]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DRUNTIME_DIR=/run/sddm     \
      -DBUILD_MAN_PAGES=ON        \
      -DDATA_INSTALL_DIR=/usr/share/sddm \
      -DBUILD_WITH_QT6=ON \
      -DDBUS_CONFIG_FILENAME=sddm_org.freedesktop.DisplayManager.conf \
      .. 

make -j32

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

mkdir -p $PKG_DIR/var/lib/sddm

/usr/bin/sddm --example-config > $PKG_DIR/etc/sddm.conf
chown -R sddm:sddm $PKG_DIR/var/lib/sddm

sed -i 's/qtvirtualkeyboard//' $PKG_DIR/etc/sddm.conf

# Add PAM settings
cat > $PKG_DIR/etc/pam.d/sddm << "EOF" &&
# Begin /etc/pam.d/sddm

auth     requisite      pam_nologin.so
auth     required       pam_env.so

auth     required       pam_succeed_if.so uid >= 1000 quiet
auth     include        system-auth

account  include        system-account
password include        system-password

session  required       pam_limits.so
session  include        system-session

# End /etc/pam.d/sddm
EOF

cat > $PKG_DIR/etc/pam.d/sddm-autologin << "EOF" &&
# Begin /etc/pam.d/sddm-autologin

auth     requisite      pam_nologin.so
auth     required       pam_env.so

auth     required       pam_succeed_if.so uid >= 1000 quiet
auth     required       pam_permit.so

account  include        system-account

password required       pam_deny.so

session  required       pam_limits.so
session  include        system-session

# End /etc/pam.d/sddm-autologin
EOF

cp ../sddm-greeter $PKG_DIR/etc/pam.d/sddm-greeter
install -v -dm755 -o sddm -g sddm $PKG_DIR/var/lib/sddm

cp -rpv $PKG_DIR/* /
