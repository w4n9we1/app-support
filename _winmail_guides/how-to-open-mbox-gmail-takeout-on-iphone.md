---
layout: winmail
title: "How to open a Gmail Takeout MBOX file on iPhone"
description: "Google Takeout gives you .mbox files instead of email. Unzip the archive in Files, open each .mbox in Winmail Reader on iPhone or iPad and browse it on-device."
canonical: "https://lababacy.com/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/"
image: "/assets_og/og-winmail.png"
date: "2026-12-11"
seo:
  type: WebPage
---

<p class="answer">A Gmail Takeout MBOX file is your whole mailbox exported as one plain-text file: every message is concatenated inside it, each one starting with a line that begins with <em>From</em>. Google writes one .mbox per label, so unzip the Takeout download in Files, open a .mbox in Winmail Reader, and the archive is decoded on your iPhone or iPad.</p>

## What a Takeout .mbox file actually is

MBOX is the oldest mailbox format still in daily use, and its simplicity is the reason it outlived everything else. One file holds many messages, one after another, with no index, no folder metadata and no compression: each message begins at a line starting with `From ` and runs until the next such line. Everything else inside is ordinary RFC 822 mail — headers, MIME body parts, attachments encoded exactly as they were delivered.

That design has three consequences on a phone:

- **One file is one mailbox, not one message.** Opening an MBOX means browsing a list, not reading a single email.
- **A Gmail Takeout is a folder of them.** Google exports mail as an archive containing several `.mbox` files — commonly one per label, with names taken from the label — rather than a single database. A big account also comes split into multiple files, because Google caps how large one export file may be.
- **Nothing inside is indexed.** A reader has to scan the file from the start to find the message boundaries, which is why an archive of several gigabytes feels different from a mail app: there is no server to query, only bytes on local storage.

Sources beyond Gmail produce the same shape: Thunderbird writes a plain `.mbox` per folder, and other archiving tools follow the same convention. Outlook's own formats are different animals — `.pst` and `.ost` are binary databases, `.olm` is a ZIP container of XML messages — and Winmail Reader opens those too, read-only.

## How to open a Gmail Takeout MBOX on iPhone or iPad

<ol class="steps">
<li><strong>Get the Takeout download onto the device.</strong> Download the Takeout ZIP from the browser link Google mails you — it works in Safari, so the file can land straight in Files (Downloads), in iCloud Drive, or on an external drive. A download can be large: do it on Wi-Fi and keep the device plugged in.</li>
<li><strong>Unzip it in Files.</strong> Long-press the ZIP in Files and choose <em>Uncompress</em>. The archive opens into a folder named after the Takeout export, and inside it you will find the mail export — the `.mbox` files, one per label.</li>
<li><strong>Open a .mbox in Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). Tap the file and pick the app, or long-press it and choose <em>Share</em> → Winmail Reader. The file check-up reports what the file really is, how confident the detection is, and what to do if the export is damaged or truncated.</li>
<li><strong>Look inside for free.</strong> The folder area and a preview of the archive's first messages are visible, along with the file check-up — enough to confirm this is the label you wanted before unlocking anything.</li>
<li><strong>Unlock the rest with Pro.</strong> Browsing beyond that first screen, opening any message in full, attachment preview and extraction, PDF/EML/HTML/TXT/RTF export and search across the archive are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

Everything is decoded on the device. The archive is opened read-only, nothing is uploaded, and no Gmail or Google account is connected — the Takeout ZIP is the only source, so what you can read depends on what Google exported, not on a live mailbox.

## Free to look inside, Pro to take the content out

The free tier answers one question: is this the archive I was looking for?

- the folder area of the archive, with a preview of its first messages
- the file check-up, which reports the detected format and how confident it is
- the sender, subject and date of a message, plus the first screen of its body
- the attachment list, with original file names and sizes
- the recent-files list, so an archive opened earlier is one tap away

Pro is a single one-time purchase and covers everything where content leaves the file: full message reading, attachment previews and extraction, full browsing across the archive, PDF/EML/HTML/TXT/RTF export, full-text search across the archive, and resending. The purchase is one-time; an optional monthly subscription is also available, priced as shown in the app, and it is disclosed as a subscription before any purchase.

