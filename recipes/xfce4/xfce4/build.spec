---
name: xfce4
version: 4.20.0
depends: [base-fonts, xfce4-session, xfdesktop, xfce4-panel, tumbler, xfwm4, xfce4-settings, xfce4-power-manager, thunar]
---
bash libxfce4util
bash xfconf
bash libxfce4ui
bash ../exo
bash garcon
bash xfce4-panel
bash thunar
bash thunar-volman
bash tumbler
bash xfce4-appfinder
bash xfce4-power-manager
bash xfce4-settings
bash xfdesktop
bash xfwm4
bash xfce4-session
bash parole
bash xfce4-terminal
bash xfce4-notifyd
bash xfce4-pulseaudio-plugin  

mkdir -p $PKG_DIR
echo "base-fonts xfce4-session xfdesktop xfce4-panel tumbler xfwm4 xfce4-settings xfce4-power-manager thunar" > $PKG_DIR/depends
tar -cvapf $PACKAGE.tar.xz $PACKAGE
cp $PACKAGE.tar.xz /finished/
