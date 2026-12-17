---
layout: winmail
title: "Email file formats explained: EML, MSG, PST"
description: "Email file formats compared: EML, MSG, OFT, MHT, winmail.dat, MBOX, PST, OST, OLM and XPS — what each holds, when it appears, and how to open it on iPhone."
canonical: "https://lababacy.com/winmail/guides/email-file-formats-explained/"
image: "/assets_og/og-winmail.png"
date: "2026-12-17"
seo:
  type: WebPage
---

<p class="answer">An email file format is the container a saved message arrives in: EML and MHT hold a single MIME message, MSG and OFT are Outlook's Windows formats, winmail.dat is Outlook's TNEF wrapper, MBOX, PST, OST and OLM are whole-mailbox archives, and XPS is a fixed-layout document. Winmail Reader opens all of them on iPhone or iPad, on-device.</p>

## Email file formats compared

| Format | What it holds | Where it comes from | One message or a mailbox |
|---|---|---|---|
| EML / EMLX | One MIME message: headers, body parts, attachments | Most mail apps on *Save as file*; Apple Mail writes EMLX | One message |
| MSG / OFT | One Outlook message (OFT is a template, with no sender or date) | Outlook on Windows | One message |
| winmail.dat / TNEF | An Outlook message wrapped in Transport-Neutral Encapsulation Format | Outlook on Windows sending in Rich Text Format | One message |
| MHT / MHTML | A saved web page or an exported email thread | Browsers and mail tools on *Save as* | One page or thread |
| MBOX | Many messages concatenated in one plain-text file, with no index | Gmail Takeout (one file per label), Thunderbird | A mailbox |
| PST | Folders, messages, calendar items and attachments in one binary database | Outlook on Windows, archived or exported | A mailbox |
| OST | The same container family, kept as the offline cache of an Exchange or IMAP account | Outlook on Windows | A mailbox |
| OLM | A ZIP container of XML message files, directory paths standing in for folders | Outlook for Mac export | A mailbox |
| XPS / OXPS | Fixed-layout document pages, like a PDF | Windows print or save-as | A document |

The names are not interchangeable, and two of them mislead more than the rest: a `.dat` extension does not by itself mean TNEF, and an `.xps` is a case where the file is a document rather than mail at all. The [winmail.dat vs TNEF page](/winmail/guides/winmail-dat-vs-tnef/) covers the first case in detail.

## One message or a whole mailbox — why the container decides how a file opens

The format a file is written in decides what a reader has to do with it, and the formats above fall into four families:

- **MIME text.** EML, EMLX and MHT are text documents following the internet mail standards: headers first, then the body and every attachment encoded as a part inside the same file. Because they are text, any editor can open them.
- **Outlook's own containers.** MSG and OFT are compound binary files from Outlook on Windows, and winmail.dat is Outlook's TNEF wrapper carrying rich text, attachments and calendar invites inside `application/ms-tnef`. They hold one message each.
- **Mailbox databases and exports.** MBOX is plain text with one line starting `From ` marking each message and nothing indexed; PST and OST are layered binary databases that begin with a `!BDN` signature; OLM is a ZIP archive whose folders are directory paths and whose messages are XML records. These hold a mailbox, not a message.
- **Fixed-layout documents.** XPS and OXPS are OPC packages — a ZIP of XML page parts — describing pages the way a PDF does. No mail inside; they arrive through Windows print or save-as.

That difference changes what opening the file looks like. A single message opens straight into the message screen with its sender, subject, body and attachment list. An archive opens into a folder area first, because there is no single message to show until a folder is browsed. And the family also explains why renaming a file rarely helps: changing an extension does not rewrite the contents, so an `.olm` renamed to `.zip` yields XML rather than mail, and a `.dat` that is not TNEF is reported as whatever it really is.

Winmail Reader reads the contents rather than trusting the extension, and the file check-up reports the detected format and how confident that detection is.

## Common mix-ups

