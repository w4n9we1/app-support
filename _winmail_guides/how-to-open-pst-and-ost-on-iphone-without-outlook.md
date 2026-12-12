---
layout: winmail
title: "How to open a PST or OST file on iPhone without Outlook"
description: "A PST is Outlook's database on Windows and an OST is its offline mailbox cache. Open either one on iPhone or iPad without Outlook, Exchange or an account."
canonical: "https://lababacy.com/winmail/guides/how-to-open-pst-and-ost-on-iphone-without-outlook/"
image: "/assets_og/og-winmail.png"
date: "2026-12-12"
seo:
  type: WebPage
---

<p class="answer">A PST file is Outlook's database on Windows and an OST is the offline cache Outlook keeps for an Exchange or IMAP mailbox; both are one binary container holding folders, messages, calendar items and attachments. On iPhone or iPad you can open either one with Winmail Reader — decoded on your device, read-only, without Outlook, Exchange or any account.</p>

## What a PST or OST file actually is

Both extensions hold the same kind of container, and the difference is in where the file came from rather than in how it is built. A **PST** is a data file: someone archived an old mailbox into one, copied it to a drive for a handover, or exported a departing colleague's mail. An **OST** is the local copy of a mailbox that Outlook keeps in sync with Exchange or IMAP, so it belongs to an account and lives in the Outlook data folder on that PC.

Inside, the container is layered. A low-level database stores the file as pages, a higher-level layer on top of it describes the folder table and the message table, and attachments sit inside the message records themselves. The file begins with a `!BDN` signature, which is how a reader can tell what it is without trusting the extension. None of this is text, which is why a PST does not open in a text editor and why most apps refuse it.

Three practical consequences follow on a phone:

- **One file is one mailbox, not one email.** Opening a PST means browsing folders, not reading a single message.
- **Nothing is queryable from outside.** There is no server and no mail account behind the file; a reader has to scan the container and index its tables itself.
- **The file is the only evidence.** When a mailbox was closed at work and all that survived is a PST someone copied, or an OST left behind on a laptop, opening the container is the only way to see what is still in it.

## How to open a PST or OST file on iPhone or iPad

<ol class="steps">
<li><strong>Get the file onto the device.</strong> On the Windows PC that wrote it, copy the .pst or .ost file into iCloud Drive, a USB drive, or any Files location you can reach from the iPhone. Simple files transferred from a computer work through AirDrop as well. The container is copied as a whole — nothing has to be unzipped, exported or converted first.</li>
<li><strong>Install Winmail Reader</strong> from the App Store (iOS 17.0+ / iPadOS 17.0+). It is free to look inside.</li>
<li><strong>Open the file with Winmail Reader</strong> from Files, from the share sheet, or from another app's <em>Open in</em> menu. The file check-up reports what the container really is, how confident the detection is, and what to do if it looks incomplete.</li>
<li><strong>Look at the folder tree for free.</strong> The root folder area and a preview of the archive's first messages are visible, together with the check-up — enough to confirm this is the archive you were looking for before unlocking anything.</li>
<li><strong>Unlock the rest with Pro.</strong> Browsing every folder, opening any message in full, attachment preview and extraction, PDF/EML/HTML/TXT/RTF export and search across the archive belong to the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

No Outlook installation, no Exchange connection and no Microsoft 365 sign-in is involved at any point. The file is opened as a copy, so the original container is never modified while you read it, and nothing is uploaded.

## Free to look inside, Pro to browse the whole archive

The free tier answers one question: is this the archive I was looking for?

- the folder area of the archive, with a preview of its first messages
- the file check-up, which names the detected format and how confident it is
- the sender, subject and date of a message, plus the first screen of its body
- the attachment list, with original file names and sizes
- the recent-files list, so an archive opened earlier is one tap away

Pro is a single one-time purchase and covers everything past that first screen: full browsing across every folder, complete message reading, attachment previews and extraction, PDF/EML/HTML/TXT/RTF export, full-text search across the archive, and resending. An optional monthly subscription is also available, priced as shown in the app, and it is disclosed as a subscription before any purchase.

## Getting messages out of a PST or OST file

An archive is a store, not a document, so the useful actions are per message — and each one leaves the container untouched:

- **Message to PDF** renders the decoded message as a document with sender, recipients, date, subject, body and an attachment table, and extracts its attachments as separate original files. See the [email to PDF page](/winmail/formats/email-to-pdf/).
- **Attachments out** writes the original files from a message to Files, one at a time or all at once, keeping their own names and formats. The [extract attachments page](/winmail/formats/extract-attachments/) has the details.
- **Message to EML** saves a single message as a standard `.eml` that other mail apps can read — the practical way to hand one email out of an archive to somebody else.

