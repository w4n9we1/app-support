---
layout: winmail
title: "winmail.dat vs TNEF: what's the difference?"
description: "winmail.dat and TNEF are the same Outlook container under two names. How the format, the file name and the MS-TNEF content type relate — and how to open either on iPhone."
canonical: "https://lababacy.com/winmail/guides/winmail-dat-vs-tnef/"
image: "/assets_og/og-winmail.png"
date: "2026-12-08"
seo:
  type: WebPage
---

<p class="answer">TNEF and winmail.dat are not two file types: TNEF is the packaging format Microsoft Outlook uses when it sends a rich-text message, and winmail.dat is the name that package usually arrives under. The format is defined by Microsoft, the name is only a label — so the same package can reach you as winmail.dat, message.tnef or ATT00001.dat.</p>

## Two words, one container

The confusion comes from the fact that one thing has a technical name and a file name, and people use them interchangeably.

- **TNEF** stands for Transport-Neutral Encapsulation Format. It is the specification — Microsoft publishes it as the MS-OXTNEF specification — for packing a whole message, its formatting, its attachments and any invitations into a single self-contained object that can travel through mail systems which do not understand Outlook's native structures.
- **winmail.dat** is the file name Outlook gives that object when it attaches it to a message. Nothing about the name is part of the format: it is the default, not a requirement.

So when a colleague says "I sent you a TNEF" and your phone shows "winmail.dat", both statements describe the same attachment. The reverse is also true: a file called `winmail.dat` is a TNEF package, and a file called `message.tnef` is the same kind of package with a different extension.

## Why the same package arrives under so many names

Mail infrastructure renames attachments constantly, which is why the same container shows up under names that look unrelated.

| What you see | What it means |
|---|---|
| `winmail.dat` | The default name Outlook gives the TNEF attachment |
| `message.tnef` / `winmail.tnef` | The same package saved with an explicit TNEF extension |
| `ATT00001.dat`, `ATT00002.dat` | Numbered names assigned by a gateway that dropped the original name |
| `application/ms-tnef` | The MIME content type of the part in the raw message source |

The MIME content type is the reliable marker: `application/ms-tnef` identifies a TNEF part regardless of what the file is called. That is also where the shorthand **MS-TNEF** comes from — "MS" for Microsoft, "TNEF" for the format — so MS-TNEF, TNEF and winmail.dat all point at one thing.

## TNEF, Rich Text Format and MIME are three different layers

These three get mixed up because they all appear in the same message, but they play separate roles.

| Layer | What it is | Where you meet it |
|---|---|---|
| MIME | The envelope of an email and its parts | Every message you receive |
| TNEF | A container that holds a whole message as one object | The `winmail.dat` attachment |
| Rich Text Format | The body's text encoding inside that container | The reason Outlook needed the container in the first place |

In short: MIME carries the mail, TNEF packages the Outlook-specific message, and RTF is the body format that made packaging necessary when the message leaves an Exchange organisation. A message can arrive as a TNEF attachment inside an ordinary MIME message — and the TNEF part can itself sit inside an EML file, which is why "the attachment inside the attachment" happens.

## A `.dat` file is not automatically TNEF

`.dat` is a generic extension, not a format. Files with that ending can be anything from a game data file to a mail gateway's dumped part, and only a look at the content tells you which one you have.

Two practical consequences:

- **Renaming does not convert.** Changing `winmail.dat` to `winmail.tnef`, or to `.zip`, does not unpack it — the bytes are unchanged and a mail app still has nothing to render. Unpacking needs a decoder, not a new extension.
- **Identification beats guessing.** A file check-up that inspects the actual bytes can tell you whether the file really is TNEF, how confident the detection is, and what to do if the file is damaged or only partly readable.

## Opening either name on iPhone or iPad

The name on the attachment changes nothing about the steps.

<ol class="steps">
<li><strong>Save the attachment.</strong> In Mail, long-press the <code>winmail.dat</code>, <code>message.tnef</code> or <code>ATT00001.dat</code> file and choose <em>Save to Files</em>, or tap Share and pick Winmail Reader. Files arriving through Files, iCloud Drive or another app work the same way.</li>
<li><strong>Open it in Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged — the useful answer when the name tells you nothing.</li>
<li><strong>Look inside for free.</strong> You see the sender, subject and first screen of the message, plus the complete attachment list with the original file names and sizes — enough to confirm the package holds what the sender described.</li>
<li><strong>Unlock the rest with Pro.</strong> Full message reading, attachment preview and extraction, full archive browsing, PDF and format exports, full-text search and resending are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

Decoding runs on the device: no account, no uploads, and the original file is opened read-only. The [winmail.dat explainer](/winmail/guides/what-is-winmail-dat/) covers what the container holds in detail, and the [TNEF hub page](/winmail/formats/winmail-dat/) covers the format itself.

## Frequently asked questions

<details>
<summary>Is a TNEF file the same as a winmail.dat file?</summary>
<p>Yes. TNEF is the name of the format, winmail.dat is the file name Outlook gives it. The bytes are identical; only the label differs. A file with a <code>.tnef</code> extension is the same package again.</p>
</details>

<details>
<summary>Can I open a winmail.dat file by renaming it to .tnef or .zip?</summary>
<p>No. Renaming changes the label, not the content, so a mail app still cannot decode it. The container has to be unpacked by something that understands TNEF — on iPhone or iPad that is Winmail Reader, which decodes it on the device.</p>
</details>

<details>
<summary>What does MS-TNEF mean?</summary>
<p>It is the same format under its MIME content type, <code>application/ms-tnef</code>: "MS" for Microsoft, "TNEF" for Transport-Neutral Encapsulation Format. You will see it in the raw source of a message, next to an attachment that appears in your mail app as winmail.dat.</p>
</details>

