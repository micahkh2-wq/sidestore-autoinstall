# SideStore that keeps an app up to date by itself

A changed copy of [SideStore](https://github.com/SideStore/SideStore), for apps that you build yourself. It is not made
or supported by the SideStore team. This repository holds the changes, as patches, and a workflow that downloads
SideStore's own code, applies them and builds `SideStore.ipa`.

It adds two things:

- **Updates without a tap.** An app can ask, once, to be kept up to date. SideStore then checks for a new build every
  minute, installs it, and opens the app again if it was running. It signs in to your Apple ID again when that is needed,
  and renews your apps before they expire.
- **Apple Watch apps.** SideStore can't install an app that contains one
  ([issue 1830](https://github.com/SideStore/SideStore/issues/1830)). This copy can.

## How an app uses the updates

1. The app opens `sidestore://autoupdate?app=<bundle ID as installed>&feed=<https address>&token=<secret>`.
   SideStore asks you whether that is all right.
2. Every minute, SideStore sends the feed a POST with `{"build": 27}` (the installed one) and the header
   `X-Update-Token`. The feed answers `{}`, or `{"build": 28, "url": "https://…/28.ipa"}`.
3. Right before the app is replaced, SideStore sends the Darwin notification `<bundle ID>.update.prepare`. The app turns
   its microphone off and answers `<bundle ID>.update.ready`, or `….busy` to be asked again later. iOS doesn't replace an
   app that is recording. `….update.ping` asks whether the app is running, and it answers `….update.here`.
   `….update.cancel` means that the update didn't happen.

Only a newer version of that same app is ever installed.

SideStore has to be running, so don't swipe it away, and open it once after a restart. LocalDevVPN has to be on, and the
iPhone on Wi-Fi. When the app is running and the iPhone is locked, the update waits until you unlock it, because iOS
doesn't let an app be opened again before that.

## The patches

| Patch | Applies to | What it does |
| --- | --- | --- |
| `idevice.patch` | SideStore/idevice | Asks the paired Watch who it is, and installs an app on it |
| `SideSign.patch` | SideStore/SideSign | Registers and signs the Watch app as a Watch app. Also fixes Apple sign-in, including the two-factor code, to match iloader |
| `minimuxer.patch` | SideStore/minimuxer | Passes those calls on to the app, and opens an installed app |
| `SideStore.patch` | SideStore/SideStore | Uses all of it, and adds the updates (`SideStore/Core/AutoUpdate`) |

To move to a newer SideStore, change the commits at the top of `.github/workflows/build.yml`.

The Watch part of `idevice.patch` is based on WatchBridge (MIT). The app name headers in `SideSign.patch` are from
SideStore/SideSign pull request 15. SideStore is licensed under AGPL-3.0, and so are these changes.
