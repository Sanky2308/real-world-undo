# Project plan

## Target experience

During a user-started session, capture a small tabletop task on Ray-Ban Meta Gen 2 through an Android companion app. After the session, answer a question using time-stamped visual evidence, with a way to inspect the relevant frame or clip.

## Proposed pipeline

Glasses → Android DAT camera session → user-controlled local recording → selected time-stamped frames → observation index → question and evidence retrieval → answer with timestamps on the phone or audio.

The exact recording, audio, background and permission behavior must be validated with the installed SDK and actual device. A language or vision model is not chosen yet. If a cloud model is used, explicitly explain which data leaves the device and require the user's action to submit it.

## Milestones

1. **Foundation:** establish the project, a small offline evidence timeline, and an honest demo of what it can and cannot do. (Current.)
2. **Device connection:** run Meta's Android CameraAccess sample and its mock device. Enable developer mode, register the app, and verify preview and capture on the actual glasses.
3. **Session recording:** create the Android app with explicit start and stop controls, visible session state and local deletion. Ensure shutdown and errors are handled.
4. **Evidence index:** sample timestamped frames from a short session; generate observations and preserve references to their source frames. Evaluate blind spots and missed events.
5. **Questions:** retrieve supporting moments, answer only when evidence is sufficient, and let users inspect the source. Add speech only after text works.
6. **Demo:** test a scripted tabletop scenario and capture an honest short walkthrough, clearly showing uncertainty and limitations.

## Acceptance checklist for the first wearable demo

- A user explicitly starts and stops the capture.
- A short recording is kept locally and the user can delete the session and its derived data.
- For a scripted tabletop task, the user can ask where an object was placed and see a timestamped supporting frame.
- The app acknowledges missing or uncertain evidence, including events that occurred outside the camera view.
- An end-to-end run is checked on the Samsung phone and Gen 2 glasses; mock tests alone do not count as hardware validation.

## Privacy and boundaries

Recording may capture other people and sensitive environments. Make capture visible, respect participants' consent, and avoid recording credentials and private material. Keep secrets out of source control. This is an assistive prototype, not a safety-critical record or proof of events.
