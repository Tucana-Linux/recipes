---
name: kde6
version: 6.0.0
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

#wget -r -nH -nd -A '*.xz' -np $URL
# Build

# Set build order

echo "kglobalacceld-$PKG_VER.tar.xz
 libksysguard-$PKG_VER.tar.xz
 kwayland-$PKG_VER.tar.xz
 plasma-activities-$PKG_VER.tar.xz
 plasma-activities-stats-$PKG_VER.tar.xz
 libplasma-$PKG_VER.tar.xz
 kdecoration-$PKG_VER.tar.xz
 libkscreen-$PKG_VER.tar.xz
 breeze-$PKG_VER.tar.xz
 breeze-gtk-$PKG_VER.tar.xz
 layer-shell-qt-$PKG_VER.tar.xz
 kscreenlocker-$PKG_VER.tar.xz
 oxygen-$PKG_VER.tar.xz
 kinfocenter-$PKG_VER.tar.xz
 kwin-$PKG_VER.tar.xz
 plasma5support-$PKG_VER.tar.xz
 plasma-workspace-$PKG_VER.tar.xz
 plasma-disks-$PKG_VER.tar.xz
 bluedevil-$PKG_VER.tar.xz
 kde-gtk-config-$PKG_VER.tar.xz
 kmenuedit-$PKG_VER.tar.xz
 kscreen-$PKG_VER.tar.xz
 kwallet-pam-$PKG_VER.tar.xz
 kwayland-integration-$PKG_VER.tar.xz
 kwrited-$PKG_VER.tar.xz
 milou-$PKG_VER.tar.xz
 plasma-nm-$PKG_VER.tar.xz
 plasma-pa-$PKG_VER.tar.xz
 plasma-workspace-wallpapers-$PKG_VER.tar.xz
 polkit-kde-agent-1-$PKG_VER.tar.xz
 powerdevil-$PKG_VER.tar.xz
 plasma-desktop-$PKG_VER.tar.xz
 kdeplasma-addons-$PKG_VER.tar.xz
 kgamma-$PKG_VER.tar.xz
 ksshaskpass-$PKG_VER.tar.xz
 plasma-sdk-$PKG_VER.tar.xz
 sddm-kcm-$PKG_VER.tar.xz
 discover-$PKG_VER.tar.xz
 kactivitymanagerd-$PKG_VER.tar.xz
 plasma-integration-$PKG_VER.tar.xz
 xdg-desktop-portal-kde-$PKG_VER.tar.xz
 drkonqi-$PKG_VER.tar.xz
 plasma-vault-$PKG_VER.tar.xz
 plasma-browser-integration-$PKG_VER.tar.xz
 kde-cli-tools-$PKG_VER.tar.xz
 systemsettings-$PKG_VER.tar.xz
 plasma-thunderbolt-$PKG_VER.tar.xz
 plasma-firewall-$PKG_VER.tar.xz
 plasma-systemmonitor-$PKG_VER.tar.xz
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

# Recompress kscreenlocker with pam files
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
#TODO new depend, libdisplay-info for kwin
#TODO when spliting script add the plasma5-limited stuff to kwindow-integration
#TODO PAM Changes https://invent.kde.org/plasma/kscreenlocker/-/merge_requests/163
#TODO plasma5-limited (kwindowsystem5 kiconthemes5 kirigami2) breeze
#TODO plasma5-limited (maybe frameworkintegration5 kservice kcompletion) kscreenlocker (def. needed to build) 
#TODO plasma-workspace xdotool
#TODO qcoro plasma-nm
#TOOD chai python
