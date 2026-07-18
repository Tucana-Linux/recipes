---
name: kde5
version: 5.27.9
src: https://download.kde.org/stable/plasma/{version}/
extra_src:
  - -r
---
# This script is different from the other scripts, it does not use  a seperate file  for every package
# It uses a for loop to compile into packages, do not modify this unless you know what you are doing
# Credits:
# LFS for the build order and the method for compiling these packages

# Get Package(s)

# Make a new directories incase this fails

mkdir -p /blfs/builds/kde
mkdir -p /pkgs/kde
mkdir -p /finished/kde

# Build

# Set build order

echo "plasma-systemmonitor-$PKG_VER.tar.xz
 qqc2-breeze-style-$PKG_VER.tar.xz
 ksystemstats-$PKG_VER.tar.xz
 oxygen-sounds-$PKG_VER.tar.xz" > plasma-$PKG_VER.md5

# Thanks to the BLFS Team

while read -r line; do

    # Get the file name, ignoring comments and blank lines
    file=$(echo $line)

    tar -xf $file
    pushd $DIR

      mkdir build
      cd    build

      cmake -DCMAKE_INSTALL_PREFIX=/usr \
            -DCMAKE_PREFIX_PATH=/usr       \
            -DCMAKE_BUILD_TYPE=Release         \
            -Wno-dev ..
      make 
      make install
      
      # Package 
  
      make DESTDIR=/pkgs/kde/$PACKAGE install
      cd - 
      
    popd

   rm -rf $DIR

done < plasma-$PKG_VER.md5

# I am way to lazy to create a special case for kscreenlockers pam files so...
# Make the direcotry
mkdir -p /pkgs/kde/kscreenlocker/etc/pam.d
# Create the pam files
cp ../kde /pkgs/kde/kscreenlocker/etc/pam.d/kde

cp ../kde-np /pkgs/kde/kscreenlocker/etc/pam.d/kde-np

cp ../kscreensaver /pkgs/kde/kscreenlocker/etc/pam.d/kscreensaver
# Recompress & Re-Copy
tar -cvapf kscreenlocker.tar.xz kscreenlocker
mv kscreenlocker.tar.xz /finished/kde

exit