## Getting messages out of an MBOX archive on iPhone

An archive is a store, not a document, so the useful actions are per message — and all of them keep the original files as they were:

- **Message to PDF** renders the decoded message as a document with sender, recipients, date, subject, body and an attachment table, and the attachments are also extracted as separate original files. See the [email to PDF page](/winmail/formats/email-to-pdf/).
- **Attachments out** extracts the original files from a message, one at a time or all at once, keeping their own names and formats. The [extract attachments page](/winmail/formats/extract-attachments/) has the details.
- **Message to EML** writes a single message out as a standard `.eml` that other mail apps can read, which is the practical way to hand one email from a Takeout archive to someone else.

There is no MBOX to PST conversion: Winmail Reader has no PST writer, and PST/OST support is read-only browsing. Exports belong to Pro; looking inside stays free.

## If the .mbox file will not open

Three causes cover most cases, and the check-up separates them:

1. **The ZIP was never unzipped.** A Takeout download is a ZIP, and a `.mbox` cannot be opened from inside it. Uncompress it in Files first — if the unzip stops partway, storage was probably short and the folder is incomplete.
2. **The file is one slice of a bigger mailbox.** Google splits large exports across several `.mbox` files. If a label looks shorter than expected, check whether the export produced more than one file for it, and open them one at a time.
3. **The download is truncated or misnamed.** An interrupted download leaves a file that starts correctly and ends mid-message. The check-up says what it found instead of pretending the file is fine; in that case download the Takeout again rather than trying to repair it by hand, because the missing messages are simply absent from the export.

## Frequently asked questions

<details>
<summary>How do I open a Gmail Takeout MBOX file on iPhone or iPad?</summary>
<p>Download the Takeout ZIP, unzip it in the Files app, then open a .mbox file from inside it with Winmail Reader — tap the file and choose the app, or long-press it and use Share. Google exports mail as several .mbox files, usually one per label, and each one opens separately.</p>
</details>

<details>
<summary>Is an MBOX file the same as a single email?</summary>
<p>No. An MBOX file holds many messages in one plain-text document, each beginning with a line that starts with From, with no index inside. Winmail Reader lists the messages in the archive so you can browse them, rather than opening one message per file.</p>
</details>

<details>
<summary>Can I open a Gmail Takeout MBOX without a Google account or a mail app?</summary>
<p>Yes. The archive is decoded on the device, so no Gmail account, Exchange server or mail client is involved. No account is required and nothing is uploaded; the Takeout ZIP is the only source of the messages.</p>
</details>

<details>
<summary>Is opening an MBOX file free?</summary>
<p>Free to look inside: the folder area of the archive with a preview of its first messages, the file check-up, a message's sender, subject and date with the first screen of its body, and the attachment list. Full browsing, complete reading, attachment extraction, exports and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

<details>
<summary>Can I convert an MBOX archive to PST on iPhone?</summary>
<p>No. Winmail Reader has no PST writer, and PST and OST files are opened read-only for browsing. What you can do is take messages out one at a time: export a message to PDF, EML, HTML, TXT or RTF, or extract its attachments.</p>
</details>

<details>
<summary>Does a Gmail Takeout archive keep folders and labels?</summary>
<p>Google writes the export as one .mbox file per label rather than a single database, so the label becomes the file name. A single MBOX file is flat; when an archive holds several folders, Winmail Reader shows that tree, with the root folder area and a preview of the first messages free.</p>
</details>

## Related

