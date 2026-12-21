---
layout: winmail
title: "What is an ATT00001.dat file? (winmail.dat)"
description: "An ATT00001.dat attachment is a name a mail gateway gives an unnamed part, usually the Outlook winmail.dat (TNEF) package. What it holds and how to open it."
canonical: "https://lababacy.com/winmail/guides/what-is-att00001-dat/"
image: "/assets_og/og-winmail.png"
date: "2026-12-21"
seo:
  type: WebPage
---

<p class="answer">An ATT00001.dat file is an email attachment a mail gateway named for you because the original name did not survive the trip. It is usually the Outlook TNEF part — the same package as winmail.dat — carrying the message body and its attachments. Winmail Reader opens it on iPhone or iPad, entirely on-device.</p>

## Where the name ATT00001.dat comes from

Mail travels between servers as MIME parts, and each part is supposed to carry a file name in its header. When a part arrives without one — or with a name the server cannot pass along — the server or gateway has to invent something, so it numbers the parts instead: `ATT00001.dat`, `ATT00002.dat` for the second, and so on within the message. The `.dat` extension is the generic bucket, not a format. Many unrelated programs use `.dat` for their own data, and nothing in the name says what is inside.

That is also why two attachments with the same content can arrive as `winmail.dat`, `message.tnef` or `ATT00001.dat`: all three are labels the transport applied to a part whose real identity is described by its content type, not by its name.

## Why it is usually winmail.dat

Outlook composes a message in Rich Text Format by default, and it wraps a Rich Text message in TNEF (Transport Neutral Encapsulation Format) before it leaves. TNEF is how Outlook carries rich text, the attachment list, meeting requests and contact cards in one package. When the message crosses into a mail system that is not Exchange, that TNEF package travels as a single MIME part. Depending on the sender's settings and the servers in between, that part reaches you as `winmail.dat`, as `message.tnef`, or as the unnamed `ATT00001.dat`.

Its content type is the giveaway: a part sent as `application/ms-tnef` is TNEF whichever file name it arrives under. On iPhone and iPad, Mail displays the part as a file attachment and leaves it to you to open — nothing built into iOS decodes TNEF, and Files has no reader for it. The [winmail.dat vs TNEF guide](/winmail/guides/winmail-dat-vs-tnef/) covers the naming, and [why Outlook sends a winmail.dat file](/winmail/guides/why-outlook-sends-winmail-dat/) covers the sender side.

## Is ATT00001.dat always a winmail.dat file?

No. The name is generated for any part that arrived without a usable file name, so an `ATT00001.dat` can be something else entirely — an unnamed file the gateway could not classify, or a `.dat` belonging to another program. The content is what decides, and that is exactly what the free file check-up in Winmail Reader reads: the bytes, not the extension.

| What the check-up reports | What it means for an ATT00001.dat file |
|---|---|
| A format recognised from the bytes, with a confidence | The contents say what the extension may not. A TNEF container is read as TNEF whatever it was called. |
| Not an email file | The attachment is something else, and the app explains what kind of file it is rather than forcing it through a decoder. |
| Only part of the message could be decoded | The copy is truncated or damaged. The app offers to show the recovered part and says the rest could not be read. |
| Protected content | The message body is protected (S/MIME signed or encrypted). The state is explained, and the app does not decrypt it. |

Renaming the file does not change any of this. Calling it `winmail.dat`, `message.tnef` or `ATT00001.tnef` leaves the bytes as they are, and iOS still has nothing that will decode them — a reader that understands TNEF has to open the contents.

## How to open an ATT00001.dat file on iPhone

