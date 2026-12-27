---
layout: winmail
title: "How to open an EML file that arrived inside another email"
description: "An .eml attached to another message is a whole email tucked inside the outer one. Save it, open it on iPhone or iPad on-device, and look inside for free."
canonical: "https://lababacy.com/winmail/guides/how-to-open-an-eml-file-inside-another-email/"
image: "/assets_og/og-winmail.png"
date: "2026-12-28 00:05:00 +0800"
seo:
  type: WebPage
---

<p class="answer">When an .eml file arrives as an attachment, it is a complete email — headers, body and its own attachments — carried inside the outer message. On iPhone or iPad, save the attachment, open it in Winmail Reader, and the inner message is decoded on-device, with nothing uploaded.</p>

## What it means when an .eml arrives as an attachment

The message you received is a wrapper. Its own body may say only "see attached" or "forwarding this for your records", while the real message sits one layer down as a MIME part — either a file named something like `message.eml` or a part marked `message/rfc822`, which is the label MIME gives a whole message inside another.

That inner message carries its own From, To, Subject and Date headers, its own body and its own attachments. It is not a forwarded copy pasted into the outer body: the original is preserved intact, which is why someone forwarding it chose this route — nothing in the inner message gets rewritten, quoted or stripped on the way.

## Why an email arrives inside another email

Four routes put a message inside a message, and they all look the same when they reach you:

- **Forward as attachment.** Outlook on Windows, Apple Mail and Thunderbird all offer a variant of Forward as Attachment, which sends the original message as an `.eml` (or `.msg`) part instead of editing its text into the new body. Mail rules and mailbox exports use the same idea.
- **A helpdesk, ticketing or CRM system.** When a support tool relays a customer's email to you, it often attaches the original message file so the original headers and attachments are kept for the record.
- **A bounce or report.** Delivery-status notifications and abuse reports routinely attach the message they are talking about.
- **A message that was itself attached.** Someone can attach an `.eml` they received earlier, so the layers pile up.

The attached file may also be an `.msg` (Outlook on Windows) or `.mht` (a saved web page) rather than `.eml`. Winmail Reader opens all three, plus winmail.dat, MBOX, PST, OST, OLM and XPS, so the container does not have to be identified by hand.

## What is inside the attached .eml

Open the inner message and you get the email as it was sent: the sender, recipients, subject and date, the body, and every attachment that belonged to it — each still with its original file name. Two nestings are worth expecting:

- **An inner winmail.dat.** If the original message was composed in Outlook Rich Text Format, Outlook wrapped its attachments in a TNEF package — the structure behind winmail.dat. That wrapper can sit inside the `.eml` you were forwarded. Winmail Reader decodes the nested package and lists the actual files inside it, instead of showing one anonymous `winmail.dat` part.
- **Text instead of files.** A plain-text copy of a message loses formatting and attachment names; the attached `.eml` keeps them, because the parts are stored byte for byte.

## How to open an EML attached to another email on iPhone or iPad

<ol class="steps">
<li><strong>Save the attachment.</strong> In Mail, tap the attached <code>.eml</code> file and choose Save to Files, or long-press it and share it straight to Winmail Reader. Files already in iCloud Drive, Downloads or another app work the same way. Only a copy is opened, so the original attachment is never modified.</li>
<li><strong>Open the file in Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). The free file check-up reports what the file really is — a message, a TNEF package, a mailbox archive or not an email file at all — and how confident the detection is.</li>
<li><strong>Look inside the outer message for free.</strong> The sender, subject and date are shown, along with the first screen of the message and the attachment list with the original file names and sizes — enough to confirm this is the forwarded message you were sent.</li>
<li><strong>Open the inner message.</strong> Full reading of the message and the inner <code>.eml</code>'s own attachments, previews and extraction are part of Pro, the single one-time purchase. The inner message opens with its own headers, body and attachment list.</li>
<li><strong>Take the content out, if needed.</strong> Pro also covers attachment extraction, PDF and format export (EML, HTML, TXT, RTF), full-text search and resending. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

## Free to look inside, Pro when the content comes out

Free to look inside: open every supported format, see the file check-up, the sender, subject and first screen of any message, the attachment list, the folder tree of a mailbox archive with a preview of its first messages, the first page of an XPS document, and the recent-files list.

