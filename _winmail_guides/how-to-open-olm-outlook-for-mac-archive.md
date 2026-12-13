---
layout: winmail
title: "How to open an OLM file on iPhone (Outlook for Mac)"
description: "An OLM file is the mailbox archive Outlook for Mac exports: a ZIP of XML messages, not a binary database. Open it on iPhone or iPad without Outlook, read-only."
canonical: "https://lababacy.com/winmail/guides/how-to-open-olm-outlook-for-mac-archive/"
image: "/assets_og/og-winmail.png"
date: "2026-12-13"
seo:
  type: WebPage
---

<p class="answer">An OLM file is the mailbox archive Outlook for Mac exports: a ZIP container of XML message files, not the binary database Windows Outlook writes. Winmail Reader opens it on iPhone or iPad directly — the folder tree and the messages decoded on your device, read-only, with no Outlook, no Mac and no account involved.</p>

## What an OLM file actually is

An OLM is a mailbox exported from the Mac version of Outlook, and it is built differently from the Windows `.pst` family. Instead of one layered database file, it is a ZIP archive whose directory paths stand in for mail folders: each message is a separate XML file inside its folder, and the original attachments sit in an attachment area next to the messages that reference them. That is why an OLM can be renamed to `.zip` and opened with an unzipper — what comes out is a tree of XML records, not readable mail.

Three consequences matter when the file lands on a phone:

- **One file is one mailbox, not one email.** Opening an OLM means browsing folders, not reading a single message, and the export is often everything the account held at that moment.
- **Nothing can be queried from outside.** There is no server and no mail account behind the archive; a reader has to walk the container, map the folders and parse the XML messages itself.
- **XML is not a preview.** Sender, recipients, subject, body and attachment references are all encoded in records meant for a program, so a text editor shows markup rather than a message.

The archive is also the usual survivor of a job change: someone exporting their mailbox before a Mac was handed back, or a support case where the only copy of a thread is the OLM attached to a ticket.

## How to open an OLM file on iPhone or iPad

<ol class="steps">
<li><strong>Export the archive on the Mac.</strong> In Outlook for Mac, <em>Export</em> writes the selected mailbox as a single <code>.olm</code> file — under the File menu in current versions, under Tools in older ones. Choose the whole mailbox when you need the folder structure, or a single folder when you only need that thread.</li>
<li><strong>Get the file onto the device.</strong> AirDrop the <code>.olm</code> file to the iPhone or iPad, save it into iCloud Drive or another Files location, or copy it over with a cable. The container is copied as a whole — nothing has to be unzipped, renamed or converted first.</li>
<li><strong>Install Winmail Reader</strong> from the App Store (iOS 17.0+ / iPadOS 17.0+). It is free to look inside.</li>
<li><strong>Open the file with Winmail Reader</strong> from Files, from the share sheet, or from another app's <em>Open in</em> menu. The file check-up reports what the container really is, how confident the detection is, and what to do if it looks incomplete.</li>
<li><strong>Look at the folder tree for free.</strong> The root folder area and a preview of the archive's first messages are visible, together with the check-up — enough to confirm this is the archive you were looking for before unlocking anything.</li>
<li><strong>Unlock the rest with Pro.</strong> Browsing every folder, opening any message in full, attachment preview and extraction, PDF/EML/HTML/TXT/RTF export and search across the archive belong to the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

No Outlook installation, no mail account and no Microsoft 365 sign-in is involved at any point on the phone. The archive is opened as a copy, so the original file is never modified while you read it, and nothing is uploaded.

## Free to look inside, Pro to browse the whole archive

The free tier answers one question: is this the archive I was looking for?

- the folder area of the archive, with a preview of its first messages
- the file check-up, which names the detected format and how confident it is
- the sender, subject and date of a message, plus the first screen of its body
- the attachment list, with original file names and sizes
- the recent-files list, so an archive opened earlier is one tap away

Pro is a single one-time purchase and covers everything past that first screen: full browsing across every folder, complete message reading, attachment previews and extraction, PDF/EML/HTML/TXT/RTF export, full-text search across the archive, and resending. An optional monthly subscription is also available, priced as shown in the app, and it is disclosed as a subscription before any purchase.

## Getting messages out of an OLM archive

An archive is a store, not a document, so the useful actions are per message — and each one leaves the container untouched:

