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

- **Files you import or extract** — archives imported into the Library, extracted contents saved to the Library and their folder structure, held in the app's Documents folder (visible in the Files app under "On My iPhone" → "Unzip").
- **Preferences** — settings such as the default compression level and archive format, the default extract/save destination (Library, On My iPhone or iCloud Drive), sort order, the diagnostics switch and consent choices.
- **Cached product information** — offering and entitlement data read by the RevenueCat SDK.

Everything above belongs to the app container on your device. Deleting a file stored by Unzip (for example in the Files app under On My iPhone → Unzip) removes the app's copy and leaves the original wherever you picked it from. Deleting Unzip removes what it stored. Device backups may include app data according to your device and backup-provider settings.

## 2. Files never leave your device

Archive parsing, extraction, compression, encryption, damaged-archive recovery, file preview and media playback all run locally, using a native engine built into the app (unrar, libarchive and 7-Zip). Unzip has no backend service and no upload path for file contents.

You can import files through the system Files picker. Archives you create and extracted contents sent to the Library are written directly into the app's Documents folder. When you choose On My iPhone or iCloud Drive as the destination, the app hands the result to the system Files picker (document picker) under your control: Unzip does not connect to Dropbox, Google Drive, OneDrive or any other cloud account, and it runs no server. If you save a file to iCloud Drive, Apple's iCloud terms and privacy policy govern that copy.

## 3. Permissions and what they are used for

- **Files / document picker.** Reading the files you choose in the system Files picker, and writing the files you extract, save or export. Unzip does not scan your storage in the background.

Unzip does not request access to Photos, Camera, Face ID, Local network or notifications in this version. Features that used those permissions are listed in Section 5.

## 4. Advertising, consent and tracking

This version of Unzip does not display advertising and does not start an advertising SDK. Unzip does include Google's User Messaging Platform (UMP) and uses Apple's App Tracking Transparency (ATT) framework, but only to ask for and record your consent for the analytics described in Section 6.

UMP is used to request consent information and, where the law requires it (for example in the EEA, the UK and Switzerland), to show a consent form. After the UMP step the app may ask for App Tracking Transparency permission. Analytics collection is enabled only when the UMP consent state allows it and ATT tracking authorization is granted; if either is missing or denied, analytics collection stays off and every feature of Unzip still works.

Tracking authorization governs whether iOS permits the app to use the advertising identifier (IDFA) for measurement and analytics. This version makes no ad requests and does not use the advertising identifier for third-party advertising. The App Store privacy label for this version declares tracking on that basis. Your choices are remembered on the device; you can change or revoke tracking authorization at any time in iOS Settings → Privacy & Security → Tracking, and a change made there takes effect on the next launch of Unzip (Section 6). Where UMP requires a privacy options form, you can reopen it from the Library menu under "Privacy options".

Google may process device and app information, IP address (which can be used to estimate a coarse location), consent choices and app interaction data in connection with UMP and Firebase Analytics, depending on your region, your consent and your platform settings. Neither UMP nor analytics includes the names or contents of your files. Declining does not disable any file feature. Unzip does not sell personal information.

