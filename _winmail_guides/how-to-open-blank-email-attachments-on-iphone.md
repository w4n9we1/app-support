---
layout: winmail
title: "Open an attachment Mail shows as a blank file"
description: "When Mail shows an attachment as a blank file on iPhone, its name or type did not survive the trip. What a blank attachment usually is and how to open it on-device."
canonical: "https://lababacy.com/winmail/guides/how-to-open-blank-email-attachments-on-iphone/"
image: "/assets_og/og-winmail.png"
date: "2026-12-23"
seo:
  type: WebPage
---

<p class="answer">A blank attachment in Mail is usually an unnamed MIME part: the file arrived without a usable name or a type iOS can preview. In most mailboxes it is the Outlook winmail.dat (TNEF) package. Winmail Reader reads the bytes on iPhone or iPad and opens it on-device.</p>

## Why Mail shows an attachment as a blank file

Mail shows what the MIME part tells it. Every attachment travels as a part with two labels: a file name in its header and a content type that says what kind of data it is. When the name is missing, or arrives in an encoding a server dropped along the way, there is nothing to print under the icon — and when the content type is one iOS has no viewer for, there is nothing to preview either. The result is a generic blank file in the message.

Three things cause this most often:

- **An unnamed part.** A mail gateway or server that cannot pass the original name along numbers the parts instead (`ATT00001.dat`, `ATT00002.dat`) or leaves the name empty. The name is a label applied in transit, not a description of the content.
- **An Outlook TNEF attachment.** Outlook wraps a Rich Text Format message in TNEF, usually arriving as `winmail.dat`. iOS has no TNEF decoder, so the part shows as a file you cannot open in Mail.
- **An email file with no built-in viewer.** A `.eml`, `.msg`, `.msg`-family template (`.oft`), `.mht`, `.mbox`, `.pst`, `.ost` or `.olm` attachment is a message or archive, not a picture or document. iOS hands it to Files, and Files has nothing that opens it.

## What the blank attachment usually is

The name on a blank icon says nothing reliable, so the bytes decide. Winmail Reader's free file check-up reads the contents before anything is decoded and reports what it actually found.

| What the check-up reports | What it means for a blank attachment |
|---|---|
| A format recognised from the bytes, with a confidence | The contents are readable even though the name is missing — for example a TNEF package, an MSG, an EML/MHT message or a mailbox archive. |
| Not an email file | The attachment is something else, such as a `.dat` belonging to another program or a file whose type the gateway could not classify. The app says what it is instead of forcing it through a decoder. |
| Only part of the message could be decoded | The copy is truncated or damaged. The app offers to show the recovered part and says the rest could not be read. |
| Protected content | The message body is protected (S/MIME signed or encrypted). The state is explained, and the app does not decrypt it. |

If the attachment is an Outlook TNEF package, the [winmail.dat / TNEF format page](/winmail/formats/winmail-dat/) explains what it contains; the [ATT00001.dat guide](/winmail/guides/what-is-att00001-dat/) covers the gateway naming, and [email file formats explained](/winmail/guides/email-file-formats-explained/) compares the other email containers.

## Renaming or re-downloading does not fix a blank attachment

Renaming a blank attachment to `winmail.dat`, `message.tnef` or `ATT00001.tnef` does not change its bytes, and iOS still has no TNEF reader, so Mail and Files will not open it either way. Re-downloading from Mail only helps when the copy itself was incomplete — the message the server holds still arrives the same way.

