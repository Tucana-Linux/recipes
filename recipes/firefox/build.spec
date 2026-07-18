---
name: firefox
version: 147.0.4
src: https://archive.mozilla.org/pub/firefox/releases/{version}/source/firefox-{version}.source.tar.xz
depends: [dbus-glib, gtk3, gtk2, libnotify, pulseaudio, python, startup-notification, yasm, nasm, nss, libwebp, libvpx, libevent, icu]
make_depends: [unzip, dbus-glib, gtk3, gtk2, libnotify, nodejs, pulseaudio, python, startup-notification, yasm, nasm, nss, libwebp, libvpx, libevent, icu, cbindgen, wireless-tools, rustc]
---
# Get Package

# Build
cp ../mozconfig mozconfig

# This key are for Tucana only not for any other distro, if you need keys check the mozilala docs
echo "AIzaSyCmvXzMy5AD_zkzsrJ-bkY1m70W9ybiAsg" > google-key

export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=none
export MOZBUILD_STATE_PATH=${PWD}/mozbuild

./mach configure
./mach build

# Install

mkdir -pv /usr/share/applications &&
mkdir -pv /usr/share/pixmaps      &&

MIMETYPE="text/xml;text/mml;text/html;"                            &&
MIMETYPE+="application/xhtml+xml;application/vnd.mozilla.xul+xml;" &&
MIMETYPE+="x-scheme-handler/http;x-scheme-handler/https"           &&
mkdir -p /pkgs/firefox/usr/share/applications
cp ../firefox.desktop /pkgs/firefox/usr/share/applications/firefox.desktop

unset MIMETYPE &&
mkdir -p /pkgs/firefox/usr/share/pixmaps
ln -sfv /usr/lib/firefox/browser/chrome/icons/default/default128.png /pkgs/firefox/usr/share/pixmaps/firefox.png
mkdir -p $PKG_DIR/usr/lib/firefox/distribution/
echo "[Global]
id=Tucana
version=3.1
about=Mozilla Firefox built for Tucana Linux
[Preferences]
app.distributor=tucana
app.distributor.channel=firefox" > $PKG_DIR/usr/lib/firefox/distribution/distribution.ini

cd $PKG_DIR
cd ..