- [MBOX — open a Gmail Takeout archive on iPhone](https://lababacy.com/winmail/formats/mbox/)
- [How to open EML files on iPhone or iPad — without a mail app](https://lababacy.com/winmail/guides/how-to-open-eml-files-on-iphone/)
- [How to open MSG files on iPhone or iPad — without Outlook](https://lababacy.com/winmail/guides/how-to-open-msg-files-on-iphone/)
- [Email to PDF — render a message as a document](https://lababacy.com/winmail/formats/email-to-pdf/)
- [Extract attachments from an email file](https://lababacy.com/winmail/formats/extract-attachments/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-11*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to open a Gmail Takeout MBOX file on iPhone",
  "description": "Google Takeout gives you .mbox files instead of email. Unzip the archive in Files, open each .mbox in Winmail Reader on iPhone or iPad and browse it on-device.",
  "datePublished": "2026-12-11",
  "dateModified": "2026-12-11",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a Gmail Takeout MBOX file on iPhone or iPad",
  "description": "Download the Takeout ZIP, unzip it in Files, open a .mbox file in Winmail Reader, look inside the archive for free, then unlock full browsing, reading, extraction and export with the one-time purchase.",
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
      "name": "Get the Takeout download onto the device",
      "text": "Get the Takeout download onto the device. Download the Takeout ZIP from the browser link Google mails you — it works in Safari, so the file can land straight in Files (Downloads), in iCloud Drive, or on an external drive. A download can be large: do it on Wi-Fi and keep the device plugged in."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Unzip it in Files",
      "text": "Unzip it in Files. Long-press the ZIP in Files and choose Uncompress. The archive opens into a folder named after the Takeout export, and inside it you will find the mail export — the `.mbox` files, one per label."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Open a .mbox in Winmail Reader",
      "text": "Open a .mbox in Winmail Reader (iOS 17.0+ / iPadOS 17.0+). Tap the file and pick the app, or long-press it and choose Share → Winmail Reader. The file check-up reports what the file really is, how confident the detection is, and what to do if the export is damaged or truncated."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Look inside for free",
      "text": "Look inside for free. The folder area and a preview of the archive's first messages are visible, along with the file check-up — enough to confirm this is the label you wanted before unlocking anything."
    },
    {
      "@type": "HowToStep",
      "position": 5,
      "name": "Unlock the rest with Pro",
      "text": "Unlock the rest with Pro. Browsing beyond that first screen, opening any message in full, attachment preview and extraction, PDF/EML/HTML/TXT/RTF export and search across the archive are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app."
    }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "How do I open a Gmail Takeout MBOX file on iPhone or iPad?", "acceptedAnswer": { "@type": "Answer", "text": "Download the Takeout ZIP, unzip it in the Files app, then open a .mbox file from inside it with Winmail Reader — tap the file and choose the app, or long-press it and use Share. Google exports mail as several .mbox files, usually one per label, and each one opens separately." } },
    { "@type": "Question", "name": "Is an MBOX file the same as a single email?", "acceptedAnswer": { "@type": "Answer", "text": "No. An MBOX file holds many messages in one plain-text document, each beginning with a line that starts with From, with no index inside. Winmail Reader lists the messages in the archive so you can browse them, rather than opening one message per file." } },
    { "@type": "Question", "name": "Can I open a Gmail Takeout MBOX without a Google account or a mail app?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. The archive is decoded on the device, so no Gmail account, Exchange server or mail client is involved. No account is required and nothing is uploaded; the Takeout ZIP is the only source of the messages." } },
    { "@type": "Question", "name": "Is opening an MBOX file free?", "acceptedAnswer": { "@type": "Answer", "text": "Free to look inside: the folder area of the archive with a preview of its first messages, the file check-up, a message's sender, subject and date with the first screen of its body, and the attachment list. Full browsing, complete reading, attachment extraction, exports and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app." } },
    { "@type": "Question", "name": "Can I convert an MBOX archive to PST on iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "No. Winmail Reader has no PST writer, and PST and OST files are opened read-only for browsing. What you can do is take messages out one at a time: export a message to PDF, EML, HTML, TXT or RTF, or extract its attachments." } },
    { "@type": "Question", "name": "Does a Gmail Takeout archive keep folders and labels?", "acceptedAnswer": { "@type": "Answer", "text": "Google writes the export as one .mbox file per label rather than a single database, so the label becomes the file name. A single MBOX file is flat; when an archive holds several folders, Winmail Reader shows that tree, with the root folder area and a preview of the first messages free." } }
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
    { "@type": "ListItem", "position": 4, "name": "How to open a Gmail Takeout MBOX file on iPhone", "item": "https://lababacy.com/winmail/guides/how-to-open-mbox-gmail-takeout-on-iphone/" }
  ]
}
</script>
