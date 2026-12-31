---
title: "Unzip Privacy Policy — RAR, 7Z & ZIP File Opener"
description: "How Unzip handles your files: archives are opened, extracted and repaired on your device and never uploaded. What the consent gate, analytics, crash reports and the RevenueCat SDK actually do."
---

# Unzip Privacy Policy

**Last Updated:** December 31, 2026

Unzip is an iPhone and iPad app published by W4N9WE1. It opens, extracts, creates and repairs archive files on your device. This policy describes exactly what is processed, where it stays, and what leaves your phone.

**Short version:** your archives are not uploaded to us. There is no Unzip account and no Unzip server holding your files. We cannot read the files you open.

## 1. Data stored on your device

To provide its features, Unzip stores the following in the app's own storage:

- **Files you import or extract** — archives, extracted contents and their folder structure, held in the app's Documents folder so that they also appear in the Files app under "On My iPhone".
- **Vault items** — files you move into the Vault are encrypted on the device with AES-GCM, and the key is kept in the iOS Keychain (see Section 5).
- **Queue and history** — pending batch jobs, recent file references, and the last-used folder or view.
- **Preferences** — settings such as whether `__MACOSX` and `.DS_Store` entries are filtered, your chosen view style, app-lock state and consent choices.
- **Cached product information** — offering and entitlement data read by the RevenueCat SDK.

Everything above belongs to the app container on your device. Deleting an imported copy inside Unzip removes the app's copy and leaves the original wherever you picked it from. Deleting Unzip removes what it stored. Device backups may include app data according to your device and backup-provider settings.

## 2. Files never leave your device

Archive parsing, extraction, compression, encryption, filename-encoding repair, damaged-archive recovery, the converters and media playback all run locally, using a native engine built into the app (unrar, libarchive, 7-Zip, LAME). Unzip has no backend service and no upload path for file contents.

Two features copy data between devices, and both stay under your control:

- **Wi-Fi transfer** runs a temporary web server inside the app on your local network (`_http._tcp`, visible only on your own Wi-Fi) so a computer can send or receive files. It is started when you ask for it and stops when you stop it. Nothing is routed through us.
- **A connected cloud account** — if you connect Dropbox, Google Drive or OneDrive, or pick from iCloud Drive, the app talks to that provider directly under your own account. Unzip does not proxy, copy or relay those files to any server of ours. Tokens for a connected account are stored on your device.

If you use the system share sheet or "Open in", the file goes where you send it, and that destination's privacy policy governs it from there.

## 3. Permissions and what they are used for

- **Files / document picker.** Reading and writing the files you choose. Unzip does not scan your storage in the background.
- **Photos.** Used when you pick images to import or convert (JPG/PNG to PDF, HEIC to JPG) and when you save a compressed photo or converted video back to your library.
- **Camera.** Used only when you scan a document into the library. Camera frames are processed on the device and are not uploaded.
- **Face ID / Touch ID.** Optional app lock and Vault unlock through Apple's LocalAuthentication. Biometric data stays in the Secure Enclave and is never available to Unzip.
- **Local network.** Used only while Wi-Fi transfer is running, so the app can advertise itself on your network and accept a connection from your computer.
- **Notifications.** Local notifications that report a finished batch or extraction. Scheduled on the device; there is no push server.
- **Background audio.** Playback of audio and video continues when you leave the app.

## 4. Advertising, consent and tracking

This version of Unzip does not display advertising and does not start an advertising SDK. Unzip does include Google's User Messaging Platform (UMP) and uses Apple's App Tracking Transparency (ATT) framework, but only to ask for and record your consent for the analytics described in Section 6.

UMP is used to request consent information and, where the law requires it (for example in the EEA, the UK and Switzerland), to show a consent form. After the UMP step the app may ask for App Tracking Transparency permission. Analytics collection is enabled only when the UMP consent state allows it and ATT tracking authorization is granted; if either is missing or denied, analytics collection stays off and every feature of Unzip still works.

Tracking authorization governs whether iOS permits the app to use the advertising identifier (IDFA) for measurement and analytics. This version makes no ad requests and does not use the advertising identifier for third-party advertising. The App Store privacy label for this version declares tracking on that basis. Your choices are remembered on the device; you can change or revoke tracking authorization at any time in iOS Settings → Privacy & Security → Tracking. Where UMP requires a privacy options form, you can reopen it from the Library menu under "Privacy options".

Google may process device and app information, IP address (which can be used to estimate a coarse location), consent choices and app interaction data in connection with UMP and Firebase Analytics, depending on your region, your consent and your platform settings. Neither UMP nor analytics includes the names or contents of your files. Declining does not disable any file feature. Unzip does not sell personal information.

