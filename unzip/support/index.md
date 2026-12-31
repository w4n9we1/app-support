---
title: "Unzip Support & FAQ — RAR, 7Z & ZIP File Opener"
description: "Help for Unzip on iPhone and iPad: archives that will not open, password-protected archives, split volumes with a missing part, damaged archives, and where extracted files go."
---

# Unzip Support

**Last Updated:** December 31, 2026

Unzip opens, extracts, creates and repairs ZIP, RAR, 7Z, TAR and other archives on iPhone and iPad.

- [Privacy Policy](../privacy/)
- [Terms of Use](../terms/)
- [Contact support](mailto:w4n9we1@gmail.com?subject=Unzip%20Support)

## Support FAQ

**Q: An archive will not open. What should I try first?**
A: Check the file size against what the sender intended — a download that stopped early is the most common cause, and the archive is then truncated rather than unreadable. Open it in Unzip anyway: the app reports what it could read (unexpected end of data, a damaged central directory, a missing volume) instead of a generic failure, and the damaged-archive scan shows what is salvageable before you commit to anything. If the archive was produced by a tool that writes a variant the format has no name for, send us the error text and the tool name — not the file.

**Q: How do I open a password-protected archive?**
A: Tap the archive, enter the password when asked. If the password is wrong, Unzip says so plainly rather than producing an empty folder. Unzip does not crack, guess or bypass passwords — if you do not have the password, the contents stay closed.

**Q: It is a split / multi-volume archive and one part is missing.**
A: Pick the first volume (`.zip`, `.001`, `.part1.rar`) and Unzip finds the rest and tells you how many volumes it expects. If a volume is missing, it names the one it needs — for example `backup.7z.004` — instead of failing mid-extraction. Re-download that part and try again; volumes from a different set cannot be mixed.

**Q: Where did my extracted files go?**
A: Check the destination in Settings → Extract to. Extraction goes to the Library (the app's Documents folder) by default, or to On My iPhone or iCloud Drive through the system Files picker; the result screen shows where the files were saved. If extraction fails or the device runs out of space, Unzip reports the failure in the app — free some space and try again.

**Q: Does Unzip have a subscription or in-app purchase?**
A: No. This version of Unzip does not show a paywall and does not sell a subscription or any in-app purchase. Every feature is available without payment, and there is no purchase, upgrade or restore button in the app. If a later version offers paid features, they will be shown in the App Store listing before you buy.

**Q: Does Unzip upload my files?**
A: No. Extraction, compression, encryption, repair, preview and playback all happen on your device, and the app has no server of its own. Files you save to On My iPhone or iCloud Drive go only where you choose in the system Files picker; Unzip does not connect to cloud accounts. See the [Privacy Policy](../privacy/).

**Q: Does Unzip show ads?**
A: No. This version of Unzip does not display advertising and does not start an advertising SDK. Unzip asks for tracking permission only to gate and measure analytics; you can change or revoke it at any time in iOS Settings → Privacy & Security → Tracking, and declining never disables a file feature.

**Q: How do I delete my files and the app's data?**
A: Files stored by Unzip live in its Documents folder, visible in the Files app under On My iPhone → Unzip; delete them there. Deleting the app removes everything it stored, including preferences. Copies you exported or saved to another location are outside the app and controlled by you and that location.

## Contact

Still stuck, or want a format or a feature added?

[Email the developer](mailto:w4n9we1@gmail.com?subject=Unzip%20Support) — most replies within 1–2 business days. Include your iOS version, the app version shown at the bottom of Settings, and the exact error text. Never send us a file you do not want a stranger to read.

Back to [all apps](../).
