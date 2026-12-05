# Real-World Undo

**What if you could rewind what you did in the physical world?**

Real-World Undo is an early-stage project for Ray-Ban Meta Gen 2 and Android. The goal: start a short recording while working on something, then ask questions like “Where did I put the second screw?” and see the moment that supports the answer.

## Status

This repository is an initial project foundation. The wearable app, automatic recording workflow, speech, and evidence viewer are not implemented yet. The local timeline prototype searches manually entered observations. A separate experimental script can send a selected MP4 to Meta's model for a question-answer test; it has not yet been tested against a live API account.

## Try the timeline prototype

Requires Python 3.10 or newer, with no extra packages:

```sh
python undo.py demo
python undo.py search "where did I put the second screw"
python -m unittest discover -s tests -v
```

`demo` writes sample observations to `data/session.json`. The search returns matching notes with timestamps, or explicitly reports no match. It is a simple keyword search, not a natural-language AI and not proof that an event occurred.

## Experimental Meta video analysis

Meta's [Model API](https://dev.meta.ai/docs/media-understanding) supports MP4 video questions using Muse Spark. It is separate from Meta's glasses developer toolkit. You need a Model API account, API key and any required billing setup. Review current [pricing](https://dev.meta.ai/docs/pricing-rate-limits) before use. Standard-mode `muse-spark-1.3` is selected; Meta says standard mode content is not used to train its models, unlike contributor mode.

In PowerShell, install the dependency and set the key in your own terminal. Keep the key out of chat, code, and GitHub:

```powershell
python -m pip install -r requirements.txt
$env:MODEL_API_KEY = 'paste-your-key-locally'
python meta_video.py data/cable-test.mp4 'Where did I put the cable?'
```

Running this command uploads the selected video to Meta and may incur API charges. It requests a one-hour file expiry and attempts to delete the uploaded file after the request, including on failure; if deletion fails, it prints the file ID for manual cleanup. These are API file controls, not a guarantee about all data retention. Check Meta's current terms. The answer and timestamp are model-generated estimates: inspect the recording to verify them. This experimental script does not yet display a supporting frame or connect to the phone.

## The planned demo

1. Start a session from the Android app and capture a short task with the glasses.
2. Stop capture. The app extracts time-stamped observations from selected frames.
3. Ask where an object was placed or what happened before an action.
4. Show an answer with a timestamp and the supporting frame; admit when evidence is missing.

The first target is a small, controlled tabletop task. Answers should never pretend to know about events outside the camera view.

## Android and wearable setup

The target is a Samsung Galaxy S25 FE paired with Ray-Ban Meta Gen 2. The planned integration uses Meta's [Wearables Device Access Toolkit for Android](https://github.com/meta/meta-wearables-dat-android), beginning with its CameraAccess sample and MockDeviceKit. See our [camera connection check](docs/android-camera-check.md). Meta's [developer documentation](https://wearables.developer.meta.com/docs/develop/dat/) describes project registration, permissions and device setup. SDK support and configuration should be verified on the actual phone and glasses.

Do not commit Meta client tokens, API keys, recordings, or personal data. Local data belongs in the ignored `data/` directory. Any future cloud processing must be clearly disclosed and user initiated.

## Project design

See [docs/plan.md](docs/plan.md) for the architecture, privacy decisions, milestones, and an end-to-end demo acceptance checklist.

This project is independent and is not affiliated with or endorsed by Meta.
