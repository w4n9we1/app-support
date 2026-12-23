---
title: "Slim Privacy Policy — HEIC to JPG & Video Compressor on iPhone"
description: "How Slim handles your photos and videos: HEIC to JPG and video compression run on your iPhone, nothing is uploaded. No account, no ads, no tracking."
---

# Slim Privacy Policy

**Effective date:** December 23, 2026
**Last Updated:** December 23, 2026

Slim is an iPhone app published by Lababacy (W4N9WE1). It converts HEIC photos to JPG and compresses videos to a target size. This policy describes what is processed, where it stays, and what leaves your phone.

**Short version:** your photos and videos are never uploaded. There is no Slim account and no Slim server. Conversion runs on your device. The only third parties involved in the app are Apple (payment and App Store services) and RevenueCat (purchase entitlement), as described below.

## 1. Photos and videos are processed on your device

- When you pick photos or videos, Slim uses Apple's system photo picker and copies the selected files into its own private app storage so it can read them and generate thumbnails. Your originals in the photo library are not modified or deleted.
- HEIC to JPG conversion, image re-encoding, video compression and thumbnails run **entirely on your device** using Apple's on-device frameworks (ImageIO and VideoToolbox/AVFoundation). There is no upload step for file contents.
- Results are written to Slim's local app storage. When "Save to Photos" is selected, the result is also written to the photo library with add-only permission. Nothing is sent anywhere unless you choose to share it through the system share sheet, and that destination's privacy policy governs it from there.
- Conversion and compression work without a network connection.

## 2. Data stored on your device

To provide its features, Slim keeps the following in the app's own private storage:

- **Imported copies of selected media** in `Application Support/slim_imports/`, with JPEG thumbnails.
- **Result files** (JPG photos, MP4 videos) and result thumbnails in the app's Documents folder, until you delete them, roll them back or delete the app.
- **A local library index** (`library.json`) recording the imported items' names, paths, sizes and technical metadata (dimensions, duration, frame rate, codec, HEIC flag, GPS-present flag, audio-present flag) and the items selected on the size wall. The GPS metadata itself is read from the file to show whether it has location data; it is not sent anywhere.
- **A local ledger** (`ledger.json`) recording conversion history: operation, input and output sizes, saved bytes, output path, thumbnail path, timestamps and whether a result was rolled back.
- **Temporary share images** (PNG) in the app's temporary directory when you make a share card or comparison image.
- **Local app state for the current session** such as the selected quality tier, target size, save destination and EXIF switches.

The app also ships with bundled sample media and sample ledger rows, shown as an example on first launch; those are demo data, not files from your library. Everything above belongs to Slim's app container on your device. Deleting the app removes it. Device backups may include app data according to your device and backup-provider settings.

Rolling back a ledger entry deletes only the result file; the original is kept.

## 3. Permissions and what they are used for

- **Photo library picker.** Selecting photos and videos uses Apple's system picker. Slim does not scan or browse your photo library in the background.
- **Photos — add only.** When you choose to save a result to the photo library, iOS asks for permission to add photos and videos. Slim uses it only to write the converted or compressed result; it never deletes or edits existing photos.
- **Share sheet.** Used only when you tap Share on a result or share card.

Slim requests no camera, microphone, location, contacts, calendar or notification access, and it does not ask for App Tracking Transparency permission.

## 4. What we do not collect

- No account, email address or sign-in.
- No advertising: the app contains no ads and no advertising SDK, and the advertising identifier (IDFA) is not used.
- No third-party analytics or crash-reporting SDK in this version.
- No upload of photos, videos, file names, file paths, EXIF or GPS metadata, conversion outputs or ledger data.
- No location data, contacts, contacts lists or health data.

Apple may collect optional crash reports and App Store analytics when you have enabled sharing with app developers in iOS settings; that is governed by [Apple's Privacy Policy](https://www.apple.com/legal/privacy/).

## 5. Purchases and RevenueCat

Slim is free to download. Slim Pro is sold through Apple In-App Purchases; the options and prices are shown in the app before you buy. Payments are processed entirely by Apple; we never receive or store your payment card details.

Entitlement is managed with **RevenueCat**. The app configures the RevenueCat SDK at launch and loads the paywall configuration, and it contacts RevenueCat and Apple when you open the paywall, buy, restore or refresh a purchase. Apple and RevenueCat may process purchase records, transaction information, entitlement and subscription status, a pseudonymous app user ID, IP address, and technical information about your device and the app (such as device model, OS version, app version and locale) to provide entitlement and Restore Purchases. RevenueCat never receives your photos, videos, file names, thumbnails, EXIF metadata or conversion results.

- [RevenueCat Privacy Policy](https://www.revenuecat.com/privacy/)
- [Apple Privacy Policy](https://www.apple.com/legal/privacy/)

If you contact support by email, we receive the message you write, your email address and anything you attach. Support messages stay in the support mailbox until they are no longer needed. Please do not attach a private photo or video unless you are comfortable sharing it.

## 6. Your choices

- Delete the app to remove Slim's local storage, including imported copies, results, the library index and the ledger.
- Use rollback in the ledger to delete a result while keeping the original.
- Results you saved to the photo library or shared elsewhere are yours to delete in those places.
- Manage or cancel any subscription in iOS Settings → your name → Subscriptions, or at [apps.apple.com/account/subscriptions](https://apps.apple.com/account/subscriptions).
- For privacy questions or to ask about an email you sent support, contact [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Slim%20Privacy%20Request).

## 7. Children

Slim does not knowingly collect personal information from children. The app has no account, no ads, no chat and no user-generated content sharing.

## 8. Changes to this policy

We may update this Privacy Policy from time to time. Changes will be posted on this page with an updated date.

## 9. Contact

Questions about this policy or the app:

- **Email:** [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Slim%20Privacy)

Read the [Support page](../support/) · Back to [Slim](../) · [All apps](../../)
