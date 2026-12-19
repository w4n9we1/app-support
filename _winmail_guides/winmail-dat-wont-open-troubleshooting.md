---
layout: winmail
title: "winmail.dat won't open? What to check first"
description: "A winmail.dat that will not open on iPhone is usually truncated, renamed or not TNEF at all. The free on-device check-up says which, and what can still be read."
canonical: "https://lababacy.com/winmail/guides/winmail-dat-wont-open-troubleshooting/"
image: "/assets_og/og-winmail.png"
date: "2026-12-19"
seo:
  type: WebPage
---

<p class="answer">A winmail.dat file that will not open usually has one of three causes: the copy was cut short, the file is not TNEF at all, or the Outlook message inside is incomplete. Winmail Reader's free file check-up names what the file really is, and offers to show the recovered part when only part of it can be read.</p>

## Why a winmail.dat file will not open

A winmail.dat attachment is an Outlook TNEF package. Nothing built into iOS opens one — Mail reads mailboxes and MIME messages, and Files has no decoder for TNEF — so first separate "no reader on this device" from a problem with the file itself. When a reader is installed and the file still will not open, the cause is usually one of these:

- **The copy is incomplete.** Attachments fetched over a weak connection are often cut short, so the container ends before its last block and only part of the message can be read. Saving the attachment a second time is the first thing to try.
- **The file is not TNEF.** Mail gateways rename attachments (`ATT00001.dat`, `message.tnef`), and ordinary files end in `.dat` too. A file that is not a TNEF container will never decode as one; the [winmail.dat vs TNEF guide](/winmail/guides/winmail-dat-vs-tnef/) explains the names.
- **The message is damaged.** A TNEF package that lost part of its body or attachment data cannot be read in full by anything. The app reports what it could read instead of pretending the file is fine.
- **The content is protected.** A message signed or encrypted with S/MIME is not something an ordinary decoder can read, and Winmail Reader does not decrypt encrypted mail.
- **The file is something else wearing the name.** A `.dat` from another program, or an archive renamed by hand, is a different format that happens to share the extension.

## What the free file check-up tells you

The check-up runs before a message is shown and is free in every format. It reads the file's contents rather than trusting the extension, and it reports in plain language:

| What the check-up reports | What it means for a file that will not open |
|---|---|
| Format recognised from the bytes, with a confidence | The contents say what the extension may not. A `.dat` that really is TNEF is read as TNEF; a file that is not TNEF is named for what it actually is. |
| Only part of the message could be decoded | The file is truncated or damaged. The app offers to show the recovered part — the part that is genuinely there — and says the rest could not be read. |
| Protected content | The message body is protected (S/MIME signed or encrypted). The state is explained instead of failing with a generic error; the app does not decrypt it. |
| Not an email file | A `.dat` from another program gets a plain explanation of what the file is, rather than a failed decode. |

The check-up opens the file as a copy, so the original attachment is never modified. The privacy note under it says that the decode ran on your device: files never leave your device, with no account and no uploads.

## How to check a winmail.dat file that will not open

<ol class="steps">
<li><strong>Save the attachment again.</strong> Save it from Mail a second time, or copy it over again by AirDrop or iCloud Drive. A partial download is the most common reason a winmail.dat file will not open, and a fresh copy fixes it without any tools.</li>
<li><strong>Open the file in Winmail Reader.</strong> Tap the file in Files or choose Winmail Reader in the share sheet — the app runs on iPhone and iPad with iOS 17.0+ / iPadOS 17.0+. The file check-up runs first and names the detected format, how confident the detection is, and what it found.</li>
<li><strong>Read the check-up before retrying anything.</strong> It separates a truncated or damaged container from a file that is not TNEF at all, and from protected content. When only part of the message could be decoded, the app offers to show the recovered part.</li>
<li><strong>Look inside what could be read.</strong> The sender, subject, first screen of the message and the full attachment list are free to see. Full reading, attachment previews and extraction, exports and search are part of the one-time Pro purchase, and the check-up itself stays free.</li>
<li><strong>Ask the sender to resend.</strong> If the file is genuinely truncated the missing data is gone, so ask for the message again in HTML or plain text, or for the attachment sent directly. The sender-side settings are in <a href="/winmail/guides/why-outlook-sends-winmail-dat/">why Outlook sends a winmail.dat file</a>.</li>
</ol>

