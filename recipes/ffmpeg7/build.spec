---
name: ffmpeg
version: 7.1.1
src: https://ffmpeg.org/releases/ffmpeg-{version}.tar.xz
depends: [pulseaudio, libvpl, vpl-gpu-rt, intel-media-sdk, dav1d, libdrm, libplacebo, libass, fdk-aac, freetype2, lame, libtheora, libvorbis, libvpx, opus, x264, x265, nasm, yasm, alsa-lib, libva, libvdpau, sdl2, fontconfig, fribidi, libaom]
make_depends: [pulseaudio, libvpl, vpl-gpu-rt, intel-media-sdk, dav1d, libdrm, libplacebo, libass, fdk-aac, freetype2, lame, libtheora, libvorbis, libvpx, opus, x264, x265, nasm, yasm, alsa-lib, libva, libvdpau, sdl2, fontconfig, fribidi, libaom]
patches:
  - lfs-chromium-method.patch
---
# Get Package

# Build

./configure --prefix=/usr        \
            --enable-gpl         \
            --enable-version3    \
            --disable-static     \
            --enable-shared      \
            --libdir=/usr/lib/ffmpeg7 \
            --incdir=/usr/include/ffmpeg7 \
            --disable-debug      \
            --enable-libass      \
            --enable-libdav1d \
            --enable-libaom      \
            --enable-libfreetype \
            --enable-libpulse \
            --enable-libvpl \
            --enable-libmp3lame  \
            --enable-libdrm \
            --enable-libopus     \
            --enable-libtheora   \
            --enable-libvorbis   \
            --enable-libvpx      \
            --enable-libx264     \
	    --enable-libplacebo \
            --enable-vulkan      \
            --enable-libx265     \
            --enable-gnutls      \
            --docdir=/usr/share/doc/ffmpeg

make 
gcc tools/qt-faststart.c -o tools/qt-faststart

# Install
sudo make DESTDIR=$PKG_DIR install
install -v -m755    tools/qt-faststart $PKG_DIR/usr/bin &&
install -v -m755 -d           $PKG_DIR/usr/share/doc/ffmpeg &&
install -v -m644    doc/*.txt $PKG_DIR/usr/share/doc/ffmpeg