Pro — a single one-time purchase — unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing across every folder, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app. The purchase is one-time and is disclosed as a subscription before any purchase, where a subscription is offered.

## If the attached EML will not open

- **The attachment was truncated on the way.** If the outer message was cut short, only part of the inner message can be decoded. The app offers to show the recovered part and says the rest could not be read. Ask the sender to forward it again, or to attach the original files directly.
- **The inner message is protected.** An S/MIME-signed or encrypted message cannot be decrypted by any reader without the key; Winmail Reader reports the state instead of pretending. Ask the sender for a plain-text copy.
- **The file is not actually a message.** A gateway can rename anything to `.eml`. The check-up reads the bytes and says when the file is not an email file — a saved web page, a `.dat` from another program — rather than forcing it through a decoder.
- **The file was damaged.** Winmail Reader does not repair damaged files. If bytes were lost in transit, the original has to be resent.

## Frequently asked questions

<details>
<summary>What is an .eml file attached to an email?</summary>
<p>It is a complete email message — its headers, body and its own attachments — carried inside the outer message as an attachment. Mail apps and systems use this when they need to forward an original message without altering it: the inner headers and every attachment arrive exactly as they were sent.</p>
</details>

<details>
<summary>How do I open an .eml attachment on iPhone or iPad?</summary>
<p>Save the attachment to Files from Mail, or long-press it and share it to Winmail Reader. Open the saved copy in Winmail Reader (iOS 17.0+ / iPadOS 17.0+): the free check-up says what the file is, the sender, subject, first screen and attachment list are free to see, and the one-time Pro purchase unlocks full reading, attachment previews and extraction, exports and search.</p>
</details>

<details>
<summary>Why did someone send me an email inside another email?</summary>
<p>Usually because the original had to stay intact. Forward as Attachment in Outlook, Apple Mail or Thunderbird, a helpdesk or CRM relaying a customer's message, a delivery report or an abuse report all attach the original message file rather than pasting its text into the new body. That keeps the original sender, headers and attachments unchanged.</p>
</details>

<details>
<summary>Can Winmail Reader open an .eml nested inside another .eml?</summary>
<p>Yes. Each layer is decoded on the device. If the inner message is an Outlook Rich Text Format message it may contain a winmail.dat (TNEF) package; Winmail Reader decodes that nested package as well and lists the real files inside it, instead of showing a single unnamed attachment.</p>
</details>

<details>
<summary>Is opening the attached .eml free?</summary>
<p>Free to look inside: open the file, see the file check-up, the sender, subject and date, the first screen of the message and the attachment list with original file names and sizes. Complete message reading, attachment previews and extraction, PDF and format exports, full-text search and resending belong to Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

<details>
<summary>Are my files uploaded when I open an attached .eml?</summary>
<p>No. Everything is decoded on your iPhone or iPad — your files never leave the device, there is no account and no uploads. The original attachment is opened read-only from a copy, and files inside the message are only extracted when you choose to extract them.</p>
</details>

## Related