<ol class="steps">
<li><strong>Save the attachment.</strong> In Mail, tap the attachment and choose Save to Files, or share it straight to Winmail Reader from the share sheet. Only a copy is opened, so the original attachment is never modified.</li>
<li><strong>Open the file in Winmail Reader.</strong> Tap it in Files, or pick Winmail Reader in the share sheet — the app runs on iPhone and iPad with iOS 17.0+ / iPadOS 17.0+.</li>
<li><strong>Read the free file check-up.</strong> It reads the contents, names the format it detected and how confident the detection is, and tells you whether the unnamed part really is a TNEF package or something else.</li>
<li><strong>Look inside what is free.</strong> The sender, subject, the first screen of the message and the attachment list — with the original names and sizes of the files inside — are free to see.</li>
<li><strong>Unlock the rest with Pro, or ask for a resend.</strong> The one-time purchase unlocks full reading of the message, attachment previews and extraction, PDF and format exports, and search. If the attachment is genuinely truncated, ask the sender to resend in HTML or plain text, or to send the file directly.</li>
</ol>

## Free to look inside, Pro when the file opens

Free to look inside: open every supported format, see the file check-up, the sender, subject and first screen of any message, the attachment list, the folder tree of a mailbox archive with a preview of its first messages, the first page of an XPS document, and the recent-files list.

Pro — a single one-time purchase — unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing across every folder, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app.

## Frequently asked questions

<details>
<summary>What is an ATT00001.dat file?</summary>
<p>It is a name a mail gateway gave to an attachment that arrived without a usable file name. In most mailboxes it is the Outlook TNEF part — the same package as winmail.dat — which carries the message body and the files the sender attached. The name itself says nothing about the content; the bytes do.</p>
</details>

<details>
<summary>Why is my attachment called ATT00001.dat instead of winmail.dat?</summary>
<p>Both are labels applied to a TNEF part in transit. Outlook wraps a Rich Text message in TNEF; when that package crosses into a mail system that is not Exchange it travels as one MIME part, and a server or gateway that cannot pass a file name along numbers the unnamed parts in order: ATT00001.dat, ATT00002.dat. The contents are the same either way, and the content type application/ms-tnef confirms it.</p>
</details>

<details>
<summary>Is ATT00001.dat always a winmail.dat file?</summary>
<p>No. Any unnamed part can receive that name, including a file whose type the gateway could not classify or a .dat from another program. Winmail Reader's free file check-up reads the contents and names the format it actually finds, or explains what the file is instead of decoding it.</p>
</details>

<details>
<summary>Can I rename ATT00001.dat to winmail.dat or .tnef to open it?</summary>
<p>Renaming does not decode anything — the bytes stay the same, and iOS still has no TNEF reader, so Mail and Files will not open it either way. A reader that understands TNEF has to decode the contents; the file name is only a label.</p>
</details>

<details>
<summary>How do I open an ATT00001.dat attachment on iPhone?</summary>
<p>Save it to Files or share it to Winmail Reader on iPhone or iPad (iOS 17.0+), read the free file check-up to confirm what it is, then look inside: the sender, subject, first screen of the message and the attachment list are free to see. The one-time Pro purchase adds full reading, attachment previews and extraction, PDF and format exports, and search. Everything is decoded on-device — no account, no uploads.</p>
</details>

<details>
<summary>Is it safe to open an ATT00001.dat file?</summary>
<p>Winmail Reader decodes the message container on your device: files never leave your device, there is no account and there is no upload, and the original is opened read-only from a copy. Nothing inside the container is launched on its own — attachments are only extracted when you choose to extract them.</p>
</details>

## Related

