---
name: nss
version: 3.119.1
src: https://archive.mozilla.org/pub/security/nss/releases/NSS_$(sed 's/\./\_/g' <<< {version})_RTM/src/nss-$(sed 's/\./\_/g' <<< {version}).tar.gz
depends: [nspr, sqlite]
patches:
  - nss-standalone-1.patch
---
# Get Package

# Build

cd nss

make BUILD_OPT=1                  \
  NSPR_INCLUDE_DIR=/usr/include/nspr  \
  USE_SYSTEM_ZLIB=1                   \
  ZLIB_LIBS=-lz                       \
  NSS_ENABLE_WERROR=0                 \
  $([ $(uname -m) = x86_64 ] && echo USE_64=1) \
  $([ -f /usr/include/sqlite3.h ] && echo NSS_USE_SYSTEM_SQLITE=1) 

# Install
sudo mkdir -p $PKG_DIR
sudo mkdir -p $PKG_DIR/usr/bin
sudo mkdir -p $PKG_DIR/usr/lib
sudo mkdir -p $PKG_DIR/usr/include
sudo mkdir -p $PKG_DIR/usr/lib/pkgconfig

cd ../dist                                                          &&

install -v -m755 Linux*/lib/*.so             $PKG_DIR/usr/lib              &&
install -v -m644 Linux*/lib/{*.chk,libcrmf.a}  $PKG_DIR/usr/lib              &&

install -v -m755 -d                            $PKG_DIR/usr/include/nss      &&
cp -v -RL {public,private}/nss/*               $PKG_DIR/usr/include/nss      &&
chmod -v 644                                   $PKG_DIR/usr/include/nss/*    &&

install -v -m755 Linux*/bin/{certutil,nss-config,pk12util}  $PKG_DIR/usr/bin &&

install -v -m644 Linux*/lib/pkgconfig/nss.pc   $PKG_DIR/usr/lib/pkgconfig

ln -sfv ./pkcs11/p11-kit-trust.so /usr/lib/libnssckbi.so

sudo