## What Winmail Reader does not do

It does not repair a damaged or truncated file: it decodes what is there and reports the rest. It does not decrypt encrypted mail, and it does not guess at a file it cannot identify — if the contents do not match a supported format, the check-up says so. Getting a fresh copy from the sender is the reliable fix for a truncated attachment.

## Free to look inside, Pro when the file opens

Free to look inside: open every supported format, see the file check-up, the sender, subject and first screen of any message, the attachment list, the folder tree of a mailbox archive with a preview of its first messages, the first page of an XPS document, and the recent-files list.

Pro — a single one-time purchase — unlocks full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing across every folder, PDF and format exports, full-text search and resending. An optional monthly subscription is also available, priced as shown in the app.

## Frequently asked questions

<details>
<summary>Why will my winmail.dat file not open on iPhone?</summary>
<p>Usually because the copy is incomplete — an attachment that was cut short while downloading — or because the file is not TNEF at all, for example a plain .dat from another program. A damaged message or protected content (S/MIME signed or encrypted) are the other common causes. The free file check-up in Winmail Reader names which one it is before anything is decoded.</p>
</details>

<details>
<summary>Is my winmail.dat file corrupted, or is the copy incomplete?</summary>
<p>The check-up tells them apart. An incomplete copy is reported as a file that only partly decoded; a file that is not TNEF is named for what it actually is. In both cases the first step is to save the attachment again from Mail or copy it over once more — a partial download is the most common reason a winmail.dat file will not open.</p>
</details>

<details>
<summary>Can a damaged winmail.dat file be repaired?</summary>
<p>No. Winmail Reader decodes what is in the file and reports what it could read; it does not repair a truncated or damaged container. When part of the message can still be decoded, the app offers to show that recovered part. For anything that is missing, ask the sender to resend in HTML or plain text, or to send the attachment directly.</p>
</details>

<details>
<summary>What does "protected content" mean in the check-up?</summary>
<p>The message is signed or encrypted with S/MIME (or a similar protection), so its body cannot be decoded as ordinary mail. Winmail Reader names that state instead of failing with a generic error, and it does not decrypt encrypted messages. Ask the sender for an unprotected copy if you need to read it on the phone.</p>
</details>

<details>
<summary>Which formats does Winmail Reader open?</summary>
<p>winmail.dat (TNEF), MSG, OFT, EML, MHT, XPS, MBOX, PST, OST and OLM, all decoded on-device on iPhone or iPad with iOS 17.0+. The file check-up runs for every one of them, and a file that is not one of these formats is reported as what it is rather than forced through a decoder.</p>
</details>

<details>
<summary>What if the .dat file is not a winmail.dat file at all?</summary>
<p>The check-up reads the contents, not the extension. A .dat that is not TNEF is explained as the kind of file it actually is, and a winmail.dat that arrived under another name — ATT00001.dat, message.tnef — is still recognised as TNEF. Format details are in the winmail.dat guide and the TNEF comparison on this site.</p>
</details>

## Related

