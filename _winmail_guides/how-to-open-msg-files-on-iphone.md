---
layout: winmail
title: "How to open MSG files on iPhone or iPad — without Outlook"
description: "Open an Outlook MSG or OFT file on iPhone or iPad without Microsoft Outlook: save it, decode it on-device, read the sender, subject and first screen for free. Full reading, extraction and export are Pro."
canonical: "https://lababacy.com/winmail/guides/how-to-open-msg-files-on-iphone/"
image: "/assets_og/og-winmail.png"
date: "2026-12-09"
seo:
  type: WebPage
---

<p class="answer">A MSG file is a single email message saved as a file by Microsoft Outlook on Windows. On iPhone or iPad, save it to Files or share it to Winmail Reader and the message is decoded on the device: sender, subject, date and the first screen with its attachment list are free; full reading and exports are Pro.</p>

## What a MSG file actually is

Outlook on Windows stores a message you dragged out of the mailbox, or saved with *Save As*, as a single container file with the `.msg` extension. Everything the message carries sits inside that one file: the header, the recipients, the body in HTML, plain text and sometimes RTF, plus every attachment at its original size and name.

Two practical consequences follow:

- **Nothing is lost by saving a message this way.** A PDF attached to a MSG file is still the same PDF with the same name — the container is a wrapper, not a conversion.
- **Mail apps cannot read it on their own.** iOS Mail, Gmail and Outlook for iOS do not open a `.msg` attachment in place; it arrives as a file, and something on the phone has to decode it.

The same container family also produces the **OFT** format: the same structure, holding a reusable message template instead of a finished message. Both are opened the same way, in the same reader.

## How to open a MSG file on iPhone or iPad

<ol class="steps">
<li><strong>Get the file onto the device.</strong> In Mail or a chat app, long-press the <code>.msg</code> attachment and choose <em>Save to Files</em>, or tap Share and pick Winmail Reader. Files already in iCloud Drive, Downloads or another app work the same way.</li>
<li><strong>Open it in Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). The file check-up reports what the file really is, how confident the detection is, and what to do if it is damaged or incomplete.</li>
<li><strong>Look inside for free.</strong> The sender, subject and date are visible, along with the first screen of the message and the attachment list shown with it, with original file names and sizes — enough to confirm the file is the one you were sent.</li>
<li><strong>Unlock the rest with Pro.</strong> Complete message reading, attachment preview and extraction, MSG to EML conversion, PDF/HTML/TXT/RTF export, and search inside the message are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

Decoding runs on the device, the original file is opened read-only, and nothing is uploaded. No Outlook, Exchange or Microsoft 365 account is involved. If you want the format comparison first, [the MSG hub page](/winmail/formats/msg/) covers what the container holds in more detail.

## Free to look inside, Pro to take the content out

The free tier answers one question: what is in this file?

- the sender, subject and date, and the first screen of the message
- the attachment list on that first screen, with original file names and sizes
- the file check-up, which reports the detected format and how confident it is
- the recent-files list, so a file opened earlier is one tap away

Pro is a single one-time purchase and covers the part where content leaves the file: full message reading, attachment previews and extraction, MSG to EML, PDF/HTML/TXT/RTF export, full-text search, resending, and full browsing of mailbox archives (MBOX, PST, OST, OLM). The purchase is not a subscription; an optional monthly plan is offered separately and disclosed as such in the app.

## Converting a MSG file on iPhone

A MSG file is a storage container that other mail apps do not open directly, which is why converting it is often the next step. Two directions are supported on the device:

- **MSG to EML** turns the Outlook container into a standard RFC 5322 message that other mail apps accept: headers, body parts and every attachment written as separate MIME parts, with non-ASCII subjects and file names encoded per the MIME standards. The [MSG to EML page](/winmail/formats/msg-to-eml/) has the details.
- **MSG to PDF** renders the decoded message as a readable document — sender, recipients, date, subject, body and an attachment table — with the attachments also extracted as separate original files. See the [email to PDF page](/winmail/formats/email-to-pdf/).

Both exports are part of Pro. In the free tier you can open the MSG file, read the first screen and check the attachment list that comes with it before deciding.

## MSG, OFT, EML: which one do you have?

| Extension | Where it comes from | What it holds |
|---|---|---|
| `.msg` | Outlook on Windows, *Save As* or drag out of a folder | One finished message: header, body, recipients, attachments |
| `.oft` | Outlook message template | The layout and text of a reusable form, no sender or recipients |
| `.eml` | Almost every other mail app, plus mail archives | One message in plain MIME, readable by most software |

Extension alone is not proof — files get renamed — but the file check-up reads the actual bytes and reports the format it detected before you commit to anything.

## If the MSG file will not open

Three causes cover most cases, and the check-up separates them:

1. **The download is incomplete.** A `.msg` saved over a weak connection is often truncated. Save it again from Mail and reopen it.
2. **The file is not a MSG at all.** Outlook also writes meeting invites and contact cards, and some senders attach archives that tools have renamed. The check-up reports what the bytes really are, including a plain "this is not a mail file" when that is the answer.
3. **Part of the content is protected or damaged.** If only part of the message could be decoded, the app offers to show the recovered part. It does not repair damaged files: if bytes were lost in transit, ask the sender to resend the message as an `.eml` or as plain text.

## Frequently asked questions

<details>
<summary>Can I open a MSG file on iPhone without Microsoft Outlook?</summary>
<p>Yes. Winmail Reader opens MSG and OFT files on iPhone and iPad without Outlook, Exchange or a Microsoft 365 account. Save the attachment to Files or share it to the app; the container is decoded on the device and nothing is uploaded.</p>
</details>