- **Message to PDF** renders the decoded message as a document with sender, recipients, date, subject, body and an attachment table listing each file's name and size. The PDF does not carry the files themselves — getting them out is its own action, below. See the [email to PDF page](/winmail/formats/email-to-pdf/).
- **Attachments out** writes the original files from a message to Files, one at a time or all at once, keeping their own names and formats. The [extract attachments page](/winmail/formats/extract-attachments/) has the details.
- **Message to EML** saves a single message as a standard `.eml` that other mail apps can read — the practical way to hand one email out of an archive to somebody else.

The archive itself is never rewritten: Winmail Reader has no OLM writer, so Outlook for Mac archives are opened read-only for browsing and are not converted into PST or imported back into a mail account. If your archive is not an OLM at all, the same app opens [PST and OST files from Windows Outlook](/winmail/guides/how-to-open-pst-and-ost-on-iphone-without-outlook/) and [MBOX exports such as a Gmail Takeout](/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/).

## If the OLM file will not open

Three causes cover most cases, and the check-up separates them:

1. **The copy is incomplete.** An export interrupted mid-write, or a transfer that stopped early, leaves a container the app can only partly read. Copy the file again from the Mac rather than trying to repair it by hand.
2. **The archive is damaged.** A ZIP container that lost its central directory, or an export that survived a failing drive, often opens partially: folders appear, some messages do not. The check-up reports what it could read instead of pretending the file is fine, messages that cannot be parsed are skipped and counted, and the rest of the archive stays browsable.
3. **The extension is misleading.** Files arrive renamed by mail systems, and an `.olm` that is really a `.pst` — or a compressed archive of several messages — is reported as what it is rather than forced through one decoder.

Size is rarely the obstacle: the archive is indexed and messages are read on demand instead of loading the whole container into memory, and a long scan can be cancelled.

## Frequently asked questions

<details>
<summary>Can I open an OLM file on iPhone or iPad without Outlook or a Mac?</summary>
<p>Yes. Winmail Reader reads the archive's own structure on the device, so no Outlook installation, no Mac, no mail account and no Exchange server is involved. You can open the file from Files, from the share sheet, or from another app's Open in menu, and the app works on a copy without modifying the original.</p>
</details>

<details>
<summary>What is an OLM file made of?</summary>
<p>An OLM file is a mailbox archive exported from Outlook for Mac. Unlike the Windows .pst container, it is a ZIP archive: mail folders are stored as directory paths inside it, each message is a separate XML file, and the original attachments sit in an attachment area next to the messages that reference them.</p>
</details>

<details>
<summary>Is an OLM file just a ZIP archive I can rename?</summary>
<p>The container is indeed a ZIP archive, and renaming a copy to .zip lets you unpack it on a computer. What you get is a tree of XML message records rather than readable mail, so you still need something that understands those records. Winmail Reader reads the archive directly, so nothing has to be unpacked to view a folder or a message.</p>
</details>

<details>
<summary>Does Winmail Reader convert an OLM file to PST or back into Outlook?</summary>
<p>No. The app has no archive writer, so an OLM file is opened read-only for browsing and is not converted to PST or imported into a mail account. What you can do is take content out one message at a time: export a message to PDF, EML, HTML, TXT or RTF, or extract its attachments.</p>
</details>

<details>
<summary>Is opening an OLM file free?</summary>
<p>Free to look inside: the folder area of the archive with a preview of its first messages, the file check-up, a message's sender, subject and date with the first screen of its body, and the attachment list. Full browsing, complete reading, attachment extraction, exports and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

<details>
<summary>What if the OLM file will not open?</summary>
<p>The file check-up runs first and tells you what the file really is and how confident the detection is. A truncated or damaged container is reported as such rather than as a decoding bug, and messages that cannot be parsed are skipped and counted, so the rest of the archive can still be browsed. The app does not repair a broken archive.</p>
</details>

## Related