What does help is opening the contents with a reader that understands the format. If the attachment is truncated, encrypted, or a non-email file, no app can invent the missing bytes: ask the sender to resend in HTML or plain text, attach the file directly, or share it another way. The [winmail.dat won't open guide](/winmail/guides/winmail-dat-wont-open-troubleshooting/) covers those cases in more detail.

## How to open a blank attachment on iPhone

<ol class="steps">
<li><strong>Save the attachment.</strong> In Mail, tap the blank attachment and choose Save to Files, or long-press it and share it straight to Winmail Reader. Only a copy is opened, so the original attachment is never modified.</li>
<li><strong>Open the file in Winmail Reader.</strong> Tap the saved copy in Files, or pick Winmail Reader in the share sheet — the app runs on iPhone and iPad with iOS 17.0+ / iPadOS 17.0+.</li>
<li><strong>Read the free file check-up.</strong> It reads the contents, names the format it detected and how confident the detection is, and tells you whether the blank attachment is really a TNEF package, another email format, or something else.</li>
<li><strong>Look inside what is free.</strong> The sender, subject, the first screen of the message and the attachment list — with the original names and sizes of the files inside — are free to see. A mailbox archive shows its folder tree with a preview of its first messages, and an XPS document shows its first page.</li>
<li><strong>Unlock the rest with Pro, or ask for a resend.</strong> The one-time purchase unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing, PDF and format exports, full-text search and resending. If the attachment is genuinely truncated or not an email file at all, ask the sender to resend in HTML or plain text, attach the file directly, or share it another way.</li>
</ol>

## Free to look inside, Pro when the file opens

Free to look inside: open every supported format, see the file check-up, the sender, subject and first screen of any message, the attachment list, the folder tree of a mailbox archive with a preview of its first messages, the first page of an XPS document, and the recent-files list.

Pro — a single one-time purchase — unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing across every folder, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app.

## Frequently asked questions

<details>
<summary>Why does Mail show my attachment as a blank file?</summary>
<p>Mail shows a generic blank file when the attachment arrives without a usable file name or with a content type iOS has no viewer for. The most common cause is an unnamed MIME part — the Outlook winmail.dat (TNEF) package arriving as a .dat or with no name at all — or an email file such as .eml, .msg, .mht or .mbox, which iOS hands to Files and nothing there opens.</p>
</details>

<details>
<summary>What is the blank attachment attached to an email?</summary>
<p>It is a file whose name or type did not survive the trip. If the sender uses Outlook in Rich Text Format, it is usually the TNEF package (winmail.dat) that carries the message body and its attachments. Otherwise it can be an unnamed file a gateway could not classify or a .dat from another program. Winmail Reader's free check-up reads the bytes and names the format it actually finds.</p>
</details>

<details>
<summary>Is a blank attachment always a winmail.dat file?</summary>
<p>No. Any unnamed part can appear blank, including a file whose type the mail server could not classify or a .dat belonging to another program. The contents decide, not the name: the check-up reports whether the bytes are a recognised email format, whether the file is not an email file, whether only part of the message could be decoded, or whether the content is protected.</p>
</details>

<details>
<summary>Can I open an unnamed attachment on iPhone without a computer?</summary>
<p>Yes. Save the blank attachment to Files or share it to Winmail Reader on iPhone or iPad (iOS 17.0+), read the free file check-up to see what it is, then look inside: the sender, subject, first screen of the message and attachment list are free to see. Everything is decoded on-device — no computer, no Outlook, no account and no uploads.</p>
</details>

<details>
<summary>Does Winmail Reader upload the blank attachment?</summary>
<p>No. Everything runs on your device — your files never leave it, there is no account and no uploads. The original attachment is opened read-only from a copy, and files inside the container are only extracted when you choose to extract them.</p>
</details>

<details>
<summary>What can I see for free, and what needs Pro?</summary>
<p>Free to look inside: the file check-up, sender, subject and first screen of any message, the attachment list, a mailbox archive's folder tree with a preview of its first messages, the first page of an XPS document and the recent-files list. Pro is a single one-time purchase that unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app.</p>
</details>

## Related

- [winmail.dat / TNEF — what the file is](https://lababacy.com/winmail/formats/winmail-dat/)
- [What is an ATT00001.dat file?](https://lababacy.com/winmail/guides/what-is-att00001-dat/)
- [winmail.dat won't open? What to check first](https://lababacy.com/winmail/guides/winmail-dat-wont-open-troubleshooting/)
- [How to open a winmail.dat file on iPhone](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [Email file formats explained: EML, MSG, PST](https://lababacy.com/winmail/guides/email-file-formats-explained/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-23*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Open an attachment Mail shows as a blank file",
  "description": "When Mail shows an attachment as a blank file on iPhone, its name or type did not survive the trip. What a blank attachment usually is and how to open it on-device.",
  "datePublished": "2026-12-23",
  "dateModified": "2026-12-23",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/how-to-open-blank-email-attachments-on-iphone/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a blank attachment in Mail on iPhone",
  "description": "Save the blank attachment, open it in Winmail Reader, read the free file check-up, look inside, then unlock the full message with Pro or ask the sender to resend.",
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
      "name": "Save the attachment.",
      "text": "Save the attachment. In Mail, tap the blank attachment and choose Save to Files, or long-press it and share it straight to Winmail Reader. Only a copy is opened, so the original attachment is never modified."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Open the file in Winmail Reader.",
      "text": "Open the file in Winmail Reader. Tap the saved copy in Files, or pick Winmail Reader in the share sheet — the app runs on iPhone and iPad with iOS 17.0+ / iPadOS 17.0+."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Read the free file check-up.",
      "text": "Read the free file check-up. It reads the contents, names the format it detected and how confident the detection is, and tells you whether the blank attachment is really a TNEF package, another email format, or something else."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Look inside what is free.",
      "text": "Look inside what is free. The sender, subject, the first screen of the message and the attachment list — with the original names and sizes of the files inside — are free to see. A mailbox archive shows its folder tree with a preview of its first messages, and an XPS document shows its first page."
    },
    {
      "@type": "HowToStep",
      "position": 5,
      "name": "Unlock the rest with Pro, or ask for a resend.",
      "text": "Unlock the rest with Pro, or ask for a resend. The one-time purchase unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing, PDF and format exports, full-text search and resending. If the attachment is genuinely truncated or not an email file at all, ask the sender to resend in HTML or plain text, attach the file directly, or share it another way."
    }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Why does Mail show my attachment as a blank file?", "acceptedAnswer": { "@type": "Answer", "text": "Mail shows a generic blank file when the attachment arrives without a usable file name or with a content type iOS has no viewer for. The most common cause is an unnamed MIME part — the Outlook winmail.dat (TNEF) package arriving as a .dat or with no name at all — or an email file such as .eml, .msg, .mht or .mbox, which iOS hands to Files and nothing there opens." } },
    { "@type": "Question", "name": "What is the blank attachment attached to an email?", "acceptedAnswer": { "@type": "Answer", "text": "It is a file whose name or type did not survive the trip. If the sender uses Outlook in Rich Text Format, it is usually the TNEF package (winmail.dat) that carries the message body and its attachments. Otherwise it can be an unnamed file a gateway could not classify or a .dat from another program. Winmail Reader's free check-up reads the bytes and names the format it actually finds." } },
    { "@type": "Question", "name": "Is a blank attachment always a winmail.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "No. Any unnamed part can appear blank, including a file whose type the mail server could not classify or a .dat belonging to another program. The contents decide, not the name: the check-up reports whether the bytes are a recognised email format, whether the file is not an email file, whether only part of the message could be decoded, or whether the content is protected." } },
    { "@type": "Question", "name": "Can I open an unnamed attachment on iPhone without a computer?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Save the blank attachment to Files or share it to Winmail Reader on iPhone or iPad (iOS 17.0+), read the free file check-up to see what it is, then look inside: the sender, subject, first screen of the message and attachment list are free to see. Everything is decoded on-device — no computer, no Outlook, no account and no uploads." } },
    { "@type": "Question", "name": "Does Winmail Reader upload the blank attachment?", "acceptedAnswer": { "@type": "Answer", "text": "No. Everything runs on your device — your files never leave it, there is no account and no uploads. The original attachment is opened read-only from a copy, and files inside the container are only extracted when you choose to extract them." } },
    { "@type": "Question", "name": "What can I see for free, and what needs Pro?", "acceptedAnswer": { "@type": "Answer", "text": "Free to look inside: the file check-up, sender, subject and first screen of any message, the attachment list, a mailbox archive's folder tree with a preview of its first messages, the first page of an XPS document and the recent-files list. Pro is a single one-time purchase that unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app." } }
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
    { "@type": "ListItem", "position": 4, "name": "Open an attachment Mail shows as a blank file", "item": "https://lababacy.com/winmail/guides/how-to-open-blank-email-attachments-on-iphone/" }
  ]
}
</script>
