---
layout: winmail
title: "How to open a winmail.dat file on iPhone or iPad"
description: "Step-by-step: save a winmail.dat attachment from Mail, open it in Winmail Reader, and read the Outlook TNEF message and its attachments on iPhone or iPad without Outlook."
canonical: "https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/"
image: "/assets_og/og-winmail.png"
date: "2026-12-03"
seo:
  type: WebPage
---

<p class="answer">On iPhone or iPad, save the winmail.dat attachment from Mail, open it in Winmail Reader, and the TNEF container is decoded on the device: the sender, subject and first screen of the message appear free, together with the full attachment list. No Outlook, no Windows PC, nothing uploaded.</p>

## Why Mail shows winmail.dat instead of your files

A winmail.dat file is not a broken download. It is a TNEF package that Microsoft Outlook creates when a message is sent in Rich Text Format: the body, the real attachments and any calendar invitations are packed into one container, and the container is attached to the message. iPhone and iPad mail apps do not decode TNEF, so all they can show is that single file — the invoice, the PDF or the photos you were expecting appear to be missing.

Nothing is lost. The original file names and formats are stored inside the container, which is why an attachment that comes out of a winmail.dat file is still a PDF and not a renamed blob. If you want the longer explanation of what the format is and why Outlook produces it, see [what a winmail.dat file is](/winmail/guides/what-is-winmail-dat/).

## How to open a winmail.dat file on iPhone or iPad

<ol class="steps">
<li><strong>Save the attachment.</strong> In Mail, long-press the winmail.dat attachment and choose <em>Save to Files</em>, or tap Share and pick Winmail Reader. Files that arrive through Files, iCloud Drive or another app work the same way.</li>
<li><strong>Open it in Winmail Reader.</strong> The app runs on iOS 17.0+ and iPadOS 17.0+. A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged.</li>
<li><strong>Look inside for free.</strong> You see the sender, subject and first screen of the message, plus the complete attachment list with names and sizes — enough to confirm the file holds what you were expecting.</li>
<li><strong>Unlock the rest with Pro.</strong> Full message reading, attachment preview and extraction, PDF and format exports, and search are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

## What you can see before paying anything

The free tier is built around a single question: what is in this file? Opening a winmail.dat file is free, and so is everything you need to decide whether it matters:

- the sender, subject and date, and the first screen of the message
- the complete attachment list, with original file names and sizes
- the file check-up, which reports what the file really is and how confident the detection is
- the recent-files list, so a file saved earlier is one tap away

Pro is a one-time purchase and covers the part where content leaves the file: full message reading, attachment previews and extraction, PDF and EML/HTML/TXT/RTF exports, MSG to EML, XPS to PDF, full-text search across a mailbox, and resending a message.

## If the winmail.dat file will not open

Three things are worth checking before you assume the file is corrupt. First, the name: some mail systems rename the TNEF part to `ATT00001.dat` or similar, so a file with an unexpected name may still be the same package. Second, the download: a partially saved attachment is common when mail is fetched over a weak connection, so save it again from Mail. Third, the file type: the check-up tells you whether the data is really TNEF or something else wearing a `.dat` extension.

A file that fails the check-up is usually truncated or was never a complete message; in that case ask the sender to resend it as HTML or plain text instead of Rich Text. Winmail Reader reports what it finds and does not claim to repair damaged files.

## Frequently asked questions

<details>
<summary>Do I need Microsoft Outlook to open a winmail.dat file?</summary>
<p>No. Winmail Reader decodes TNEF on the iPhone or iPad itself, so you do not need Outlook, Exchange, a Microsoft 365 account or a Windows PC. Save the file from Mail and open it in the app.</p>
</details>

<details>
<summary>Does opening a winmail.dat file on iPhone upload my file?</summary>
<p>No. Decoding runs entirely on the device: no account and no uploads. The original file is opened read-only, and decoded copies stay inside the app's sandbox until you delete them.</p>
</details>

<details>
<summary>Can I open a winmail.dat file on an iPad as well?</summary>
<p>Yes. The same app runs on iPhone and iPad from iOS 17.0 / iPadOS 17.0 onwards, and opening the file works the same way: save it from Mail or Files, then open it in Winmail Reader.</p>
</details>

<details>
<summary>Why is the attachment sometimes called ATT00001.dat?</summary>
<p>Some mail servers rewrite the name of the TNEF attachment, so the same Outlook package can arrive as ATT00001.dat, ATT00002.dat or another numbered name. It is still a winmail.dat file inside, and the check-up confirms it before you open anything.</p>
</details>

