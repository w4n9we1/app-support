---
title: "Unzip Privacy Policy — RAR, 7Z & ZIP File Opener"
description: "How Unzip handles your files: archives are opened, extracted and repaired on your device and never uploaded. What the ad SDK, purchases and permissions actually do."
---

# Unzip Privacy Policy

**Last Updated:** December 13, 2026

Unzip is an iPhone and iPad app published by W4N9WE1. It opens, extracts, creates and repairs archive files on your device. This policy describes exactly what is processed, where it stays, and what leaves your phone.

**Short version:** your archives are not uploaded to us. There is no Unzip account and no Unzip server holding your files. We cannot read the files you open.

## 1. Data stored on your device

To provide its features, Unzip stores the following in the app's own storage:

- **Files you import or extract** — archives, extracted contents and their folder structure, held in the app's Documents folder so that they also appear in the Files app under "On My iPhone".
- **Vault items** — files you move into the Vault are encrypted on the device with AES-GCM, and the key is kept in the iOS Keychain (see Section 5).
- **Queue and history** — pending batch jobs, recent file references, and the last-used folder or view.
- **Preferences** — settings such as whether `__MACOSX` and `.DS_Store` entries are filtered, your chosen view style, app-lock state and consent choices.
- **Cached product information** — store prices loaded for the paywall.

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

The free tier shows advertising through Google AdMob: a banner on the archive browser, and a single interstitial after extracting an encrypted archive. Pro users see no ads, and no ad request is made for Pro users.

To ask for ad consent where the law requires it (for example in the EEA, the UK and Switzerland), Unzip uses Google's User Messaging Platform (UMP) before the first ad request. After that consent step the app may ask for App Tracking Transparency permission; if you allow it, the advertising identifier may be used for personalized advertising and measurement. Your consent choices are remembered on the device, and you can change the tracking permission at any time in iOS Settings → Privacy & Security → Tracking.

Google may process device and app information, IP address (which can be used to estimate a coarse location), advertising identifiers, consent choices, and ad interaction data, depending on your region, your consent and your platform settings. Ad requests never include the names or contents of your files. Declining personalized advertising does not disable any file feature — at most it changes which ads you see. Unzip does not sell personal information.

- [Google Privacy & Terms](https://policies.google.com/privacy)
- [How Google uses information from apps that use its services](https://policies.google.com/technologies/partner-sites)
- [Google advertising technologies](https://policies.google.com/technologies/ads)

## 5. App lock and Vault

The app lock asks for Face ID, Touch ID or your device passcode before showing anything inside the app. The Vault is a separate area: items you move there are encrypted with AES-GCM while they are written, and the key lives in the Keychain rather than in app storage. Neither feature sends anything off the device, and neither is a substitute for your device passcode — if the device itself is unlocked and handed to someone, the lock is the only barrier you have.

## 6. Analytics and crash reports

This build does not include a third-party analytics or crash-reporting SDK. If a future version adds Firebase Analytics or Crashlytics, it would record app-level actions (for example "archive opened", "extraction finished"), app version, device model, iOS version and a pseudonymous installation identifier, and would not record file names, file paths, archive contents or extracted content. This policy will be updated before such a version ships.

## 7. Purchases

Unzip Pro is bought through the App Store. Apple processes the payment and the transaction; Unzip never receives or stores your payment card number or bank details.

In this version your Pro state is kept on your device, and no purchase or entitlement information is sent to us. If a later version adds RevenueCat to validate entitlements and support Restore Purchases across devices, RevenueCat would receive a pseudonymous app user ID, product and transaction information, entitlement status and technical app and device information — never your files or their contents. This policy will be updated before that version ships.

- [Apple Privacy Policy](https://www.apple.com/legal/privacy/)
- [RevenueCat Privacy Policy](https://www.revenuecat.com/privacy/)

## 8. Feedback and support

If you email support, we receive the message you write, your email address and anything you attach. Please do not attach an archive or a document you would not want a stranger to read; a screenshot of the error is enough. Support messages stay in the support mailbox until they are no longer needed.

## 9. Retention and deletion

- Files, Vault items, queue state and preferences remain on your device until you delete them or delete Unzip. Settings → Clear conversions removes converted output; other files are removed by deleting them in the library, or by deleting the app.
- Purchases and entitlement records are retained by Apple under Apple's policies, because they are financial records.
- Anything you exported, shared, transferred to a computer or included in a device backup is controlled by you and by the destination you chose. We cannot delete it for you, and we cannot recover a file you deleted.

To ask a question about data associated with your support email, write to [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Request). Data held only on your device cannot be deleted remotely by us.

## 10. Children's privacy

Unzip is not directed to children under 13, or the minimum age required by local law, and we do not knowingly collect personal information from children.

## 11. International processing

Google, Apple and any cloud provider you connect may process information in countries or regions other than where you live, under their own terms and safeguards. Unzip itself has no server and transfers no file content to us.

## 12. Changes to this policy

We may update this Privacy Policy when Unzip's features, providers or legal requirements change. The latest version is published on this page with a revised update date, and material changes are described in the app's release notes.

## 13. Contact

Questions about this policy: [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Question).

- [Support](../support/) · [Terms of Use](../terms/)