The archive itself is never rewritten: Winmail Reader has no PST writer, so PST and OST files are opened read-only for browsing and are not re-packaged into another mailbox format. If your archives are not PST at all, the same app opens MBOX exports such as a [Gmail Takeout](/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/) and [OLM archives from Outlook for Mac](/winmail/formats/olm/).

## If the PST or OST file will not open

Three causes cover most cases, and the check-up separates them:

1. **The copy is incomplete.** A PST that was still open in Outlook, or a transfer that was interrupted, can end mid-page. A file that is shorter than the original is truncated, and the missing part is simply not there — copy it again from the source rather than trying to repair it by hand.
2. **The container is damaged.** Older archives that survived a failing drive or an aggressive backup often open partially: folders appear, some messages do not. The check-up reports what it could read instead of pretending the file is fine, and where a message envelope was only partly recoverable the app offers to show the recovered part.
3. **An OST is not what you think it is.** An OST belongs to the account that wrote it, and a cache cut off mid-sync can be missing whole folders. If the mailbox is still reachable, an export from the mail service is a more complete source than the leftover cache; if it is not, the OST is what remains. Messages that were protected in transit (S/MIME, for example) are reported as protected rather than decoded.

Size is rarely the obstacle: archives of several gigabytes are handled, because the app indexes the container and reads messages on demand instead of loading the whole file into memory, and a long scan can be cancelled.

## Frequently asked questions

<details>
<summary>Can I open a PST or OST file on iPhone or iPad without Outlook?</summary>
<p>Yes. Winmail Reader decodes the PST/OST container itself on the device, so no Outlook installation, Exchange server, mail account or Microsoft 365 sign-in is involved. You can open the file from Files, from the share sheet, or from another app's Open in menu, and it is read as a copy without modifying the original.</p>
</details>

<details>
<summary>What is the difference between a PST file and an OST file?</summary>
<p>Both are Outlook data containers with the same internal structure. A PST is a data file you can save, copy and archive; an OST is the offline cache Outlook keeps while connected to an Exchange or IMAP mailbox, and it belongs to that account. Winmail Reader opens both the same way and treats them as read-only.</p>
</details>

<details>
<summary>Where does Outlook keep a PST file, and how do I get it onto the iPhone?</summary>
<p>On Windows the default location is the Outlook Files folder in Documents, and an archive you created yourself can be anywhere you chose when you set it up; in Outlook the file location is shown in the account or data-file settings. Copy the .pst into iCloud Drive or a folder reachable from Files, then open it from Files on the iPhone or iPad. The container is copied whole — there is nothing to unpack first.</p>
</details>

<details>
<summary>Is opening a PST file free?</summary>
<p>Free to look inside: the folder area of the archive with a preview of its first messages, the file check-up, a message's sender, subject and date with the first screen of its body, and the attachment list. Full browsing, complete reading, attachment extraction, exports and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

<details>
<summary>Can Winmail Reader convert a PST or OST file back into a working mailbox?</summary>
<p>No. There is no PST writer in the app, so archives are opened read-only and are not re-packaged into another mailbox format or imported into a mail account. What you can do is take messages out one at a time: export a message to PDF, EML, HTML, TXT or RTF, or extract its attachments.</p>
</details>

<details>
<summary>How large a PST file can I open on an iPhone?</summary>
<p>Archives of several gigabytes are handled: the container is indexed and messages are read on demand instead of loading the whole file into memory, and a long scan can be cancelled. A damaged or truncated container is the more common obstacle than size — the file check-up tells you what the file really is and whether it looks incomplete, but it does not repair a broken archive.</p>
</details>

## Related