<details>
<summary>Can I get the attachments out of the winmail.dat file?</summary>
<p>Yes. The attachment list is visible for free; previewing and extracting the original files, one at a time or all at once, is part of the one-time Pro purchase. Extraction works for winmail.dat, MSG/OFT, EML and MHT messages.</p>
</details>

<details>
<summary>What if the winmail.dat file looks damaged?</summary>
<p>Save the attachment again first — a partial download is the most common cause. If the file is genuinely truncated, ask the sender to resend the message in HTML or plain text. Winmail Reader reports what the check-up finds but does not repair damaged files.</p>
</details>

## Related

- [winmail.dat / TNEF — open it on iPhone](https://lababacy.com/winmail/formats/winmail-dat/)
- [What is a winmail.dat file?](https://lababacy.com/winmail/guides/what-is-winmail-dat/)
- [Extract attachments from winmail.dat](https://lababacy.com/winmail/formats/extract-attachments/)
- [winmail.dat to PDF](https://lababacy.com/winmail/formats/winmail-dat-to-pdf/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-03*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to open a winmail.dat file on iPhone or iPad",
  "description": "Step-by-step: save a winmail.dat attachment from Mail, open it in Winmail Reader, and read the Outlook TNEF message and its attachments on iPhone or iPad without Outlook.",
  "datePublished": "2026-12-03",
  "dateModified": "2026-12-03",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a winmail.dat file on iPhone or iPad",
  "description": "Save a winmail.dat attachment from Mail and open it in Winmail Reader, where the Outlook TNEF container is decoded on the device.",
  "totalTime": "PT2M",
  "tool": [ { "@type": "HowToTool", "name": "Winmail Reader on iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)" } ],
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Save the attachment", "text": "In Mail, long-press the winmail.dat attachment and choose Save to Files, or tap Share and pick Winmail Reader. Files that arrive through Files, iCloud Drive or another app work the same way." },
    { "@type": "HowToStep", "position": 2, "name": "Open it in Winmail Reader", "text": "The app runs on iOS 17.0+ and iPadOS 17.0+. A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged." },
    { "@type": "HowToStep", "position": 3, "name": "Look inside for free", "text": "You see the sender, subject and first screen of the message, plus the complete attachment list with names and sizes — enough to confirm the file holds what you were expecting." },
    { "@type": "HowToStep", "position": 4, "name": "Unlock the rest with Pro", "text": "Full message reading, attachment preview and extraction, PDF and format exports, and search are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app." }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Do I need Microsoft Outlook to open a winmail.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "No. Winmail Reader decodes TNEF on the iPhone or iPad itself, so you do not need Outlook, Exchange, a Microsoft 365 account or a Windows PC. Save the file from Mail and open it in the app." } },
    { "@type": "Question", "name": "Does opening a winmail.dat file on iPhone upload my file?", "acceptedAnswer": { "@type": "Answer", "text": "No. Decoding runs entirely on the device: no account and no uploads. The original file is opened read-only, and decoded copies stay inside the app's sandbox until you delete them." } },
    { "@type": "Question", "name": "Can I open a winmail.dat file on an iPad as well?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. The same app runs on iPhone and iPad from iOS 17.0 / iPadOS 17.0 onwards, and opening the file works the same way: save it from Mail or Files, then open it in Winmail Reader." } },
    { "@type": "Question", "name": "Why is the attachment sometimes called ATT00001.dat?", "acceptedAnswer": { "@type": "Answer", "text": "Some mail servers rewrite the name of the TNEF attachment, so the same Outlook package can arrive as ATT00001.dat, ATT00002.dat or another numbered name. It is still a winmail.dat file inside, and the check-up confirms it before you open anything." } },
    { "@type": "Question", "name": "Can I get the attachments out of the winmail.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. The attachment list is visible for free; previewing and extracting the original files, one at a time or all at once, is part of the one-time Pro purchase. Extraction works for winmail.dat, MSG/OFT, EML and MHT messages." } },
    { "@type": "Question", "name": "What if the winmail.dat file looks damaged?", "acceptedAnswer": { "@type": "Answer", "text": "Save the attachment again first — a partial download is the most common cause. If the file is genuinely truncated, ask the sender to resend the message in HTML or plain text. Winmail Reader reports what the check-up finds but does not repair damaged files." } }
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
    { "@type": "ListItem", "position": 4, "name": "How to open a winmail.dat file on iPhone or iPad", "item": "https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/" }
  ]
}
</script>