- [OLM — open an Outlook for Mac archive on iPhone](https://lababacy.com/winmail/formats/olm/)
- [PST / OST — open an Outlook data file on iPhone](https://lababacy.com/winmail/formats/pst/)
- [MBOX — open a whole-mailbox export on iPhone](https://lababacy.com/winmail/formats/mbox/)
- [How to open a PST or OST file on iPhone without Outlook](https://lababacy.com/winmail/guides/how-to-open-pst-and-ost-on-iphone-without-outlook/)
- [How to open a Gmail Takeout MBOX on iPhone](https://lababacy.com/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/)
- [Email to PDF — render a message as a document](https://lababacy.com/winmail/formats/email-to-pdf/)
- [Extract attachments from an email file](https://lababacy.com/winmail/formats/extract-attachments/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-13*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to open an OLM file on iPhone (Outlook for Mac)",
  "description": "An OLM file is the mailbox archive Outlook for Mac exports: a ZIP of XML messages, not a binary database. Open it on iPhone or iPad without Outlook, read-only.",
  "datePublished": "2026-12-13",
  "dateModified": "2026-12-13",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-olm-outlook-for-mac-archive/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open an OLM file on iPhone or iPad",
  "description": "Export the mailbox as an .olm file in Outlook for Mac, copy it onto the device, open it in Winmail Reader, look inside the archive for free, then unlock full browsing, reading, extraction and export with the one-time purchase.",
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
      "name": "Export the archive on the Mac",
      "text": "In Outlook for Mac, Export writes the selected mailbox as a single .olm file — under the File menu in current versions, under Tools in older ones. Choose the whole mailbox when you need the folder structure, or a single folder when you only need that thread."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Get the file onto the device",
      "text": "AirDrop the .olm file to the iPhone or iPad, save it into iCloud Drive or another Files location, or copy it over with a cable. The container is copied as a whole — nothing has to be unzipped, renamed or converted first."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Install Winmail Reader",
      "text": "Install Winmail Reader from the App Store (iOS 17.0+ / iPadOS 17.0+). It is free to look inside."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Open the file with Winmail Reader",
      "text": "Open the file with Winmail Reader from Files, from the share sheet, or from another app's Open in menu. The file check-up reports what the container really is, how confident the detection is, and what to do if it looks incomplete."
    },
    {
      "@type": "HowToStep",
      "position": 5,
      "name": "Look at the folder tree for free",
      "text": "The root folder area and a preview of the archive's first messages are visible, together with the check-up — enough to confirm this is the archive you were looking for before unlocking anything."
    },
    {
      "@type": "HowToStep",
      "position": 6,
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
    { "@type": "Question", "name": "Can I open an OLM file on iPhone or iPad without Outlook or a Mac?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Winmail Reader reads the archive's own structure on the device, so no Outlook installation, no Mac, no mail account and no Exchange server is involved. You can open the file from Files, from the share sheet, or from another app's Open in menu, and the app works on a copy without modifying the original." } },
    { "@type": "Question", "name": "What is an OLM file made of?", "acceptedAnswer": { "@type": "Answer", "text": "An OLM file is a mailbox archive exported from Outlook for Mac. Unlike the Windows .pst container, it is a ZIP archive: mail folders are stored as directory paths inside it, each message is a separate XML file, and the original attachments sit in an attachment area next to the messages that reference them." } },
    { "@type": "Question", "name": "Is an OLM file just a ZIP archive I can rename?", "acceptedAnswer": { "@type": "Answer", "text": "The container is indeed a ZIP archive, and renaming a copy to .zip lets you unpack it on a computer. What you get is a tree of XML message records rather than readable mail, so you still need something that understands those records. Winmail Reader reads the archive directly, so nothing has to be unpacked to view a folder or a message." } },
    { "@type": "Question", "name": "Does Winmail Reader convert an OLM file to PST or back into Outlook?", "acceptedAnswer": { "@type": "Answer", "text": "No. The app has no archive writer, so an OLM file is opened read-only for browsing and is not converted to PST or imported into a mail account. What you can do is take content out one message at a time: export a message to PDF, EML, HTML, TXT or RTF, or extract its attachments." } },
    { "@type": "Question", "name": "Is opening an OLM file free?", "acceptedAnswer": { "@type": "Answer", "text": "Free to look inside: the folder area of the archive with a preview of its first messages, the file check-up, a message's sender, subject and date with the first screen of its body, and the attachment list. Full browsing, complete reading, attachment extraction, exports and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app." } },
    { "@type": "Question", "name": "What if the OLM file will not open?", "acceptedAnswer": { "@type": "Answer", "text": "The file check-up runs first and tells you what the file really is and how confident the detection is. A truncated or damaged container is reported as such rather than as a decoding bug, and messages that cannot be parsed are skipped and counted, so the rest of the archive can still be browsed. The app does not repair a broken archive." } }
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
    { "@type": "ListItem", "position": 4, "name": "How to open an OLM file on iPhone (Outlook for Mac)", "item": "https://lababacy.com/winmail/guides/how-to-open-olm-outlook-for-mac-archive/" }
  ]
}
</script>