**EML vs MSG.** Both are one message; EML is the open MIME text that most apps write, MSG is Outlook's binary container. They carry the same things — headers, body, attachments — and Winmail Reader opens both on the phone, so there is no conversion to run first. MSG can also be exported as EML once opened; the [MSG to EML page](/winmail/formats/msg-to-eml/) describes that export.

**PST vs OST.** A PST is a data file someone saved or exported; an OST is the cache Outlook keeps tied to an Exchange or IMAP account and may be cut off mid-sync. Both are opened read-only, and neither is re-packaged into another mailbox format — there is no PST writer in the app.

**OLM vs PST.** An Outlook for Mac export is not the Windows database: the OLM is a ZIP of XML records, and a PST is a layered binary file. The app opens both; nothing converts one into the other.

**MBOX vs one message.** An MBOX file is a whole mailbox in a single plain-text document, so opening it shows a list of messages rather than one email. Gmail Takeout writes one `.mbox` per label, which is why a Takeout folder can contain several.

**winmail.dat vs an ordinary .dat file.** winmail.dat is TNEF, a package with a message and attachments inside; other `.dat` files are arbitrary data. The check-up says which one the file is instead of forcing a TNEF decode.

**XPS vs PDF.** Both are fixed-layout documents, and XPS is Microsoft's predecessor to the standardised OXPS. XPS needs its own renderer on iOS and can be exported to PDF from the app; the [XPS page](/winmail/formats/xps/) covers the format.

## How to open any of these files on iPhone or iPad

<ol class="steps">
<li><strong>Get the file into Files.</strong> For an email attachment, save it to Files or tap Share and pick Winmail Reader. For a mailbox archive or an XPS document, copy it into iCloud Drive or another Files location — keep it as it is, with nothing to unzip or convert first.</li>
<li><strong>Open it with Winmail Reader</strong> (iOS 17.0+ / iPadOS 17.0+). Tap the file in Files or use the share sheet; the file check-up reports what the file really is, how confident the detection is, and what to do if it is damaged or incomplete.</li>
<li><strong>Look inside for free.</strong> A single message shows its sender, subject and date, the first screen of the body and the attachment list. A mailbox archive shows its root folder area with a preview of the first messages. An XPS document shows the first page. The recent-files list keeps what you opened one tap away.</li>
<li><strong>Unlock the rest with Pro.</strong> Full message reading, attachment previews and extraction, full archive browsing, PDF and format exports, full-text search, resending, and paging through an XPS document belong to the one-time purchase. An optional monthly subscription is also available, priced as shown in the app.</li>
</ol>

Everything decodes on the device: no account, no uploads, and the original file is opened read-only the whole way through. The [formats index](/winmail/formats/) links a page per format, and the [guides index](/winmail/guides/) has a walkthrough for each of them.

## Free to look inside, Pro to take the content out

The free tier answers one question, whichever format arrived: what is in this file?

- open every supported format and see the file check-up, which names the detected format and how confident it is
- the sender, subject and date of a message, and the first screen of its body
- the attachment list, with original file names and sizes
- the folder tree of a mailbox archive with a preview of its first messages
- the first page of an XPS document
- the recent-files list

Pro is a single one-time purchase and covers everything past that first screen: full reading of messages and XPS documents, attachment previews and extraction, full mailbox browsing across every folder, PDF and format exports (EML, HTML, TXT, RTF, MSG to EML), full-text search and resending. An optional monthly subscription is also available, priced as shown in the app, and it is disclosed as a subscription before any purchase.

## Frequently asked questions

<details>
<summary>Which email file format is most common?</summary>
<p>EML is the most widely written single-message format, because it is plain MIME text that any mail app can save. Outlook on Windows writes MSG instead, and when Outlook sends in Rich Text Format the same message can arrive wrapped as winmail.dat. Whole mailboxes arrive as MBOX (including Gmail Takeout), PST, OST or OLM, and Winmail Reader opens all of them on iPhone or iPad.</p>
</details>

