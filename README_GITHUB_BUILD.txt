OLLIE'S SCRAP RACERS — AUTOMATIC ANDROID APK BUILD

This project includes a GitHub Actions workflow that attempts to compile the Android APK in GitHub's cloud runner. No Ubuntu, WSL, Android SDK, or terminal is needed on your own device.

ONE-TIME SETUP (GitHub website)
1. Sign in to GitHub and create a NEW empty repository. Do not add a README, .gitignore, or license during creation.
2. Open the new repository and choose Add file -> Upload files.
3. Upload the CONTENTS of this project folder, including the hidden .github folder. The .github/workflows/build-android.yml file is essential. If the website's upload page does not show hidden folders, create the workflow file in the repository using Add file -> Create new file and name it exactly:
   .github/workflows/build-android.yml
   Then copy its contents from this project.
4. Commit the uploaded files to the main branch.
5. Open the repository's Actions tab. Select "Build Ollie's Scrap Racers APK" and choose Run workflow if it has not started automatically.
6. Wait for the workflow to finish. If it succeeds, open that workflow run and download the artifact named "Ollies-Scrap-Racers-Android-APK". The downloaded ZIP contains the APK.

IMPORTANT
- This is an automated build setup, NOT a prebuilt APK. The APK is created only after GitHub runs the workflow successfully.
- GitHub account sign-in and uploading the project are still required. Do not share your password or private account details with anyone.
- If the build fails, open the failed workflow run and share the error log (remove any private information). The Buildozer/Pygame Android build may need compatibility fixes; success is not guaranteed until the cloud build completes.
- This workflow builds a debug APK for testing, not a Play Store release.