- [EML / EMLX — open a MIME message on iPhone](https://lababacy.com/winmail/formats/eml/)
- [How to open EML files on iPhone or iPad](https://lababacy.com/winmail/guides/how-to-open-eml-files-on-iphone/)
- [Open an attachment Mail shows as a blank file](https://lababacy.com/winmail/guides/how-to-open-blank-email-attachments-on-iphone/)
- [How to open a winmail.dat file on iPhone](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [How to extract attachments from a winmail.dat file](https://lababacy.com/winmail/guides/how-to-extract-attachments-from-winmail-dat/)
- [Email file formats explained: EML, MSG, PST](https://lababacy.com/winmail/guides/email-file-formats-explained/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-28*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "How to open an EML file that arrived inside another email",
  "description": "An .eml attached to another message is a whole email tucked inside the outer one. Save it, open it on iPhone or iPad on-device, and look inside for free.",
  "datePublished": "2026-12-28",
  "dateModified": "2026-12-28",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-an-eml-file-inside-another-email/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open an EML file attached to another email on iPhone or iPad",
  "description": "Save the attached .eml, open it in Winmail Reader, check what it is, look inside the outer message for free, then open the inner message with the one-time purchase.",
  "totalTime": "PT2M",
  "tool": [ { "@type": "HowToTool", "name": "Winmail Reader on iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)" } ],
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Save the attachment.", "text": "Save the attachment. In Mail, tap the attached .eml file and choose Save to Files, or long-press it and share it straight to Winmail Reader. Files already in iCloud Drive, Downloads or another app work the same way. Only a copy is opened, so the original attachment is never modified." },
    { "@type": "HowToStep", "position": 2, "name": "Open the file in Winmail Reader", "text": "Open the file in Winmail Reader (iOS 17.0+ / iPadOS 17.0+). The free file check-up reports what the file really is — a message, a TNEF package, a mailbox archive or not an email file at all — and how confident the detection is." },
    { "@type": "HowToStep", "position": 3, "name": "Look inside the outer message for free.", "text": "Look inside the outer message for free. The sender, subject and date are shown, along with the first screen of the message and the attachment list with the original file names and sizes — enough to confirm this is the forwarded message you were sent." },
    { "@type": "HowToStep", "position": 4, "name": "Open the inner message.", "text": "Open the inner message. Full reading of the message and the inner .eml's own attachments, previews and extraction are part of Pro, the single one-time purchase. The inner message opens with its own headers, body and attachment list." },
    { "@type": "HowToStep", "position": 5, "name": "Take the content out, if needed.", "text": "Take the content out, if needed. Pro also covers attachment extraction, PDF and format export (EML, HTML, TXT, RTF), full-text search and resending. An optional monthly subscription is also available, priced as shown in the app." }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "What is an .eml file attached to an email?", "acceptedAnswer": { "@type": "Answer", "text": "It is a complete email message — its headers, body and its own attachments — carried inside the outer message as an attachment. Mail apps and systems use this when they need to forward an original message without altering it: the inner headers and every attachment arrive exactly as they were sent." } },
    { "@type": "Question", "name": "How do I open an .eml attachment on iPhone or iPad?", "acceptedAnswer": { "@type": "Answer", "text": "Save the attachment to Files from Mail, or long-press it and share it to Winmail Reader. Open the saved copy in Winmail Reader (iOS 17.0+ / iPadOS 17.0+): the free check-up says what the file is, the sender, subject, first screen and attachment list are free to see, and the one-time Pro purchase unlocks full reading, attachment previews and extraction, exports and search." } },
    { "@type": "Question", "name": "Why did someone send me an email inside another email?", "acceptedAnswer": { "@type": "Answer", "text": "Usually because the original had to stay intact. Forward as Attachment in Outlook, Apple Mail or Thunderbird, a helpdesk or CRM relaying a customer's message, a delivery report or an abuse report all attach the original message file rather than pasting its text into the new body. That keeps the original sender, headers and attachments unchanged." } },
    { "@type": "Question", "name": "Can Winmail Reader open an .eml nested inside another .eml?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Each layer is decoded on the device. If the inner message is an Outlook Rich Text Format message it may contain a winmail.dat (TNEF) package; Winmail Reader decodes that nested package as well and lists the real files inside it, instead of showing a single unnamed attachment." } },
    { "@type": "Question", "name": "Is opening the attached .eml free?", "acceptedAnswer": { "@type": "Answer", "text": "Free to look inside: open the file, see the file check-up, the sender, subject and date, the first screen of the message and the attachment list with original file names and sizes. Complete message reading, attachment previews and extraction, PDF and format exports, full-text search and resending belong to Pro — a single one-time purchase. An optional monthly subscription is also available, priced as shown in the app." } },
    { "@type": "Question", "name": "Are my files uploaded when I open an attached .eml?", "acceptedAnswer": { "@type": "Answer", "text": "No. Everything is decoded on your iPhone or iPad — your files never leave the device, there is no account and no uploads. The original attachment is opened read-only from a copy, and files inside the message are only extracted when you choose to extract them." } }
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
    { "@type": "ListItem", "position": 4, "name": "How to open an EML file that arrived inside another email", "item": "https://lababacy.com/winmail/guides/how-to-open-an-eml-file-inside-another-email/" }
  ]
}
</script>
