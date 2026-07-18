---
name: evolution-data-server
version: 3.60.1
src: https://download.gnome.org/sources/evolution-data-server/3.60/evolution-data-server-{version}.tar.xz
depends: [mitkrb, berkeley-db, gcr-4, libical, libsecret, nss, sqlite, gnome-online-accounts, gobject-introspection, gtk3, icu, libcanberra, libgdata, libgweather, vala, geocode-glib-2, webkitgtk4.1, webkitgtk5.0]
---
# Get Package

# Build
# icu76 fix
sed '/pkg_check_modules/s/icu-i18n/& icu-uc/' -i CMakeLists.txt

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr   \
      -DSYSCONF_INSTALL_DIR=/etc    \
      -DENABLE_VALA_BINDINGS=ON     \
      -DENABLE_INSTALLED_TESTS=ON   \
      -DENABLE_GOOGLE=ON            \
      -DENABLE_OAUTH2_WEBKITGTK4=ON \
      -DWITH_OPENLDAP=OFF           \
      -DWITH_KRB5=ON               \
      -DENABLE_INTROSPECTION=ON     \
      -DENABLE_GTK_DOC=OFF          \
      -DWITH_LIBDB=OFF              \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
