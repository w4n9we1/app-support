---
title: "Unzip Support & FAQ — RAR, 7Z & ZIP File Opener"
description: "Help for Unzip on iPhone and iPad: an archive that will not open, password-protected archives, split volumes with a missing part, gibberish file names, and restoring a purchase."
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
A: Tap the archive, enter the password when asked. Encrypted archives open in the free tier, with no advertisement. If the password is wrong, Unzip says so plainly rather than producing an empty folder. Unzip does not crack, guess or bypass passwords — if you do not have the password, the contents stay closed.

**Q: It is a split / multi-volume archive and one part is missing.**
A: Pick the first volume (`.zip`, `.001`, `.part1.rar`) and Unzip finds the rest and tells you how many volumes it expects. If a volume is missing, it names the one it needs — for example `backup.7z.004` — instead of failing mid-extraction. Re-download that part and try again; volumes from a different set cannot be mixed. Extracting split archives is a Pro feature, but the volume count and the missing-part diagnosis are free to see.

**Q: File names come out as gibberish (`?????.txt`, `‚±‚ñ‚É‚¿‚Í`).**
A: That is an encoding mismatch: the archive was created on a system using a different code page (GBK, Big5, Shift-JIS, EUC-KR or CP437) and stores no encoding hint. Unzip detects the likely encoding and previews the repaired file-name list before extraction, so you can confirm it is correct first. Extracting the repaired names is a Pro feature; the preview is free.

**Q: A converted or extracted file is missing.**
A: Check the folder shown at the top of the browser: extraction goes to "On My iPhone › Unzip" by default, and converted output goes to the converted-files folder. Settings → Storage shows how much the app is using, and Settings → Clear conversions removes converted output only — it does not touch extracted files. A batch that was interrupted by the app being closed is reported as interrupted rather than silently lost.

**Q: How do I restore my purchase?**
A: Open the paywall and tap "Restore Purchases". Purchases are tied to your Apple ID; make sure you are signed in with the account you bought with. If you bought Pro and see the paywall again after reinstalling, restore before buying anything.

**Q: How do I cancel a subscription?**
A: Subscriptions are managed by Apple, not by us: iOS Settings → your name → Subscriptions, or [apps.apple.com/account/subscriptions](https://apps.apple.com/account/subscriptions). Cancelling stops the next renewal; the current period runs to its end. Refunds are handled by Apple at [reportaproblem.apple.com](https://reportaproblem.apple.com).

**Q: Does Unzip upload my files?**
A: No. Extraction, compression, encryption, repair, conversion and playback all happen on your device, and the app has no server of its own. Wi-Fi transfer runs inside the app on your own network, and a cloud drive you connect is contacted directly by the app under your account. See the [Privacy Policy](../privacy/).

**Q: Does Unzip show ads?**
A: No. This version of Unzip does not display advertising and does not start an advertising SDK. Unzip asks for tracking permission only to gate and measure analytics; you can change or revoke it at any time in iOS Settings → Privacy & Security → Tracking, and declining never disables a file feature.

**Q: How do I delete my files and the app's data?**
A: Delete items in the library, use Settings → Clear conversions for converted output, or delete the app to remove everything it stored. Copies you exported, shared, transferred to a computer or synced to a cloud drive are outside the app and controlled by you and those services.

## Contact

Still stuck, or want a format or a feature added?

[Email the developer](mailto:w4n9we1@gmail.com?subject=Unzip%20Support) — most replies within 1–2 business days. Include your iOS version, the app version from Settings → About, and the exact error text. Never send us a file you do not want a stranger to read.

Back to [all apps](../).
