---
layout: winmail
title: "Why does Outlook send a winmail.dat file? (and how to stop it)"
description: "Why Microsoft Outlook attaches a winmail.dat (TNEF) file instead of your documents, what Rich Text Format has to do with it, who can switch it off, and how to open the file on iPhone."
canonical: "https://lababacy.com/winmail/guides/why-outlook-sends-winmail-dat/"
image: "/assets_og/og-winmail.png"
date: "2026-12-04"
seo:
  type: WebPage
---

<p class="answer">A winmail.dat file appears when Outlook sends a message in Rich Text Format to a recipient outside its Exchange organisation: the body, the attachments and any invitations are wrapped into one TNEF container that other mail apps cannot read. The setting is on the sender's side; on iPhone or iPad the file can still be opened on-device.</p>

## What makes Outlook attach a winmail.dat file

The cause is a single message-format setting. Microsoft Outlook can compose a message as plain text, as HTML, or as Rich Text Format. The first two travel as ordinary MIME messages that every mail app understands. Rich Text Format is Microsoft's own encoding, and outside an Exchange organisation it cannot be sent as-is — so Outlook wraps the whole message into TNEF (Transport-Neutral Encapsulation Format) and attaches the result under the default name `winmail.dat`.

That wrapper is a complete message in one object: the body as rich text, every attachment with its original file name and type, formatting, and meeting requests or contact cards where the message has them. Nothing is re-encoded and nothing is lost — which is why a PDF that comes out of a winmail.dat file is still a PDF.

There is a second, quieter reason the format keeps spreading: the setting is inherited. A reply or forward written in Outlook can pick up Rich Text Format from the message it started from, and Exchange auto-replies or delegated-send flows can produce the same wrapper. That is why the problem often follows one particular sender or one particular thread rather than appearing everywhere.

## Why you see one file instead of your documents

Your mail app has no TNEF decoder. Apple Mail, Gmail, Thunderbird and Outlook for Mac all receive the attachment exactly as it was sent — one file named `winmail.dat` — and none of them can look inside it, so the message appears to arrive with a stray attachment and none of the documents the sender mentioned.

Two details are worth knowing when you go looking for the culprit:

- **The name can change.** Some mail gateways strip the original name and rename the part `ATT00001.dat`, `ATT00002.dat` and so on. The same package still arrives, under a name that gives no hint of what it is.
- **The content type gives it away.** In the raw message source the attachment carries `application/ms-tnef`, which is the definitive marker of a TNEF part regardless of the file name.

So when somebody forwards you "the email with the invoice" and you can only see one odd `.dat` file, that file is the invoice — inside the wrapper.

## How the sender can stop sending winmail.dat

Everything that creates the wrapper lives on the sender's side, and there are three ways out, in increasing order of scope.

1. **Change the message format in Outlook.** In Outlook's options there is a mail setting for composing in Rich Text, HTML or plain text. Setting it to HTML (or plain text) stops new messages from being wrapped for external recipients.
2. **Override the format for one contact.** In a contact's properties, Outlook has an internet-format option that forces plain text, HTML, or Rich Text for that person. Useful when a single colleague is the recurring source.
3. **Switch TNEF off for the whole organisation.** An Exchange or Microsoft 365 administrator can disable TNEF for remote domains, which stops the wrapper at the server level no matter how individual clients are configured. This is the durable fix for a company-wide problem.

If you are the recipient and know the sender well, the shortest route is a one-line request: ask them to resend in HTML or plain text, or to attach the files again. A resend usually arrives intact.

## What to do on iPhone or iPad when you receive one

You do not have to ask anyone.

<ol class="steps">
<li><strong>Save the attachment.</strong> In Mail, long-press the <code>winmail.dat</code> or <code>ATT00001.dat</code> file and choose <em>Save to Files</em>, or tap Share and pick Winmail Reader. Files arriving through Files, iCloud Drive or another app work the same way.</li>
<li><strong>Open it in Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged — useful when the name gives nothing away.</li>
<li><strong>Look inside for free.</strong> You see the sender, subject and first screen of the message, plus the complete attachment list with original names and sizes — enough to confirm the file really holds what the sender said it did.</li>
<li><strong>Unlock the rest with Pro.</strong> Full message reading, attachment preview and extraction, full archive browsing, PDF and format exports, and search are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

Decoding happens on the device: no account, no uploads, and the original file is opened read-only. If the wrapper ever arrives nested inside an ordinary email file — a TNEF part inside an EML message, for example — the same flow applies, and the [winmail.dat explainer](/winmail/guides/what-is-winmail-dat/) goes deeper on what the container holds.

## Frequently asked questions

<details>
<summary>Did the sender do something wrong?</summary>
<p>No. The sender's Outlook was set to Rich Text Format, which is a legitimate option and the default in some configurations. Outside their Exchange organisation that format has to be wrapped into TNEF to survive the trip, so the file you receive is a format decision on their side, not an error.</p>
</details>

<details>
<summary>Why does one colleague always send winmail.dat and others never do?</summary>
<p>Because the message format is a per-account setting that is inherited. One account, one contact entry or one thread can be set to Rich Text Format while everything else is HTML, so the wrapper only appears from that source. Changing the format for that contact, or asking them to, stops it for good.</p>
</details>

