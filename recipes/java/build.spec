---
name: openjdk
version: 22.0.2
src: https://github.com/openjdk/jdk22u/archive/jdk-{version}-ga.tar.gz
---
# Get Package

#wget $URL

# Build

# Assuming Java binary is in /opt/java/bin
export PATH=/opt/java/bin:$PATH

unset JAVA_HOME                                       &&
bash configure --enable-unlimited-crypto              \
               --disable-warnings-as-errors           \
               --with-stdc++lib=dynamic               \
               --with-giflib=system                   \
               --with-lcms=system                     \
               --with-libjpeg=system                  \
               --with-libpng=system                   \
               --with-zlib=system                     \
               --with-version-build="9"               \
               --with-version-pre=""                  \
	       --with-jobs=20                         \
               --with-version-opt=""                  \
               --with-cacerts-file=/etc/pki/tls/java/cacerts 

make images

# Install
install -vdm755 $PKG_DIR/usr
cp -Rv build/*/images/jdk/* $PKG_DIR/usr &&
chown -R root:root $PKG_DIR/usr          &&
for s in 16 24 32 48; do
  install -vDm644 src/java.desktop/unix/classes/sun/awt/X11/java-icon${s}.png \
                  $PKG_DIR/usr/share/icons/hicolor/${s}x${s}/apps/java.png
done
ln -sfv /etc/pki/tls/java/cacerts $PKG_DIR/usr/lib/security/cacerts