<details>
<summary>What is the difference between EML and MSG?</summary>
<p>Both hold one message with its headers, body and attachments. EML is a MIME text document that most mail apps write on Save as file, with EMLX as Apple Mail's variant; MSG is Outlook's binary container on Windows, and OFT is the same family used for a template with no sender or date. The app decodes both on the device, so no conversion is needed before opening one.</p>
</details>

<details>
<summary>What is the difference between a single message format and a mailbox format?</summary>
<p>A single-message format such as EML, MSG or winmail.dat holds one message, so it opens straight into the message. A mailbox format such as MBOX, PST, OST or OLM holds folders of messages in one container, so it opens into a folder area first and you browse to a message from there. XPS is neither — it is a fixed-layout document.</p>
</details>

<details>
<summary>Can I open an OLM or XPS file on iPhone?</summary>
<p>Yes. An OLM is the ZIP container Outlook for Mac exports, and an XPS or OXPS is a fixed-layout document from Windows; Winmail Reader opens both on iPhone or iPad with iOS 17.0+. The OLM opens into its folder area with a preview of the first messages, and an XPS renders its first page, both free. Full browsing and full document reading are part of the one-time purchase.</p>
</details>

<details>
<summary>Is there a PST conversion in Winmail Reader?</summary>
<p>No. PST and OST files are opened read-only for browsing, and there is no PST writer, so an archive is not re-packaged into another mailbox format. Messages inside an archive can be exported individually as PDF, EML, HTML, TXT or RTF, and their attachments extracted, as part of the one-time purchase.</p>
</details>

<details>
<summary>Are my files uploaded when I open these formats?</summary>
<p>No. Every format is decoded on your iPhone or iPad: no account and no uploads. The original file is opened read-only, so it is never modified while you browse, read or export, and nothing leaves the device.</p>
</details>

## Related

