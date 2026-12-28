---
title: "Read EPUB, TXT & PDF Books Aloud on iPhone — Offline Audiobook"
description: "Turn EPUB, TXT and text-layer PDF books into on-device speech on iPhone — system voices free, or a local AI voice pack. No account, no uploads."
---

# Offline Audiobook — Read Books Aloud on iPhone

**Last Updated:** December 28, 2026

Offline Audiobook reads your EPUB, TXT and text-layer PDF books aloud on iPhone, turning the text into speech entirely on the device.

- [Support & FAQ](support/)
- [Privacy Policy](privacy/)
- [Contact support](mailto:w4n9we1@gmail.com?subject=Offline%20Audiobook%20Support)

Import a book from Files or iCloud, and Offline Audiobook cleans the text, splits it into chapters and sentences, and reads it with your choice of two on-device engines: the iPhone's built-in system voices, or an optional AI narration pack. There is no account and no upload — only the files you choose are read, and the text never leaves the phone.

## Import your own books

- **EPUB** — chapters read from the EPUB spine and table of contents.
- **TXT** — UTF-8, UTF-16, GBK and GB18030 text files.
- **PDF with a text layer** — text extracted with PDFKit. Scanned PDFs with no text layer are detected and refused with a clear message (OCR is not included).
- Page headers, page numbers and footnotes are cleaned up before reading; text is split into short sentences and chapters are kept for navigation.
- Books are kept in the app's local library with title, author, chapter list, reading progress and a per-book resume position. Rename or remove books from the shelf at any time.
- MOBI and AZW3 are not supported.

## Listen in a focused reading view

- A sentence-by-sentence stage keeps the current sentence large and centred, with the surrounding sentences softly faded.
- Tap any sentence to jump there, drag the scrubber or step 15 seconds back and forward, and switch chapters from the chapter list.
- Playback continues in the background when the screen locks or you switch apps, so you can listen while commuting or before bed.
- Reading progress, current book and position are saved locally and restored on the next launch.
- The interface is in English in version 1.0, and books in English and Chinese are supported.

## Two on-device voice engines

**Standard** — free, default, zero download. Standard uses the iPhone's built-in system voices (English and Chinese are selected automatically from the book), needs no model or preparation step, and reads offline. Standard is fixed at 1× speed.

**Studio AI** — optional on-device AI narration using the Libra TTS 0.3B model running on the iPhone. To use it, download the Studio AI voice pack once (about 0.9 GB, 15 files) over the network; it is verified file by file with SHA-256, stored on the device and excluded from iCloud backup. Downloads prefer Wi‑Fi, resume after interruption, and need a cellular confirmation if you switch to cellular.

Once installed, Studio AI speaks entirely on the device, with no text sent to a server. The free tier includes the **Nina** voice at 1×. Pro unlocks all **8 voices** — Nina, Sofia, Aliya, Omar, Jon, Bob, Maya and Sam — and **0.5× to 3× speed** in 0.25× steps, with pitch preserved.

Two voices lets you compare Standard and Studio AI side by side using bundled sample passages in English, Chinese and Japanese — no download needed to hear what both engines sound like.

## Free and Pro

Free, as often as you like:

- Unlimited books on the shelf — adding books never hits a paywall
- Standard system-voice reading at 1×
- Download, verify and install the Studio AI voice pack
- Studio AI narration with Nina at 1×
- Built-in Standard vs Studio AI comparison samples

Pro is an in-app purchase sold through the App Store; the options and price are shown before you buy:

- All 8 Studio AI voices
- 0.5×–3× speed for Studio AI (0.25× steps, pitch-preserving)

## Private by design

- No account, no sign-up and no ads. Release builds use Google Firebase Analytics and Crashlytics to understand feature usage and fix crashes; Debug and Profile builds do not send this data.
- Your books, titles, reading progress and listening activity are not uploaded, and are never included in Firebase analytics or crash reports. Speech synthesis runs on the device — system voices for Standard, or the installed Core ML model for Studio AI.
- The app connects to the network only to download the optional Studio AI voice pack, to talk to RevenueCat and Apple's App Store for the Pro paywall, purchases and Restore Purchases, and — in Release builds — to send Firebase analytics and crash reports.
- Read the [Privacy Policy](privacy/) for everything stored on the device and what the voice-pack host, RevenueCat and Firebase process.

## Questions

**Does Offline Audiobook need an internet connection?**
No, not for reading or listening. Standard works with zero download, and Studio AI works offline once its voice pack is installed. Internet is needed for the optional 0.9 GB voice pack download needed by Studio AI, and for the Pro paywall, purchase and Restore Purchases. Release builds also use the network to send Firebase analytics and crash reports; see the [Privacy Policy](privacy/).

**Do I need Pro to download the Studio AI voice pack?**
No. Downloading and verifying the voice pack is free. Without Pro you can use Studio AI with the Nina voice at 1×; Pro unlocks the other seven voices and speed control from 0.5× to 3×.

**Which files can I import?**
EPUB, TXT (UTF-8, UTF-16, GBK, GB18030) and PDF files that contain a text layer. Scanned PDFs without a text layer are detected and not imported, because OCR is not included. MOBI and AZW3 are not supported.

**Does it upload my books or work as a cloud TTS service?**
No. Books are opened from the file you choose, parsed and stored in the app's local library, and read by engines running on the iPhone. No book text is sent to a TTS server. See the [Privacy Policy](privacy/).

**What devices does Offline Audiobook run on?**
Offline Audiobook is an iPhone app for iOS 18.2 or later. The interface is in English in version 1.0; English and Chinese books are supported for reading.

- [Support & FAQ](support/) · [Privacy Policy](privacy/) · [Contact support](mailto:w4n9we1@gmail.com?subject=Offline%20Audiobook%20Support)
