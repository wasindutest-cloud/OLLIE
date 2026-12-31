OLLIE'S SCRAP RACERS — ANDROID 10 BUILD PROJECT

What this project contains
- main.py: game source with your six supplied assets embedded in the source.
- buildozer.spec: Buildozer/python-for-android configuration.
- Android minimum API: 29 (Android 10).
- Landscape, full-screen.
- Save data is redirected to Android's private app storage.

IMPORTANT
This is a prepared Android build project, not a compiled APK. Building an APK
requires the Android SDK/NDK, Gradle, Buildozer and python-for-android. Those
toolchains are not available in this chat runtime, so no APK has been compiled
or device-tested here.

Build on Ubuntu 22.04/24.04 or WSL2 Ubuntu:
1. Install system dependencies:
   sudo apt update
   sudo apt install -y git zip unzip openjdk-17-jdk python3-pip python3-venv \
       build-essential autoconf libtool pkg-config zlib1g-dev libncurses5-dev \
       libncursesw5-dev libtinfo6 cmake libffi-dev libssl-dev

2. In this project directory, create and activate a virtual environment:
   python3 -m venv .venv
   source .venv/bin/activate
   pip install --upgrade pip setuptools wheel
   pip install buildozer cython

3. Build a debug APK:
   buildozer android debug

4. The APK should be created in:
   bin/

5. Copy the APK to your Android phone and install it. Android may ask you to
   allow installation from that file manager.

If the build fails at the pygame recipe stage:
- Do not change the game to Kivy. First check the python-for-android log for
  the exact pygame recipe/build error.
- The Pygame Android recipe availability/version can vary with p4a branch.
- Send the full final error section so the recipe and requirements can be fixed.

Release signing:
A debug APK is suitable for local testing. A distributable release APK needs
a private signing key and release signing configuration. Do not share your
keystore or passwords.