<details>
<summary>Can I fix this in my iPhone's Mail settings?</summary>
<p>No. The wrapper is created before the message is sent, so no receiving app or device setting can remove it — the fix is on the sender's side. What you can do on iPhone or iPad is open the file you received: Winmail Reader decodes the TNEF container on the device and shows the message and the attachment list.</p>
</details>

<details>
<summary>Is a winmail.dat file dangerous?</summary>
<p>Not in itself. It is a container, not an executable, and it does not run code when opened. The risk sits in whatever it carries, so treat its contents like any other email attachment: check the attachment list and the sender before you extract or forward anything.</p>
</details>

<details>
<summary>Does the file arrive wrapped if the message has no attachments?</summary>
<p>It can. TNEF carries the rich-text body and any invitations as well as attachments, so a meeting request or a formatted message with nothing attached can also reach you as a winmail.dat file. Opening it still shows the body and, where present, the calendar invitation.</p>
</details>

<details>
<summary>Will asking the sender to resend as HTML always work?</summary>
<p>Usually. A message composed in HTML or plain text travels as a standard MIME message that every mail app renders, with attachments as separate parts. It fails only when the sender's client or server forces Rich Text Format regardless of the compose setting, which is what the organisation-wide TNEF switch exists to solve.</p>
</details>

## Related

- [winmail.dat / TNEF — open it on iPhone](https://lababacy.com/winmail/formats/winmail-dat/)
- [What is a winmail.dat file?](https://lababacy.com/winmail/guides/what-is-winmail-dat/)
- [How to open a winmail.dat file on iPhone or iPad](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [Extract attachments from winmail.dat](https://lababacy.com/winmail/formats/extract-attachments/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-04*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Why does Outlook send a winmail.dat file? (and how to stop it)",
  "description": "Why Microsoft Outlook attaches a winmail.dat (TNEF) file instead of your documents, what Rich Text Format has to do with it, who can switch it off, and how to open the file on iPhone.",
  "datePublished": "2026-12-04",
  "dateModified": "2026-12-04",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/why-outlook-sends-winmail-dat/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a winmail.dat file on iPhone or iPad",
  "description": "Save the TNEF attachment from Mail, open it in Winmail Reader, and look inside on the device.",
  "tool": [ { "@type": "HowToTool", "name": "Winmail Reader for iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)" } ],
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Save the attachment", "text": "In Mail, long-press the winmail.dat or ATT00001.dat file and choose Save to Files, or tap Share and pick Winmail Reader. Files arriving through Files, iCloud Drive or another app work the same way." },
    { "@type": "HowToStep", "position": 2, "name": "Open it in Winmail Reader (iOS 17.0+ / iPadOS 17.0+)", "text": "A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged — useful when the name gives nothing away." },
    { "@type": "HowToStep", "position": 3, "name": "Look inside for free", "text": "You see the sender, subject and first screen of the message, plus the complete attachment list with original names and sizes — enough to confirm the file really holds what the sender said it did." },
    { "@type": "HowToStep", "position": 4, "name": "Unlock the rest with Pro", "text": "Full message reading, attachment preview and extraction, full archive browsing, PDF and format exports, and search are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app." }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Did the sender do something wrong?", "acceptedAnswer": { "@type": "Answer", "text": "No. The sender's Outlook was set to Rich Text Format, which is a legitimate option and the default in some configurations. Outside their Exchange organisation that format has to be wrapped into TNEF to survive the trip, so the file you receive is a format decision on their side, not an error." } },
    { "@type": "Question", "name": "Why does one colleague always send winmail.dat and others never do?", "acceptedAnswer": { "@type": "Answer", "text": "Because the message format is a per-account setting that is inherited. One account, one contact entry or one thread can be set to Rich Text Format while everything else is HTML, so the wrapper only appears from that source. Changing the format for that contact, or asking them to, stops it for good." } },
    { "@type": "Question", "name": "Can I fix this in my iPhone's Mail settings?", "acceptedAnswer": { "@type": "Answer", "text": "No. The wrapper is created before the message is sent, so no receiving app or device setting can remove it — the fix is on the sender's side. What you can do on iPhone or iPad is open the file you received: Winmail Reader decodes the TNEF container on the device and shows the message and the attachment list." } },
    { "@type": "Question", "name": "Is a winmail.dat file dangerous?", "acceptedAnswer": { "@type": "Answer", "text": "Not in itself. It is a container, not an executable, and it does not run code when opened. The risk sits in whatever it carries, so treat its contents like any other email attachment: check the attachment list and the sender before you extract or forward anything." } },
    { "@type": "Question", "name": "Does the file arrive wrapped if the message has no attachments?", "acceptedAnswer": { "@type": "Answer", "text": "It can. TNEF carries the rich-text body and any invitations as well as attachments, so a meeting request or a formatted message with nothing attached can also reach you as a winmail.dat file. Opening it still shows the body and, where present, the calendar invitation." } },
    { "@type": "Question", "name": "Will asking the sender to resend as HTML always work?", "acceptedAnswer": { "@type": "Answer", "text": "Usually. A message composed in HTML or plain text travels as a standard MIME message that every mail app renders, with attachments as separate parts. It fails only when the sender's client or server forces Rich Text Format regardless of the compose setting, which is what the organisation-wide TNEF switch exists to solve." } }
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
    { "@type": "ListItem", "position": 4, "name": "Why does Outlook send a winmail.dat file?", "item": "https://lababacy.com/winmail/guides/why-outlook-sends-winmail-dat/" }
  ]
}
</script>
