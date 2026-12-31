[app]

title = Ollie's Scrap Racers
package.name = olliesscrapracers
package.domain = com.wasindutech
source.dir = .
source.include_exts = py,png,wav,txt,json
version = 1.0.0

# Landscape game, full-screen immersive mode
orientation = landscape
fullscreen = 1

# Android 10 is API level 29. Target a modern SDK while retaining Android 10 support.
android.minapi = 29
android.api = 35
android.ndk = 27b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.permissions = VIBRATE

# python-for-android SDL2 backend for Pygame
requirements = python3,pygame
p4a.bootstrap = sdl2

# Build settings
p4a.branch = master
android.release_artifact = apk
android.debug_artifact = apk
log_level = 2

[buildozer]
log_level = 2
warn_on_root = 1
