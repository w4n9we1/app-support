---
title: "Offline Audiobook Privacy Policy — On-Device Book Reading on iPhone"
description: "How Offline Audiobook handles your books: EPUB, TXT and PDF text is read aloud on your iPhone and never uploaded. No account, no ads, no tracking."
---

# Offline Audiobook Privacy Policy

**Effective date:** December 23, 2026
**Last Updated:** December 23, 2026

Offline Audiobook is an iPhone app published by Lababacy (W4N9WE1). It reads your EPUB, TXT and text-layer PDF books aloud using on-device speech engines — iOS system voices (Standard) or an optional on-device AI voice pack (Studio AI). This policy describes what is processed, where it stays, and what leaves your phone.

**Short version:** your books are never uploaded and there is no Offline Audiobook account or server for your reading data. Reading and speech synthesis run on your device. The only network connections are the optional Studio AI voice-pack download, and RevenueCat and Apple for the Pro paywall, purchases and Restore Purchases.

## 1. Books are processed and stored on your device

- When you import a book, the app opens the file you choose with Apple's system document picker and reads it. It does not scan or browse other files in the background.
- Offline Audiobook parses the book (EPUB, TXT or text-layer PDF), cleans headers and footnotes, splits it into chapters and sentences, and stores the cleaned text and metadata in its local library — `Documents/library.json` inside the app's container. It does not upload the book or its text anywhere.
- Speech synthesis runs entirely on the device: Standard uses the iPhone's built-in system voices; Studio AI uses the installed on-device Core ML model. No text is sent to a text-to-speech server or cloud service.
- The original book file remains where you chose it (for example in Files or iCloud Drive); Offline Audiobook does not modify it.

## 2. The optional Studio AI voice pack download

Studio AI needs a one-time download of the voice pack (about 0.9 GB, 15 model files). The download is optional — Standard works with no download, and the built-in comparison samples are bundled in the app.

- When you start a pack download, the app makes HTTPS requests to a content delivery host for the pack files, resuming with HTTP Range requests if interrupted. As with any download, that host receives standard network request information such as your IP address, request time, requested file paths and standard HTTP/device headers. It does not receive your books, book text, reading progress or listening activity.
- Downloaded files are verified file by file with SHA-256 and installed into `Application Support/studio_model`. The installed voice pack is marked excluded from iCloud backup. Partial downloads are kept in `Application Support/studio_pack_download` so they can resume.
- Downloads prefer Wi‑Fi. On cellular, the app asks for your confirmation before using cellular data. Before downloading, the app checks free disk space.
- Once the pack is installed, Studio AI works offline without a network connection.

## 3. Data stored on your device

To provide its features, Offline Audiobook keeps the following in the app's private storage:

- **Book text and metadata** in `Documents/library.json`: the cleaned chapter and sentence text and timing, title, author, language, format, file name, file size, the source file path you picked, import summary, chapter list, and per-book reading progress (sentence, position, chapters listened).
- **Settings** in the same file: plan status, selected voice, speed, selected engine, voice pack version, system-voice preference, whether the Studio AI invitation was seen, and pronunciation dictionary entries and count.
- **The installed Studio AI voice pack** (about 0.9 GB) in `Application Support/studio_model`, if you choose to download it.
- **Partial voice-pack downloads** in `Application Support/studio_pack_download` until completed or removed.
- **Temporary comparison clips** copied to the app's temporary directory when you play the bundled Standard vs Studio AI samples, and temporary files used during PDF import.

Everything above belongs to Offline Audiobook's app container on your device. Deleting the app removes it. Device backups may include app data according to your device and backup-provider settings (the installed voice pack is excluded from iCloud backup). Original book files remain in their original locations.

## 4. Permissions and what they are used for

- **Document picker (Files / iCloud Drive).** Used only to open the book file you choose. Offline Audiobook has no photo, camera, microphone, contacts, calendar, location or notification permission, and does not ask for App Tracking Transparency permission.
- **Background audio.** The app declares the audio background mode and uses an audio playback session so reading can continue while the screen is locked or you switch apps. It does not record audio.

## 5. What we do not collect

- No account, email address or sign-in.
- No advertising: the app contains no ads and no advertising SDK, and the advertising identifier (IDFA) is not used.
- No third-party analytics or crash-reporting SDK in this version.
- No upload of book files, book text, titles, reading progress, pronunciation dictionary entries, listening history or voice-pack requests containing book data.
- No location data, contacts, photos or health data.

Apple may collect optional crash reports and App Store analytics when you have enabled sharing with app developers in iOS settings; that is governed by [Apple's Privacy Policy](https://www.apple.com/legal/privacy/).

## 6. Purchases and RevenueCat

Offline Audiobook is free to download. Pro is sold through Apple In-App Purchases; the options can include an auto-renewing monthly subscription and a one-time lifetime purchase, and the options shown in the app at the time you buy apply. Payments are processed entirely by Apple; we never receive or store your payment card details.

Entitlement is managed with **RevenueCat**. The app configures the RevenueCat SDK at launch and loads the paywall configuration, and it contacts RevenueCat and Apple when you open the paywall, buy, restore or refresh a purchase. Apple and RevenueCat may process purchase records, transaction information, entitlement and subscription status, a pseudonymous app user ID, IP address, and technical information about your device and the app (such as device model, OS version, app version and locale) to provide entitlement and Restore Purchases. RevenueCat never receives your books, book text, audio, listening progress or voice-pack downloads.

- [RevenueCat Privacy Policy](https://www.revenuecat.com/privacy/)
- [Apple Privacy Policy](https://www.apple.com/legal/privacy/)

If you contact support by email, we receive the message you write, your email address and anything you attach. Support messages stay in the support mailbox until they are no longer needed. Please do not attach a book file unless you are comfortable sharing it.

## 7. Your choices

- Delete the app to remove its local storage, including your library, reading progress, settings and any installed voice pack.
- Remove the Studio AI voice pack from Settings while keeping your library and reading progress.
- Original book files remain in Files/iCloud Drive; manage them there.
- Manage or cancel your subscription in iOS Settings → your name → Subscriptions, or at [apps.apple.com/account/subscriptions](https://apps.apple.com/account/subscriptions).
- For privacy questions or to ask about an email you sent support, contact [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Offline%20Audiobook%20Privacy%20Request).

## 8. Children

Offline Audiobook does not knowingly collect personal information from children. The app has no account, no ads, no chat and no user-generated content sharing.

## 9. Changes to this policy

We may update this Privacy Policy from time to time. Changes will be posted on this page with an updated date.

## 10. Contact

Questions about this policy or the app:

- **Email:** [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Offline%20Audiobook%20Privacy)

Read the [Support page](../support/) · Back to [Offline Audiobook](../) · [All apps](../../)