- [winmail.dat / TNEF — what the file is](https://lababacy.com/winmail/formats/winmail-dat/)
- [What is a winmail.dat file?](https://lababacy.com/winmail/guides/what-is-winmail-dat/)
- [winmail.dat vs TNEF: what's the difference?](https://lababacy.com/winmail/guides/winmail-dat-vs-tnef/)
- [Why does Outlook send a winmail.dat file?](https://lababacy.com/winmail/guides/why-outlook-sends-winmail-dat/)
- [How to open a winmail.dat file on iPhone](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [How to extract attachments from a winmail.dat file](https://lababacy.com/winmail/guides/how-to-extract-attachments-from-winmail-dat/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-21*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "What is an ATT00001.dat file? (winmail.dat)",
  "description": "An ATT00001.dat attachment is a name a mail gateway gives an unnamed part, usually the Outlook winmail.dat (TNEF) package. What it holds and how to open it.",
  "datePublished": "2026-12-21",
  "dateModified": "2026-12-21",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/what-is-att00001-dat/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open an ATT00001.dat file on iPhone",
  "description": "Save the attachment, open it in Winmail Reader, read the free file check-up, look inside, then unlock the full message with Pro or ask the sender to resend.",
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
      "text": "Save the attachment. In Mail, tap the attachment and choose Save to Files, or share it straight to Winmail Reader from the share sheet. Only a copy is opened, so the original attachment is never modified."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Open the file in Winmail Reader.",
      "text": "Open the file in Winmail Reader. Tap it in Files, or pick Winmail Reader in the share sheet — the app runs on iPhone and iPad with iOS 17.0+ / iPadOS 17.0+."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Read the free file check-up.",
      "text": "Read the free file check-up. It reads the contents, names the format it detected and how confident the detection is, and tells you whether the unnamed part really is a TNEF package or something else."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Look inside what is free.",
      "text": "Look inside what is free. The sender, subject, the first screen of the message and the attachment list — with the original names and sizes of the files inside — are free to see."
    },
    {
      "@type": "HowToStep",
      "position": 5,
      "name": "Unlock the rest with Pro, or ask for a resend.",
      "text": "Unlock the rest with Pro, or ask for a resend. The one-time purchase unlocks full reading of the message, attachment previews and extraction, PDF and format exports, and search. If the attachment is genuinely truncated, ask the sender to resend in HTML or plain text, or to send the file directly."
    }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "What is an ATT00001.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "It is a name a mail gateway gave to an attachment that arrived without a usable file name. In most mailboxes it is the Outlook TNEF part — the same package as winmail.dat — which carries the message body and the files the sender attached. The name itself says nothing about the content; the bytes do." } },
    { "@type": "Question", "name": "Why is my attachment called ATT00001.dat instead of winmail.dat?", "acceptedAnswer": { "@type": "Answer", "text": "Both are labels applied to a TNEF part in transit. Outlook wraps a Rich Text message in TNEF; when that package crosses into a mail system that is not Exchange it travels as one MIME part, and a server or gateway that cannot pass a file name along numbers the unnamed parts in order: ATT00001.dat, ATT00002.dat. The contents are the same either way, and the content type application/ms-tnef confirms it." } },
    { "@type": "Question", "name": "Is ATT00001.dat always a winmail.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "No. Any unnamed part can receive that name, including a file whose type the gateway could not classify or a .dat from another program. Winmail Reader's free file check-up reads the contents and names the format it actually finds, or explains what the file is instead of decoding it." } },
    { "@type": "Question", "name": "Can I rename ATT00001.dat to winmail.dat or .tnef to open it?", "acceptedAnswer": { "@type": "Answer", "text": "Renaming does not decode anything — the bytes stay the same, and iOS still has no TNEF reader, so Mail and Files will not open it either way. A reader that understands TNEF has to decode the contents; the file name is only a label." } },
    { "@type": "Question", "name": "How do I open an ATT00001.dat attachment on iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "Save it to Files or share it to Winmail Reader on iPhone or iPad (iOS 17.0+), read the free file check-up to confirm what it is, then look inside: the sender, subject, first screen of the message and the attachment list are free to see. The one-time Pro purchase adds full reading, attachment previews and extraction, PDF and format exports, and search. Everything is decoded on-device — no account, no uploads." } },
    { "@type": "Question", "name": "Is it safe to open an ATT00001.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "Winmail Reader decodes the message container on your device: files never leave your device, there is no account and there is no upload, and the original is opened read-only from a copy. Nothing inside the container is launched on its own — attachments are only extracted when you choose to extract them." } }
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
    { "@type": "ListItem", "position": 4, "name": "What is an ATT00001.dat file? (winmail.dat)", "item": "https://lababacy.com/winmail/guides/what-is-att00001-dat/" }
  ]
}
</script>