- [Google Privacy & Terms](https://policies.google.com/privacy)
- [How Google uses information from apps that use its services](https://policies.google.com/technologies/partner-sites)

## 5. App lock and Vault

The app lock asks for Face ID, Touch ID or your device passcode before showing anything inside the app. The Vault is a separate area: items you move there are encrypted with AES-GCM while they are written, and the key lives in the Keychain rather than in app storage. Neither feature sends anything off the device, and neither is a substitute for your device passcode — if the device itself is unlocked and handed to someone, the lock is the only barrier you have.

## 6. Analytics and crash reports

This version includes Google Firebase Analytics and Firebase Crashlytics.

**Firebase Analytics.** Collection is off until the consent gate in Section 4 is satisfied: the UMP consent state must allow it and ATT tracking authorization must be granted. Once enabled, Unzip records a fixed list of app-level events — for example app opened, onboarding steps, archive opened, extraction completed or failed, archive created, conversion completed, preview or reader opened, search completed, Wi-Fi transfer, Vault and app-lock actions, filename repair, archive rescue, import and compression, feedback and support-email actions, and review-prompt outcomes. Event parameters are limited to enumerated values and bucketed counts: page or gate, archive format, tool or kind, item-count bucket, source, and outcome or failure reason. Unzip also sets two enumerated user properties: `first_format` (the format of the first archive or file opened) and `plan` (free, or pro when a store entitlement is active). Firebase records app version, device model, iOS version, IP address and a pseudonymous Firebase installation identifier. Unzip never records file names, file paths, archive entry names, archive contents, extracted or converted content, search terms or an account identity (there is no account).

**Firebase Crashlytics.** Crash reports are sent through Firebase Crashlytics whenever Firebase is configured, and include crash stack traces, app version, device model, iOS version and a Firebase installation identifier. Non-fatal error reports carry a short enumerated context label (for example `extract`, `selective_extract` or `batch_extract`) and never file names, paths or file contents. Crashlytics starts at launch and is not gated by the analytics consent switch or ATT permission, so crash reports can be sent even when analytics collection is off.

**Withdrawing consent and contact.** To stop analytics collection, turn off tracking authorization in iOS Settings → Privacy & Security → Tracking, or change your UMP choices through Library → ⋯ → "Privacy options" where your region requires that form. Collection stops as soon as either consent is withdrawn. Events already sent are pseudonymous and not linked to an account. For questions or requests about this data, email [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Request).

## 7. Purchases

This version of Unzip does not show a paywall and does not sell a subscription or any in-app purchase. All features are available without payment, and there is no purchase, upgrade or "Restore Purchases" button in the app. Unzip never receives or stores your payment card number or bank details; any payment for downloading the app is handled by Apple.

Unzip does include the RevenueCat SDK. It is initialized at launch and reads a pseudonymous app user ID, current offering (product and price) information and entitlement status from RevenueCat's servers to check whether a store entitlement is active. RevenueCat receives that pseudonymous app user ID and technical app and device information, never your files or their contents. This version presents no purchase screen and sends no purchase or restore actions. If a later version offers Pro, this policy will be updated before that version ships.

- [Apple Privacy Policy](https://www.apple.com/legal/privacy/)
- [RevenueCat Privacy Policy](https://www.revenuecat.com/privacy/)

## 8. Feedback and support

If you email support, we receive the message you write, your email address and anything you attach. Please do not attach an archive or a document you would not want a stranger to read; a screenshot of the error is enough. Support messages stay in the support mailbox until they are no longer needed.

## 9. Retention and deletion

- Files, Vault items, queue state and preferences remain on your device until you delete them or delete Unzip. Settings → Clear conversions removes converted output; other files are removed by deleting them in the library, or by deleting the app.
- Purchase and entitlement records, if any, are retained by Apple and RevenueCat under their own policies (Apple keeps App Store purchase records as financial records).
- Anything you exported, shared, transferred to a computer or included in a device backup is controlled by you and by the destination you chose. We cannot delete it for you, and we cannot recover a file you deleted.

To ask a question about data associated with your support email, write to [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Request). Data held only on your device cannot be deleted remotely by us.

## 10. Children's privacy

Unzip is not directed to children under 13, or the minimum age required by local law, and we do not knowingly collect personal information from children.

## 11. International processing

Google, Apple, RevenueCat and any cloud provider you connect may process information in countries or regions other than where you live, under their own terms and safeguards. Unzip itself has no server and transfers no file content to us.

## 12. Changes to this policy

We may update this Privacy Policy when Unzip's features, providers or legal requirements change. The latest version is published on this page with a revised update date, and material changes are described in the app's release notes.

## 13. Contact

Questions about this policy: [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Question).

- [Support](../support/) · [Terms of Use](../terms/)
