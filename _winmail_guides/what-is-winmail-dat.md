---
layout: winmail
title: "What is a winmail.dat file? (TNEF explained)"
description: "What a winmail.dat (TNEF) file is, what Outlook puts inside it, why it arrives instead of attachments, and how to open it on iPhone or iPad without Outlook."
canonical: "https://lababacy.com/winmail/guides/what-is-winmail-dat/"
image: "/assets_og/og-winmail.png"
date: "2026-12-02"
seo:
  type: WebPage
---

<p class="answer">A winmail.dat file is a TNEF package that Microsoft Outlook sends when a message uses Rich Text Format: the message body, the real attachments and any calendar invitations travel inside one opaque file that other mail apps cannot open. On iPhone or iPad, Winmail Reader decodes it on-device — no Outlook, no uploads, no account.</p>

## What is inside a winmail.dat file?

TNEF stands for Transport-Neutral Encapsulation Format — Microsoft's own way of packing a whole message into a single object. A winmail.dat file is exactly that package, saved as a mail attachment.

Inside it the message body is carried as rich text, and every attachment sits alongside as its own entry: documents, images, embedded objects, and — where the message has them — meeting requests and contact cards. The original file names and formats are preserved, which is why an invoice that comes out of a winmail.dat file is still a PDF and not a renamed blob.

| What you see | What it is |
|---|---|
| `winmail.dat` | The default name Outlook gives the TNEF attachment |
| `ATT00001.dat`, `ATT00002.dat` | Numbered names some mail systems use when the original name is unavailable |
| `application/ms-tnef` | The MIME content type of the attachment in the message source |

## Why did I get winmail.dat instead of the attachments?

Everything that causes this happens on the sender's side. When Outlook is set to send in Rich Text Format to a recipient outside its Exchange organisation, it hands the whole message to TNEF and attaches the result. Receiving clients that do not speak TNEF — Apple Mail, Gmail, Thunderbird — can only show you the attachment itself, so the documents you were sent appear to be missing.

The sender can prevent it: Outlook's options can send Rich Text messages to Internet recipients as HTML or plain text, and an administrator can turn TNEF off for external mail. On your side nothing is broken and nothing is lost — the message and its files are all inside the file you received.

## How to open a winmail.dat file on iPhone or iPad

<ol class="steps">
<li><strong>Save the file.</strong> In Mail, long-press the winmail.dat attachment and choose <em>Save to Files</em>, or tap Share and pick Winmail Reader. Files arriving through Files, iCloud Drive or another app work the same way.</li>
<li><strong>Open it in Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged.</li>
<li><strong>Look inside for free.</strong> You see the sender, subject and first screen of the message, plus the complete attachment list with names and sizes — enough to know whether the file holds what you were expecting.</li>
<li><strong>Unlock the rest with Pro.</strong> Full message reading, attachment preview and extraction, PDF and format exports, and search are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

## Free to look inside, Pro to take the files out

The free tier answers one question: what is in this file? You can open a winmail.dat file, read the sender, subject and the first screen of the message, see the full attachment list, and use the file check-up and the recent-files list — for every one of the eleven formats the app supports.

Pro is a single one-time purchase and covers the part where content leaves the file: full message reading, attachment previews and extraction, full archive browsing, PDF and EML/HTML/TXT/RTF exports, MSG to EML, XPS to PDF, full-text search and resending.

## Is it safe to open a winmail.dat file?

A winmail.dat file is not an executable and does not run code when you open it. It is a container, so the risk sits in the files it carries — treat its contents the way you would treat any other email attachment, and check the attachment list and the sender before extracting anything.

Winmail Reader opens the original read-only and decodes it on the device: no account, no uploads, and decoded copies stay inside the app's sandbox until you delete them. Online converters work the other way round — the file is uploaded to a server before you can see a single attachment, and how long that copy is kept is outside your control. For invoices, contracts or identity documents, that difference is practical rather than theoretical.

## Frequently asked questions

<details>
<summary>Is a winmail.dat file a virus?</summary>
<p>No. A winmail.dat file is a TNEF container produced by Microsoft Outlook, not an executable, and it does not run code when opened. It can still carry files that are unsafe, so treat its contents the way you would treat any email attachment: check the attachment list and the sender before you extract anything.</p>
</details>

