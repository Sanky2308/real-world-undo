# Android camera connection check

This is a first hardware check using Meta's upstream CameraAccess sample. It is **not** the Real-World Undo app and does not answer questions about recordings.

## Before testing

- Pair Ray-Ban Meta Gen 2 glasses to the Samsung phone using the Meta AI app.
- Enable Developer Mode in Meta AI, and complete any install or upgrade shown for the glasses.
- Use the upstream [Android CameraAccess sample](https://github.com/meta/meta-wearables-dat-android/tree/main/samples/CameraAccess) and follow its current setup instructions. Meta's repository contains the SDK version and terms for that sample.
- The sample supports local developer mode; its Android SDK instructions describe using `mwdat_application_id=0` and `mwdat_client_token=0` for development builds. These are placeholders, not credentials. For other release channels consult Meta's documentation.

## On-device check

With an installed sample and connected glasses, open CameraAccess, grant the requested permissions, and choose **Connect** to complete registration via Meta AI. Return to the sample, start a session, then start preview. Confirm the phone shows what the glasses see. End the session when finished.

No successful device test has yet been recorded in this project. Hardware, Android OS, Meta AI app version, glasses firmware, permissions, and connectivity all affect results. For troubleshooting, consult [Meta's Android SDK repository](https://github.com/meta/meta-wearables-dat-android).
