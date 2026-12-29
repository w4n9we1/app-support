---
layout: winmail
title: "How to save an email as a PDF with attachments"
description: "Save an email as a PDF on iPhone or iPad and keep its attachments intact: the message in the PDF, the files saved separately as the originals they were sent as."
canonical: "https://lababacy.com/winmail/guides/how-to-save-an-email-as-a-pdf-with-attachments/"
image: "/assets_og/og-winmail.png"
date: "2026-12-30 00:05:00 +0800"
seo:
  type: WebPage
---

<p class="answer">To save an email as a PDF with its attachments intact, export the message to PDF and extract the attached files as originals. On iPhone or iPad, Winmail Reader renders the message — sender, recipients, date, subject and body — into a PDF with an attachment table, and saves each attachment separately, byte for byte, entirely on-device.</p>

## What "attachments intact" means for a PDF

A PDF is a fixed page document, and email attachments are files of their own — a PDF attached to a message is a real PDF, a spreadsheet is a real spreadsheet. To keep both intact, the job splits in two:

- **The message goes into the PDF.** Sender, recipients, date, subject and the body are rendered at page width, followed by a table listing every attachment with its file name and size. Long messages paginate rather than being cut off.
- **The attached files are saved separately as originals.** Each attachment is extracted as the file it was sent as, with its original name — not converted, not re-encoded and not flattened into a picture inside the PDF.

That is how Winmail Reader's PDF export works: the PDF carries the message and the attachment list, and the files themselves are kept as the originals they were. Nothing is lost in translation, because nothing is translated.

## Which emails can be saved this way

Winmail Reader opens the message formats legacy email lives in on iPhone and iPad (iOS 17.0+ / iPadOS 17.0+):