- [winmail.dat / TNEF — what the file is](https://lababacy.com/winmail/formats/winmail-dat/)
- [How to open a winmail.dat file on iPhone](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [Why does Outlook send a winmail.dat file?](https://lababacy.com/winmail/guides/why-outlook-sends-winmail-dat/)
- [What is a winmail.dat file?](https://lababacy.com/winmail/guides/what-is-winmail-dat/)
- [winmail.dat vs TNEF: what's the difference?](https://lababacy.com/winmail/guides/winmail-dat-vs-tnef/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-19*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "winmail.dat won't open? What to check first",
  "description": "A winmail.dat that will not open on iPhone is usually truncated, renamed or not TNEF at all. The free on-device check-up says which, and what can still be read.",
  "datePublished": "2026-12-19",
  "dateModified": "2026-12-19",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/winmail-dat-wont-open-troubleshooting/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to check a winmail.dat file that will not open",
  "description": "Save the attachment again, open it in Winmail Reader, read the free file check-up, look inside what could be read, and ask the sender to resend if the file is truncated.",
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
      "name": "Save the attachment again.",
      "text": "Save the attachment again. Save it from Mail a second time, or copy it over again by AirDrop or iCloud Drive. A partial download is the most common reason a winmail.dat file will not open, and a fresh copy fixes it without any tools."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Open the file in Winmail Reader.",
      "text": "Open the file in Winmail Reader. Tap the file in Files or choose Winmail Reader in the share sheet — the app runs on iPhone and iPad with iOS 17.0+ / iPadOS 17.0+. The file check-up runs first and names the detected format, how confident the detection is, and what it found."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Read the check-up before retrying anything.",
      "text": "Read the check-up before retrying anything. It separates a truncated or damaged container from a file that is not TNEF at all, and from protected content. When only part of the message could be decoded, the app offers to show the recovered part."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Look inside what could be read.",
      "text": "Look inside what could be read. The sender, subject, first screen of the message and the full attachment list are free to see. Full reading, attachment previews and extraction, exports and search are part of the one-time Pro purchase, and the check-up itself stays free."
    },
    {
      "@type": "HowToStep",
      "position": 5,
      "name": "Ask the sender to resend.",
      "text": "Ask the sender to resend. If the file is genuinely truncated the missing data is gone, so ask for the message again in HTML or plain text, or for the attachment sent directly. The sender-side settings are in why Outlook sends a winmail.dat file."
    }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Why will my winmail.dat file not open on iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "Usually because the copy is incomplete — an attachment that was cut short while downloading — or because the file is not TNEF at all, for example a plain .dat from another program. A damaged message or protected content (S/MIME signed or encrypted) are the other common causes. The free file check-up in Winmail Reader names which one it is before anything is decoded." } },
    { "@type": "Question", "name": "Is my winmail.dat file corrupted, or is the copy incomplete?", "acceptedAnswer": { "@type": "Answer", "text": "The check-up tells them apart. An incomplete copy is reported as a file that only partly decoded; a file that is not TNEF is named for what it actually is. In both cases the first step is to save the attachment again from Mail or copy it over once more — a partial download is the most common reason a winmail.dat file will not open." } },
    { "@type": "Question", "name": "Can a damaged winmail.dat file be repaired?", "acceptedAnswer": { "@type": "Answer", "text": "No. Winmail Reader decodes what is in the file and reports what it could read; it does not repair a truncated or damaged container. When part of the message can still be decoded, the app offers to show that recovered part. For anything that is missing, ask the sender to resend in HTML or plain text, or to send the attachment directly." } },
    { "@type": "Question", "name": "What does \"protected content\" mean in the check-up?", "acceptedAnswer": { "@type": "Answer", "text": "The message is signed or encrypted with S/MIME (or a similar protection), so its body cannot be decoded as ordinary mail. Winmail Reader names that state instead of failing with a generic error, and it does not decrypt encrypted messages. Ask the sender for an unprotected copy if you need to read it on the phone." } },
    { "@type": "Question", "name": "Which formats does Winmail Reader open?", "acceptedAnswer": { "@type": "Answer", "text": "winmail.dat (TNEF), MSG, OFT, EML, MHT, XPS, MBOX, PST, OST and OLM, all decoded on-device on iPhone or iPad with iOS 17.0+. The file check-up runs for every one of them, and a file that is not one of these formats is reported as what it is rather than forced through a decoder." } },
    { "@type": "Question", "name": "What if the .dat file is not a winmail.dat file at all?", "acceptedAnswer": { "@type": "Answer", "text": "The check-up reads the contents, not the extension. A .dat that is not TNEF is explained as the kind of file it actually is, and a winmail.dat that arrived under another name — ATT00001.dat, message.tnef — is still recognised as TNEF. Format details are in the winmail.dat guide and the TNEF comparison on this site." } }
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
    { "@type": "ListItem", "position": 4, "name": "winmail.dat won't open? What to check first", "item": "https://lababacy.com/winmail/guides/winmail-dat-wont-open-troubleshooting/" }
  ]
}
</script>