- [PST / OST — open an Outlook data file on iPhone](https://lababacy.com/winmail/formats/pst/)
- [MBOX — open a whole-mailbox export on iPhone](https://lababacy.com/winmail/formats/mbox/)
- [OLM — open an Outlook for Mac archive on iPhone](https://lababacy.com/winmail/formats/olm/)
- [How to open a Gmail Takeout MBOX on iPhone](https://lababacy.com/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/)
- [Email to PDF — render a message as a document](https://lababacy.com/winmail/formats/email-to-pdf/)
- [Extract attachments from an email file](https://lababacy.com/winmail/formats/extract-attachments/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-12*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to open a PST or OST file on iPhone without Outlook",
  "description": "A PST is Outlook's database on Windows and an OST is its offline mailbox cache. Open either one on iPhone or iPad without Outlook, Exchange or an account.",
  "datePublished": "2026-12-12",
  "dateModified": "2026-12-12",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-pst-and-ost-on-iphone-without-outlook/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a PST or OST file on iPhone or iPad without Outlook",
  "description": "Copy the .pst or .ost container onto the device, open it in Winmail Reader, look inside the archive for free, then unlock full browsing, reading, extraction and export with the one-time purchase.",
  "totalTime": "PT5M",
  "tool": [
    {
      "@type": "HowToTool",
      "name": "Winmail Reader on iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)"
    }
  ],
  "step": [
    {
      "@type": "HowToStep",
      "position": 1,
      "name": "Get the file onto the device",
      "text": "On the Windows PC that wrote it, copy the .pst or .ost file into iCloud Drive, a USB drive, or any Files location you can reach from the iPhone. The container is copied as a whole — nothing has to be unzipped, exported or converted first."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Install Winmail Reader",
      "text": "Install Winmail Reader from the App Store (iOS 17.0+ / iPadOS 17.0+). It is free to look inside."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Open the file with Winmail Reader",
      "text": "Open the file with Winmail Reader from Files, from the share sheet, or from another app's Open in menu. The file check-up reports what the container really is, how confident the detection is, and what to do if it looks incomplete."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Look at the folder tree for free",
      "text": "The root folder area and a preview of the archive's first messages are visible, together with the check-up — enough to confirm this is the archive you were looking for before unlocking anything."
    },
    {
      "@type": "HowToStep",
      "position": 5,
      "name": "Unlock the rest with Pro",
      "text": "Browsing every folder, opening any message in full, attachment preview and extraction, PDF/EML/HTML/TXT/RTF export and search across the archive belong to the one-time purchase. An optional monthly subscription is also available, priced as shown in the app."
    }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Can I open a PST or OST file on iPhone or iPad without Outlook?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Winmail Reader decodes the PST/OST container itself on the device, so no Outlook installation, Exchange server, mail account or Microsoft 365 sign-in is involved. You can open the file from Files, from the share sheet, or from another app's Open in menu, and it is read as a copy without modifying the original." } },
    { "@type": "Question", "name": "What is the difference between a PST file and an OST file?", "acceptedAnswer": { "@type": "Answer", "text": "Both are Outlook data containers with the same internal structure. A PST is a data file you can save, copy and archive; an OST is the offline cache Outlook keeps while connected to an Exchange or IMAP mailbox, and it belongs to that account. Winmail Reader opens both the same way and treats them as read-only." } },
    { "@type": "Question", "name": "Where does Outlook keep a PST file, and how do I get it onto the iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "On Windows the default location is the Outlook Files folder in Documents, and an archive you created yourself can be anywhere you chose when you set it up; in Outlook the file location is shown in the account or data-file settings. Copy the .pst into iCloud Drive or a folder reachable from Files, then open it from Files on the iPhone or iPad. The container is copied whole — there is nothing to unpack first." } },
    { "@type": "Question", "name": "Is opening a PST file free?", "acceptedAnswer": { "@type": "Answer", "text": "Free to look inside: the folder area of the archive with a preview of its first messages, the file check-up, a message's sender, subject and date with the first screen of its body, and the attachment list. Full browsing, complete reading, attachment extraction, exports and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app." } },
    { "@type": "Question", "name": "Can Winmail Reader convert a PST or OST file back into a working mailbox?", "acceptedAnswer": { "@type": "Answer", "text": "No. There is no PST writer in the app, so archives are opened read-only and are not re-packaged into another mailbox format or imported into a mail account. What you can do is take messages out one at a time: export a message to PDF, EML, HTML, TXT or RTF, or extract its attachments." } },
    { "@type": "Question", "name": "How large a PST file can I open on an iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "Archives of several gigabytes are handled: the container is indexed and messages are read on demand instead of loading the whole file into memory, and a long scan can be cancelled. A damaged or truncated container is the more common obstacle than size — the file check-up tells you what the file really is and whether it looks incomplete, but it does not repair a broken archive." } }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://lababacy.com/" },
    { "@type": "ListItem", "position": 2, "name": "Winmail Reader", "item": "https://lababacy.com/winmail/" },
    { "@type": "ListItem", "position": 3, "name": "Guides", "item": "https://lababacy.com/winmail/guides/" },
    { "@type": "ListItem", "position": 4, "name": "How to open a PST or OST file on iPhone without Outlook", "item": "https://lababacy.com/winmail/guides/how-to-open-pst-and-ost-on-iphone-without-outlook/" }
  ]
}
</script>