- **Single messages:** EML/EMLX, MSG/OFT, MHT/MHTML and winmail.dat (Outlook's TNEF wrapper — the real message and its attachments sit inside that one file).
- **Mailbox archives:** messages inside MBOX, PST, OST and OLM archives can be exported the same way, straight from the folder tree.

Outlook's Rich Text Format quirk is handled too. When a message arrives with its attachments wrapped in a winmail.dat (TNEF) package, the decoder reads that wrapper and lists the actual files inside it, so each one can be extracted under its own name instead of arriving as one anonymous `.dat` file.

## How to save an email as a PDF with its attachments intact

<ol class="steps">
<li><strong>Install Winmail Reader</strong> from the App Store (iOS 17.0+ / iPadOS 17.0+). It is free to look inside.</li>
<li><strong>Open the email.</strong> Save the attachment from Mail to Files and open it, or tap Share and pick Winmail Reader. For an archive, open the MBOX, PST, OST or OLM file and tap a message in the folder tree.</li>
<li><strong>Check what the file holds.</strong> The free file check-up reports what the file really is and how confident the detection is; the sender, subject, date, first screen of the message and the attachment list with original file names and sizes are free to see.</li>
<li><strong>Export the message as PDF.</strong> With Pro, open the message, choose PDF in the export row, and the decoded email is rendered to a PDF saved inside the app — share it or save it to Files. The attachment table listing every file name and size is part of that PDF.</li>
<li><strong>Extract the attachments as originals.</strong> From the attachment list, preview and extract one file or all of them. Each lands as the original file it was sent as; the source message is opened read-only and is never modified.</li>
</ol>

## Free to look inside, Pro when the message and files come out

Free to look inside: open every supported format, see the file check-up, the sender, subject and first screen of any message, the attachment list, the folder tree of a mailbox archive with a preview of its first messages, the first page of an XPS document, and the recent-files list.

Pro — a single one-time purchase — unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing across every folder, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app. Where a subscription is offered, it is disclosed as a subscription before any purchase.

## If an attachment is missing or will not extract

- **The message was cut short in transit.** If the file is truncated, only part of the message can be decoded. The app offers to show the recovered part and says the rest could not be read. Ask the sender to resend it or to attach the files directly.
- **The message is protected.** An S/MIME-signed or encrypted message cannot be decrypted without its key; Winmail Reader reports the state instead of pretending. Ask the sender for a plain-text copy or the files on their own.
- **The attachment is not a real file.** Some senders embed content that never existed as a separate file, or a gateway renames it. The check-up reads the bytes and says what is actually there rather than offering an extraction that cannot be right.
- **The file was damaged.** Winmail Reader does not repair damaged files. If bytes were lost before the file reached your phone, the original has to be resent.

## Frequently asked questions

<details>
<summary>How do I save an email as a PDF with its attachments intact?</summary>
<p>Open the message in Winmail Reader on your iPhone or iPad and export it to PDF — with Pro, the sender, recipients, date, subject and body are rendered into a PDF with an attachment table. The attachments themselves are extracted separately as the original files they were sent as, which keeps each one in its real format.</p>
</details>

<details>
<summary>Does the PDF include the actual attachments?</summary>
<p>No — the PDF carries the message and a table listing every attachment with its file name and size. The files are saved separately as the originals: a PDF attachment stays a real PDF, a document stays a document. Nothing is re-encoded or flattened into an image inside the PDF.</p>
</details>

<details>
<summary>Which email formats can I save as a PDF on iPhone or iPad?</summary>
<p>EML/EMLX, MSG/OFT, MHT/MHTML and winmail.dat (TNEF), plus messages inside MBOX, PST, OST and OLM archives. All of them are decoded on the device — no Outlook, no Windows PC and no upload.</p>
</details>

<details>
<summary>Is saving an email as a PDF free?</summary>
<p>No. Free to look inside: open the message and see the file check-up, the sender, subject and date, the first screen of the message and the attachment list with original file names and sizes. Writing the message out as a PDF and extracting the attachments are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

<details>
<summary>Are my attachments uploaded when I save the PDF?</summary>
<p>No. Reading the message, writing the PDF and extracting the files all happen on your iPhone or iPad: your files never leave the device, there is no account and no uploads. The original message is opened read-only, and the exported PDF stays in the app's own folder until you share it or delete it.</p>
</details>

<details>
<summary>What if an attachment is missing or will not extract?</summary>
<p>The file check-up reports what the file really is and whether it is readable. An S/MIME-signed or encrypted message cannot be decrypted without its key, and a damaged or truncated file cannot be repaired — in those cases ask the sender to resend the message or attach the files directly.</p>
</details>

## Related

- [Email to PDF — convert a message on iPhone](https://lababacy.com/winmail/formats/email-to-pdf/)
- [How to convert an email to PDF on iPhone](https://lababacy.com/winmail/guides/how-to-convert-an-email-to-pdf-on-iphone/)
- [Extract attachments — get the files out of a message or archive](https://lababacy.com/winmail/formats/extract-attachments/)
- [How to extract attachments from a winmail.dat file](https://lababacy.com/winmail/guides/how-to-extract-attachments-from-winmail-dat/)
- [How to open EML files on iPhone or iPad](https://lababacy.com/winmail/guides/how-to-open-eml-files-on-iphone/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-30*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to save an email as a PDF with attachments",
  "description": "Save an email as a PDF on iPhone or iPad and keep its attachments intact: the message in the PDF, the files saved separately as the originals they were sent as.",
  "datePublished": "2026-12-30",
  "dateModified": "2026-12-30",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-save-an-email-as-a-pdf-with-attachments/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to save an email as a PDF with its attachments intact on iPhone or iPad",
  "description": "Export the message to PDF with an attachment table and extract the attached files as originals, all on-device in Winmail Reader.",
  "totalTime": "PT2M",
  "tool": [ { "@type": "HowToTool", "name": "Winmail Reader on iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)" } ],
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Install Winmail Reader", "text": "Install Winmail Reader from the App Store (iOS 17.0+ / iPadOS 17.0+). It is free to look inside." },
    { "@type": "HowToStep", "position": 2, "name": "Open the email.", "text": "Open the email. Save the attachment from Mail to Files and open it, or tap Share and pick Winmail Reader. For an archive, open the MBOX, PST, OST or OLM file and tap a message in the folder tree." },
    { "@type": "HowToStep", "position": 3, "name": "Check what the file holds.", "text": "Check what the file holds. The free file check-up reports what the file really is and how confident the detection is; the sender, subject, date, first screen of the message and the attachment list with original file names and sizes are free to see." },
    { "@type": "HowToStep", "position": 4, "name": "Export the message as PDF.", "text": "Export the message as PDF. With Pro, open the message, choose PDF in the export row, and the decoded email is rendered to a PDF saved inside the app — share it or save it to Files. The attachment table listing every file name and size is part of that PDF." },
    { "@type": "HowToStep", "position": 5, "name": "Extract the attachments as originals.", "text": "Extract the attachments as originals. From the attachment list, preview and extract one file or all of them. Each lands as the original file it was sent as; the source message is opened read-only and is never modified." }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "How do I save an email as a PDF with its attachments intact?", "acceptedAnswer": { "@type": "Answer", "text": "Open the message in Winmail Reader on your iPhone or iPad and export it to PDF — with Pro, the sender, recipients, date, subject and body are rendered into a PDF with an attachment table. The attachments themselves are extracted separately as the original files they were sent as, which keeps each one in its real format." } },
    { "@type": "Question", "name": "Does the PDF include the actual attachments?", "acceptedAnswer": { "@type": "Answer", "text": "No — the PDF carries the message and a table listing every attachment with its file name and size. The files are saved separately as the originals: a PDF attachment stays a real PDF, a document stays a document. Nothing is re-encoded or flattened into an image inside the PDF." } },
    { "@type": "Question", "name": "Which email formats can I save as a PDF on iPhone or iPad?", "acceptedAnswer": { "@type": "Answer", "text": "EML/EMLX, MSG/OFT, MHT/MHTML and winmail.dat (TNEF), plus messages inside MBOX, PST, OST and OLM archives. All of them are decoded on the device — no Outlook, no Windows PC and no upload." } },
    { "@type": "Question", "name": "Is saving an email as a PDF free?", "acceptedAnswer": { "@type": "Answer", "text": "No. Free to look inside: open the message and see the file check-up, the sender, subject and date, the first screen of the message and the attachment list with original file names and sizes. Writing the message out as a PDF and extracting the attachments are part of Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app." } },
    { "@type": "Question", "name": "Are my attachments uploaded when I save the PDF?", "acceptedAnswer": { "@type": "Answer", "text": "No. Reading the message, writing the PDF and extracting the files all happen on your iPhone or iPad: your files never leave the device, there is no account and no uploads. The original message is opened read-only, and the exported PDF stays in the app's own folder until you share it or delete it." } },
    { "@type": "Question", "name": "What if an attachment is missing or will not extract?", "acceptedAnswer": { "@type": "Answer", "text": "The file check-up reports what the file really is and whether it is readable. An S/MIME-signed or encrypted message cannot be decrypted without its key, and a damaged or truncated file cannot be repaired — in those cases ask the sender to resend the message or attach the files directly." } }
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
    { "@type": "ListItem", "position": 4, "name": "How to save an email as a PDF with attachments", "item": "https://lababacy.com/winmail/guides/how-to-save-an-email-as-a-pdf-with-attachments/" }
  ]
}
</script>