- [Google Privacy & Terms](https://policies.google.com/privacy)
- [How Google uses information from apps that use its services](https://policies.google.com/technologies/partner-sites)

## 5. Features not included in this version

The following features that older builds or other versions described are not included in this version of Unzip: the Vault and app lock (Face ID / Touch ID), Wi-Fi transfer, connected cloud accounts (Dropbox, Google Drive, OneDrive), camera document scanning, photo import and media conversion (images to PDF, HEIC to JPG, video to MP3, PDF merge and split), filename-encoding repair, background audio, and local notifications. Unzip does not process or transmit data for any of them in this version. If a future version adds any of them, this policy will be updated before that version ships.

## 6. Analytics and crash reports

This version includes Google Firebase Analytics and Firebase Crashlytics.

**Firebase Analytics.** Collection is off until the consent gate in Section 4 is satisfied: the UMP consent state must allow it and ATT tracking authorization must be granted. Once enabled, Unzip records a fixed list of app-level events reached by this version's interface: app opened, opening a file or archive (`library_action`, open outcome), extraction completed or failed (`extraction_completed`, `extraction_failed`), archive creation settled (`archive_created`, with success, failed or cancelled outcome), search completed (`search_completed`), a document opened in the reader (`reader_opened`), media playback (`media_played`), damaged-archive scan or recovery (`rescue_completed`), feedback sent (`feedback_sent`), opening the support email option (`support_email_opened`), and a failure recorded for the failure-report list (`failure_reported`). Event parameters are limited to enumerated values and bucketed counts — for example archive format, item-count bucket, tool or kind, source, outcome, failure reason, and whether a short detail label is present (0 or 1). Unzip also sets one enumerated user property: `plan` (free, or pro when a store entitlement is active). Firebase records app version, device model, iOS version, IP address and a pseudonymous Firebase installation identifier. Unzip never records file names, file paths, archive entry names, archive contents, extracted content, search terms or an account identity (there is no account).

**Firebase Crashlytics.** Crash reports are sent through Firebase Crashlytics whenever Firebase is configured, and include crash stack traces, app version, device model, iOS version and a Firebase installation identifier. Crashlytics starts at launch and is not gated by the analytics consent switch or ATT permission, so a crash report can be sent even when analytics collection is off.

**Withdrawing consent and contact.** You can withdraw analytics consent in two ways. Changing your choices through Library → ⋯ → "Privacy options" (the UMP privacy options form, where your region requires one) stops analytics collection as soon as the form closes. Turning off tracking authorization in iOS Settings → Privacy & Security → Tracking stops analytics collection on the next launch of Unzip: the app reads the iOS tracking status at launch and does not re-check it while running. Events already sent are pseudonymous and not linked to an account. For questions or requests about this data, email [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Request).

## 7. Purchases

This version of Unzip does not show a paywall and does not sell a subscription or any in-app purchase. All features are available without payment, and there is no purchase, upgrade or "Restore Purchases" button in the app. Unzip never receives or stores your payment card number or bank details; any payment for downloading the app is handled by Apple.

Unzip does include the RevenueCat SDK. It is initialized at launch and reads a pseudonymous app user ID, current offering (product and price) information and entitlement status from RevenueCat's servers to check whether a store entitlement is active. RevenueCat receives that pseudonymous app user ID and technical app and device information, never your files or their contents. This version presents no purchase screen and sends no purchase or restore actions. If a later version offers Pro, this policy will be updated before that version ships.

- [Apple Privacy Policy](https://www.apple.com/legal/privacy/)
- [RevenueCat Privacy Policy](https://www.revenuecat.com/privacy/)

## 8. Feedback and support

If you email support, we receive the message you write, your email address and anything you attach. Please do not attach an archive or a document you would not want a stranger to read; a screenshot of the error is enough. Support messages stay in the support mailbox until they are no longer needed.

## 9. Retention and deletion

- Files saved to the Library remain in the app's Documents folder until you delete them there (for example in the Files app under On My iPhone → Unzip) or delete Unzip. Preferences remain until you delete the app.
- Purchase and entitlement records, if any, are retained by Apple and RevenueCat under their own policies (Apple keeps App Store purchase records as financial records).
- Anything you exported, saved to another location or included in a device backup is controlled by you and by the destination you chose. We cannot delete it for you, and we cannot recover a file you deleted.

To ask a question about data associated with your support email, write to [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Request). Data held only on your device cannot be deleted remotely by us.

## 10. Children's privacy

Unzip is not directed to children under 13, or the minimum age required by local law, and we do not knowingly collect personal information from children.

## 11. International processing

Google, Apple and RevenueCat may process information in countries or regions other than where you live, under their own terms and safeguards. Unzip itself has no server and transfers no file content to us.

## 12. Changes to this policy

We may update this Privacy Policy when Unzip's features, providers or legal requirements change. The latest version is published on this page with a revised update date, and material changes are described in the app's release notes.

## 13. Contact

Questions about this policy: [w4n9we1@gmail.com](mailto:w4n9we1@gmail.com?subject=Unzip%20Privacy%20Question).

- [Support](../support/) · [Terms of Use](../terms/)