<details>
<summary>Can I open a winmail.dat file without Outlook?</summary>
<p>Yes — on iPhone or iPad you can open it with Winmail Reader, which decodes TNEF on the device. You do not need Outlook, Exchange or a Windows PC, and the file is not uploaded anywhere.</p>
</details>

<details>
<summary>Why is the file called winmail.dat?</summary>
<p>winmail.dat is the default name Outlook gives the TNEF part when it sends a message in Rich Text Format. Some mail systems rename it to something like ATT00001.dat, which is why the same problem shows up under different file names.</p>
</details>

<details>
<summary>Are winmail.dat and TNEF the same thing?</summary>
<p>Yes. TNEF (Transport-Neutral Encapsulation Format) is the packaging format; winmail.dat is the file name Microsoft Outlook gives that package when it attaches it to a message.</p>
</details>

<details>
<summary>Can I turn a winmail.dat file into a PDF?</summary>
<p>Yes. Winmail Reader can render a decoded message as a PDF carrying the sender, recipients, date, subject, body and an attachment table, with the attachments saved as separate original files. The PDF and the other format exports are part of the one-time Pro purchase.</p>
</details>

<details>
<summary>Are my files uploaded when I open a winmail.dat file?</summary>
<p>No. Decoding runs entirely on your iPhone or iPad: no account and no uploads. The original file is opened read-only, and decoded copies stay inside the app's sandbox where you can delete them.</p>
</details>

## Related

- [winmail.dat / TNEF — open it on iPhone](https://lababacy.com/winmail/formats/winmail-dat/)
- [Extract attachments from winmail.dat](https://lababacy.com/winmail/formats/extract-attachments/)
- [winmail.dat to PDF](https://lababacy.com/winmail/formats/winmail-dat-to-pdf/)
- [Email to PDF](https://lababacy.com/winmail/formats/email-to-pdf/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-02*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "What is a winmail.dat file? (TNEF explained)",
  "description": "What a winmail.dat (TNEF) file is, what Outlook puts inside it, why it arrives instead of attachments, and how to open it on iPhone or iPad without Outlook.",
  "datePublished": "2026-12-02",
  "dateModified": "2026-12-02",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/what-is-winmail-dat/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Is a winmail.dat file a virus?", "acceptedAnswer": { "@type": "Answer", "text": "No. A winmail.dat file is a TNEF container produced by Microsoft Outlook, not an executable, and it does not run code when opened. It can still carry files that are unsafe, so treat its contents the way you would treat any email attachment: check the attachment list and the sender before you extract anything." } },
    { "@type": "Question", "name": "Can I open a winmail.dat file without Outlook?", "acceptedAnswer": { "@type": "Answer", "text": "Yes — on iPhone or iPad you can open it with Winmail Reader, which decodes TNEF on the device. You do not need Outlook, Exchange or a Windows PC, and the file is not uploaded anywhere." } },
    { "@type": "Question", "name": "Why is the file called winmail.dat?", "acceptedAnswer": { "@type": "Answer", "text": "winmail.dat is the default name Outlook gives the TNEF part when it sends a message in Rich Text Format. Some mail systems rename it to something like ATT00001.dat, which is why the same problem shows up under different file names." } },
    { "@type": "Question", "name": "Are winmail.dat and TNEF the same thing?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. TNEF (Transport-Neutral Encapsulation Format) is the packaging format; winmail.dat is the file name Microsoft Outlook gives that package when it attaches it to a message." } },
    { "@type": "Question", "name": "Can I turn a winmail.dat file into a PDF?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Winmail Reader can render a decoded message as a PDF carrying the sender, recipients, date, subject, body and an attachment table, with the attachments saved as separate original files. The PDF and the other format exports are part of the one-time Pro purchase." } },
    { "@type": "Question", "name": "Are my files uploaded when I open a winmail.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "No. Decoding runs entirely on your iPhone or iPad: no account and no uploads. The original file is opened read-only, and decoded copies stay inside the app's sandbox where you can delete them." } }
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
    { "@type": "ListItem", "position": 4, "name": "What is a winmail.dat file? (TNEF explained)", "item": "https://lababacy.com/winmail/guides/what-is-winmail-dat/" }
  ]
}
</script>
