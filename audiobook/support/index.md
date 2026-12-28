---
title: "Offline Audiobook Support — Read EPUB, TXT & PDF Books Aloud on iPhone"
description: "Help for Offline Audiobook on iPhone: EPUB, TXT and PDF import, Standard vs Studio AI voices, voice pack download, Pro and restoring a purchase."
---

# Offline Audiobook Support

**Last Updated:** December 28, 2026

Offline Audiobook reads your EPUB, TXT and text-layer PDF books aloud on iPhone with two on-device engines: iOS system voices (Standard) and an optional local AI voice pack (Studio AI).

- [Privacy Policy](../privacy/)
- [Contact support](mailto:w4n9we1@gmail.com?subject=Offline%20Audiobook%20Support)

## Frequently asked questions

### Which book formats can I import?

- **EPUB** (chapters from the spine and table of contents)
- **TXT** (UTF-8, UTF-16, GBK and GB18030)
- **PDF with a text layer** (text extracted on-device)

Scanned PDFs that have no text layer are detected and refused with a "No text layer" message — OCR is not included in version 1.0. MOBI and AZW3 files are not supported; convert them to EPUB first. The interface is in English in version 1.0, and English and Chinese books are supported for reading.

### What is the difference between Standard and Studio AI?

**Standard** uses the iPhone's built-in system voices. It is the default, needs no download, selects an English or Chinese voice from the book's language, and reads offline. Standard is fixed at 1× speed.

**Studio AI** is on-device AI narration from the Libra TTS 0.3B model. It needs the optional Studio AI voice pack (about 0.9 GB) downloaded once and installed on the phone. After that it reads offline, with no text sent to a server. Free includes the Nina voice at 1×; Pro unlocks all 8 voices and 0.5×–3× speed.

### How does the Studio AI voice pack download work?

Open the voice pack/download screen and tap Download. The pack is about 0.9 GB (15 files) and is downloaded over HTTPS, verified file by file with SHA-256, and installed on the device. Before it starts, the app checks for at least about 2.1 GB of free space (download plus verification). Downloads prefer Wi‑Fi; on cellular the app asks for confirmation first. You can pause, resume or retry — partial bytes are kept and resumed. The installed pack is excluded from iCloud backup. Standard keeps working while the pack downloads, and you can remove the pack later from Settings; removing it switches back to Standard.

### The voice pack download is stuck or failed.

Check that the device has a network connection, that you confirmed cellular download if you are not on Wi‑Fi, and that at least about 2.1 GB of storage is free. Return to the download screen and tap Resume or Try again. If verification fails, the app reports the pack needs repair and offers Re-download. If the download still does not start, contact support with your iOS version, device model and the message shown on screen.

### What is free and what is Pro?

Free: unlimited books on the shelf, Standard system-voice reading at 1×, downloading and installing the Studio AI voice pack, Studio AI with the Nina voice at 1×, and the built-in Standard vs Studio AI comparison samples.

Pro unlocks all 8 Studio AI voices — Nina, Sofia, Aliya, Omar, Jon, Bob, Maya and Sam — and speed control for Studio AI from 0.5× to 3× in 0.25× steps. Pro is available as an auto-renewing monthly subscription or a one-time lifetime purchase; the options and price are shown in the app before you buy. There is no free trial and no advertising.

### How do I restore a purchase?

Open the paywall — for example, tap a locked Pro voice or the speed lock, or open Settings → Plan — and tap **Restore Purchases**. Make sure the device has a network connection and you are signed in to the same Apple Account that made the purchase. Reinstalling the app is free, and your purchase is tied to your Apple Account. If Pro still does not unlock, email support with your App Store order information.

### How do I manage or cancel a subscription?

Apple bills and manages any subscription. Manage or cancel it in iOS Settings → your name → Subscriptions, or at [apps.apple.com/account/subscriptions](https://apps.apple.com/account/subscriptions). Cancelling stops the next renewal; the current period runs to its end. Refunds are handled by Apple at [reportaproblem.apple.com](https://reportaproblem.apple.com).

### Does Offline Audiobook upload my books or need internet?

No upload: your books, titles, reading progress and listening activity stay on the phone. Standard works offline with no download, and Studio AI works offline once its voice pack is installed. Internet is needed to download the optional Studio AI voice pack and to load the Pro paywall, buy Pro or restore a purchase through RevenueCat and the App Store. Release builds also send limited Firebase Analytics and Crashlytics data over the network; it never includes your books, titles, reading progress or listening activity. See the [Privacy Policy](../privacy/).

### Where is my library saved? What happens if I delete the app?

Your imported books' cleaned text, shelf, reading progress and settings are stored in the app's local library on this iPhone. Deleting the app removes that library, your settings and any installed voice pack from the device; original book files you picked from Files remain where they were. Reinstalling starts with the bundled sample books. Device backups may include app data according to your iCloud/iTunes backup settings (the installed voice pack is excluded from backup).

### Audio stopped when a call came in, or after the app was in the background.

When iOS interrupts audio (for example a phone call or headphones unplugged), playback pauses; return to Offline Audiobook and tap play to continue from the same sentence. Playback is designed to continue in the background with the screen locked, subject to iOS audio session rules. If the app was force-quit, reopen it and resume from your saved position.

### How do I report a bug or request a feature?

Email <w4n9we1@gmail.com>. Please include the Offline Audiobook version (1.0.0 at launch), your iOS version, your device model, the book format you were using, the steps you took, and what happened on screen. Do not attach a book file unless you are comfortable sharing it — a description or a screenshot is usually enough.

## Contact

Still stuck, or want to suggest a feature?

[Email the developer](mailto:w4n9we1@gmail.com?subject=Offline%20Audiobook%20Support) — most replies within 1–2 business days.

Read the [Privacy Policy](../privacy/) · Back to [Offline Audiobook](../) · [All apps](../../)