<details>
<summary>Is every .dat file I receive by email a TNEF package?</summary>
<p>No. <code>.dat</code> is a generic extension used by many programs, and mail gateways sometimes dump non-TNEF parts under numbered names too. A file check-up that reads the actual bytes tells you which kind of file you have before you decide what to do with it.</p>
</details>

<details>
<summary>Does a TNEF file always contain attachments?</summary>
<p>Not always. TNEF carries the rich-text body and any meeting requests or contact cards as well as attachments, so a formatted message or an invitation with nothing attached can arrive as winmail.dat too. Opening it still shows the body and, where present, the calendar invitation.</p>
</details>

<details>
<summary>Are winmail.dat and TNEF only produced by Outlook on Windows?</summary>
<p>TNEF is Outlook's own packaging for Rich Text Format messages, and the setting that produces it lives in Outlook's mail options and in Exchange or Microsoft 365 configuration. It is not something other mail apps generate, which is why the problem follows one sender or one organisation rather than every message you receive.</p>
</details>

## Related

- [winmail.dat / TNEF — open it on iPhone](https://lababacy.com/winmail/formats/winmail-dat/)
- [What is a winmail.dat file?](https://lababacy.com/winmail/guides/what-is-winmail-dat/)
- [Why does Outlook send a winmail.dat file?](https://lababacy.com/winmail/guides/why-outlook-sends-winmail-dat/)
- [How to open a winmail.dat file on iPhone or iPad](https://lababacy.com/winmail/guides/how-to-open-winmail-dat-on-iphone/)
- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-08*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "winmail.dat vs TNEF: what's the difference?",
  "description": "winmail.dat and TNEF are the same Outlook container under two names. How the format, the file name and the MS-TNEF content type relate — and how to open either on iPhone.",
  "datePublished": "2026-12-08",
  "dateModified": "2026-12-08",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/winmail-dat-vs-tnef/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"] }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open a winmail.dat, TNEF or ATT00001.dat file on iPhone or iPad",
  "description": "Save the attachment from Mail, identify it with the on-device check-up, and look inside without Outlook.",
  "tool": [ { "@type": "HowToTool", "name": "Winmail Reader for iPhone or iPad (iOS 17.0+ / iPadOS 17.0+)" } ],
  "step": [
    { "@type": "HowToStep", "position": 1, "name": "Save the attachment", "text": "In Mail, long-press the winmail.dat, message.tnef or ATT00001.dat file and choose Save to Files, or tap Share and pick Winmail Reader. Files arriving through Files, iCloud Drive or another app work the same way." },
    { "@type": "HowToStep", "position": 2, "name": "Open it in Winmail Reader (iOS 17.0+ / iPadOS 17.0+)", "text": "A check-up first reports what the file really is, how confident the detection is, and what to do if it is damaged — the useful answer when the name tells you nothing." },
    { "@type": "HowToStep", "position": 3, "name": "Look inside for free", "text": "You see the sender, subject and first screen of the message, plus the complete attachment list with the original file names and sizes — enough to confirm the package holds what the sender described." },
    { "@type": "HowToStep", "position": 4, "name": "Unlock the rest with Pro", "text": "Full message reading, attachment preview and extraction, full archive browsing, PDF and format exports, full-text search and resending are part of the one-time purchase. An optional monthly subscription is also available, priced as shown in the app." }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Is a TNEF file the same as a winmail.dat file?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. TNEF is the name of the format, winmail.dat is the file name Outlook gives it. The bytes are identical; only the label differs. A file with a .tnef extension is the same package again." } },
    { "@type": "Question", "name": "Can I open a winmail.dat file by renaming it to .tnef or .zip?", "acceptedAnswer": { "@type": "Answer", "text": "No. Renaming changes the label, not the content, so a mail app still cannot decode it. The container has to be unpacked by something that understands TNEF — on iPhone or iPad that is Winmail Reader, which decodes it on the device." } },
    { "@type": "Question", "name": "What does MS-TNEF mean?", "acceptedAnswer": { "@type": "Answer", "text": "It is the same format under its MIME content type, application/ms-tnef: \"MS\" for Microsoft, \"TNEF\" for Transport-Neutral Encapsulation Format. You will see it in the raw source of a message, next to an attachment that appears in your mail app as winmail.dat." } },
    { "@type": "Question", "name": "Is every .dat file I receive by email a TNEF package?", "acceptedAnswer": { "@type": "Answer", "text": "No. .dat is a generic extension used by many programs, and mail gateways sometimes dump non-TNEF parts under numbered names too. A file check-up that reads the actual bytes tells you which kind of file you have before you decide what to do with it." } },
    { "@type": "Question", "name": "Does a TNEF file always contain attachments?", "acceptedAnswer": { "@type": "Answer", "text": "Not always. TNEF carries the rich-text body and any meeting requests or contact cards as well as attachments, so a formatted message or an invitation with nothing attached can arrive as winmail.dat too. Opening it still shows the body and, where present, the calendar invitation." } },
    { "@type": "Question", "name": "Are winmail.dat and TNEF only produced by Outlook on Windows?", "acceptedAnswer": { "@type": "Answer", "text": "TNEF is Outlook's own packaging for Rich Text Format messages, and the setting that produces it lives in Outlook's mail options and in Exchange or Microsoft 365 configuration. It is not something other mail apps generate, which is why the problem follows one sender or one organisation rather than every message you receive." } }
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
    { "@type": "ListItem", "position": 4, "name": "winmail.dat vs TNEF: what's the difference?", "item": "https://lababacy.com/winmail/guides/winmail-dat-vs-tnef/" }
  ]
}
</script>