- [All formats Winmail Reader opens](https://lababacy.com/winmail/formats/)
- [EML / EMLX — one MIME message](https://lababacy.com/winmail/formats/eml/)
- [MSG / OFT — Outlook's Windows message file](https://lababacy.com/winmail/formats/msg/)
- [MBOX — whole-mailbox export, including Gmail Takeout](https://lababacy.com/winmail/formats/mbox/)
- [PST / OST — Outlook data files, read-only](https://lababacy.com/winmail/formats/pst/)
- [OLM — Outlook for Mac archive](https://lababacy.com/winmail/formats/olm/)
- [XPS / OXPS — Windows fixed-layout documents](https://lababacy.com/winmail/formats/xps/)
- [All guides](https://lababacy.com/winmail/guides/)
- [Winmail Reader](https://lababacy.com/winmail/)
- [Privacy policy](https://lababacy.com/winmail/privacy/)

*Last updated: 2026-12-17*

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Email file formats explained: EML, MSG, PST",
  "description": "Email file formats compared: EML, MSG, OFT, MHT, winmail.dat, MBOX, PST, OST, OLM and XPS — what each holds, when it appears, and how to open it on iPhone.",
  "datePublished": "2026-12-17",
  "dateModified": "2026-12-17",
  "author": { "@type": "Organization", "name": "Lababacy" },
  "publisher": { "@type": "Organization", "name": "Lababacy" },
  "mainEntityOfPage": "https://lababacy.com/winmail/guides/email-file-formats-explained/",
  "about": { "@type": "SoftwareApplication", "name": "Winmail Reader - DAT, MSG, EML", "alternateName": "Winmail.dat Opener", "sameAs": ["https://apps.apple.com/app/winmail-reader-dat-msg-eml/id6823454038"], "offers": { "@type": "Offer", "availability": "https://schema.org/InStock", "description": "Free to look inside. Pro is a single one-time purchase; an optional monthly subscription is also available." } }
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to open an email file format on iPhone or iPad",
  "description": "Save the file into Files or share it to Winmail Reader, check what the file holds, then look inside for free and unlock full reading, browsing and exports with the one-time purchase.",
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
      "name": "Get the file into Files.",
      "text": "Get the file into Files. For an email attachment, save it to Files or tap Share and pick Winmail Reader. For a mailbox archive or an XPS document, copy it into iCloud Drive or another Files location — keep it as it is, with nothing to unzip or convert first."
    },
    {
      "@type": "HowToStep",
      "position": 2,
      "name": "Open it with Winmail Reader",
      "text": "Open it with Winmail Reader (iOS 17.0+ / iPadOS 17.0+). Tap the file in Files or use the share sheet; the file check-up reports what the file really is, how confident the detection is, and what to do if it is damaged or incomplete."
    },
    {
      "@type": "HowToStep",
      "position": 3,
      "name": "Look inside for free.",
      "text": "Look inside for free. A single message shows its sender, subject and date, the first screen of the body and the attachment list. A mailbox archive shows its root folder area with a preview of the first messages. An XPS document shows the first page. The recent-files list keeps what you opened one tap away."
    },
    {
      "@type": "HowToStep",
      "position": 4,
      "name": "Unlock the rest with Pro.",
      "text": "Unlock the rest with Pro. Full message reading, attachment previews and extraction, full archive browsing, PDF and format exports, full-text search, resending, and paging through an XPS document belong to the one-time purchase. An optional monthly subscription is also available, priced as shown in the app."
    }
  ]
}
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    { "@type": "Question", "name": "Which email file format is most common?", "acceptedAnswer": { "@type": "Answer", "text": "EML is the most widely written single-message format, because it is plain MIME text that any mail app can save. Outlook on Windows writes MSG instead, and when Outlook sends in Rich Text Format the same message can arrive wrapped as winmail.dat. Whole mailboxes arrive as MBOX (including Gmail Takeout), PST, OST or OLM, and Winmail Reader opens all of them on iPhone or iPad." } },
    { "@type": "Question", "name": "What is the difference between EML and MSG?", "acceptedAnswer": { "@type": "Answer", "text": "Both hold one message with its headers, body and attachments. EML is a MIME text document that most mail apps write on Save as file, with EMLX as Apple Mail's variant; MSG is Outlook's binary container on Windows, and OFT is the same family used for a template with no sender or date. The app decodes both on the device, so no conversion is needed before opening one." } },
    { "@type": "Question", "name": "What is the difference between a single message format and a mailbox format?", "acceptedAnswer": { "@type": "Answer", "text": "A single-message format such as EML, MSG or winmail.dat holds one message, so it opens straight into the message. A mailbox format such as MBOX, PST, OST or OLM holds folders of messages in one container, so it opens into a folder area first and you browse to a message from there. XPS is neither — it is a fixed-layout document." } },
    { "@type": "Question", "name": "Can I open an OLM or XPS file on iPhone?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. An OLM is the ZIP container Outlook for Mac exports, and an XPS or OXPS is a fixed-layout document from Windows; Winmail Reader opens both on iPhone or iPad with iOS 17.0+. The OLM opens into its folder area with a preview of the first messages, and an XPS renders its first page, both free. Full browsing and full document reading are part of the one-time purchase." } },
    { "@type": "Question", "name": "Is there a PST conversion in Winmail Reader?", "acceptedAnswer": { "@type": "Answer", "text": "No. PST and OST files are opened read-only for browsing, and there is no PST writer, so an archive is not re-packaged into another mailbox format. Messages inside an archive can be exported individually as PDF, EML, HTML, TXT or RTF, and their attachments extracted, as part of the one-time purchase." } },
    { "@type": "Question", "name": "Are my files uploaded when I open these formats?", "acceptedAnswer": { "@type": "Answer", "text": "No. Every format is decoded on your iPhone or iPad: no account and no uploads. The original file is opened read-only, so it is never modified while you browse, read or export, and nothing leaves the device." } }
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
    { "@type": "ListItem", "position": 4, "name": "Email file formats explained: EML, MSG, PST", "item": "https://lababacy.com/winmail/guides/email-file-formats-explained/" }
  ]
}
</script>