<details>
<summary>Is opening a MSG file free?</summary>
<p>Free to look inside: open the file and see the sender, subject, date, the first screen of the message with its attachment list and file names and sizes, plus the file check-up. Complete message reading, attachment preview and extraction, exports, conversion and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

<details>
<summary>Can I convert a MSG file to EML or PDF on iPhone?</summary>
<p>Yes, with Pro. MSG to EML rewrites the message as a standard MIME file with its headers, body parts and every attachment; the PDF export renders the message with an attachment table and extracts the attachments as separate original files. Both run on the device, with no server involved.</p>
</details>

<details>
<summary>What is the difference between a MSG file and an OFT file?</summary>
<p>They are the same Outlook container family. A MSG file stores a finished message — sender, subject, body, recipients and attachments. An OFT file stores a message template: the layout and text of a form meant to be reused. Winmail Reader opens both in the same reader.</p>
</details>

<details>
<summary>Are attachments inside a MSG file readable?</summary>
<p>Yes. Every attachment is listed with its original file name and size in the free tier, and with Pro it can be previewed, extracted one at a time or all at once, and saved to Files or shared with another app. The original files keep their own names and formats.</p>
</details>

<details>
<summary>Does the file get uploaded anywhere?</summary>
<p>No. Decoding, previewing and exporting all happen on the iPhone or iPad: no account, no uploads, and the original file is opened read-only so what you received is never modified.</p>
</details>

## Related

- [MSG / OFT — open a single Outlook message on iPhone](https://lababacy.com/winmail/formats/msg/)
- [MSG to EML — convert on iPhone](https://lababacy.com/winmail/formats/msg-to-eml/)
- [Email to PDF — render a message as a document](https://lababacy.com/winmail/formats/email-to-pdf/)
- [Extract attachments from winmail.dat and other messages](https://lababacy.com/winmail/formats/extract-attachments/)
- [How to open a winmail.dat file on iPhone](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [What is a winmail.dat file?](https://lababacy.com/winmail/guides/what-is-winmail-dat/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-09*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to open MSG files on iPhone or iPad — without Outlook",
  "description": "Open an Outlook MSG or OFT file on iPhone or iPad without Microsoft Outlook: save it, decode it on-device, read the sender, subject and first screen for free. Full reading, extraction and export are Pro.",
  "datePublished": "2026-12-09",
  "dateModified": "2026-12-09",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-msg-files-on-iphone/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a MSG file on iPhone or iPad",
  "description": "Save the MSG or OFT attachment, open it in Winmail Reader, read the sender, subject and first screen for free, and unlock full reading, extraction and export with the one-time purchase.",
  "totalTime": "PT2M",
  "tool": [ { "@type": "HowToTool", "name": "Winmail Reader on iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)" } ],
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Get the file onto the device", "text": "In Mail or a chat app, long-press the .msg attachment and choose Save to Files, or tap Share and pick Winmail Reader. Files already in iCloud Drive, Downloads or another app work the same way." },
    { "@type": "HowToStep", "position": 2, "name": "Open it in Winmail Reader", "text": "The file check-up reports what the file really is, how confident the detection is, and what to do if it is damaged or incomplete." },
    { "@type": "HowToStep", "position": 3, "name": "Look inside for free", "text": "The sender, subject and date are visible, along with the first screen of the message and the attachment list shown with it, with original file names and sizes — enough to confirm the file is the one you were sent." },
    { "@type": "HowToStep", "position": 4, "name": "Unlock the rest with Pro", "text": "Complete message reading, attachment preview and extraction, MSG to EML conversion, PDF/HTML/TXT/RTF export, and search inside the message are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app." }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Can I open a MSG file on iPhone without Microsoft Outlook?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Winmail Reader opens MSG and OFT files on iPhone and iPad without Outlook, Exchange or a Microsoft 365 account. Save the attachment to Files or share it to the app; the container is decoded on the device and nothing is uploaded." } },
    { "@type": "Question", "name": "Is opening a MSG file free?", "acceptedAnswer": { "@type": "Answer", "text": "Free to look inside: open the file and see the sender, subject, date, the first screen of the message with its attachment list and file names and sizes, plus the file check-up. Complete message reading, attachment preview and extraction, exports, conversion and search are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app." } },
    { "@type": "Question", "name": "Can I convert a MSG file to EML or PDF on iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "Yes, with Pro. MSG to EML rewrites the message as a standard MIME file with its headers, body parts and every attachment; the PDF export renders the message with an attachment table and extracts the attachments as separate original files. Both run on the device, with no server involved." } },
    { "@type": "Question", "name": "What is the difference between a MSG file and an OFT file?", "acceptedAnswer": { "@type": "Answer", "text": "They are the same Outlook container family. A MSG file stores a finished message — sender, subject, body, recipients and attachments. An OFT file stores a message template: the layout and text of a form meant to be reused. Winmail Reader opens both in the same reader." } },
    { "@type": "Question", "name": "Are attachments inside a MSG file readable?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Every attachment is listed with its original file name and size in the free tier, and with Pro it can be previewed, extracted one at a time or all at once, and saved to Files or shared with another app. The original files keep their own names and formats." } },
    { "@type": "Question", "name": "Does the file get uploaded anywhere?", "acceptedAnswer": { "@type": "Answer", "text": "No. Decoding, previewing and exporting all happen on the iPhone or iPad: no account, no uploads, and the original file is opened read-only so what you received is never modified." } }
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
    { "@type": "ListItem", "position": 4, "name": "How to open MSG files on iPhone or iPad — without Outlook", "item": "https://lababacy.com/winmail/guides/how-to-open-msg-files-on-iphone/" }
  ]
}
</script>
