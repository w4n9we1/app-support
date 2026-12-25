# Slim 1.0 · Hosted Paywall 文案（24 现有 locale + `zh_HK` / `pt_PT`，item 674）

日期：2026-12-25（+0800） · item 674 · 增长营销  
产物：本文件 + 机器可读 `slim/docs/paywall-1.0-copy-20261225.json`（同目录，可直接喂 电脑操作调度 / RC Localization 导出-导入）  
范围：只出 paywall 文案与 RC 后台重写清单；**不改 RC 后台、不改 slim_ios、不改 ASC、不发布；不含任何 key/secret/token**。

证据源（均只读）：
- 设计事实：`slim_ios` `design/Slim-MassField-v3.html`（main `7308746` / `ww/slim-672-listing`）+ `design/screenshots/` 14 张 + 第二屏 `w4n9we1/feat-slim-shrink-screen`（`Slim/Resources/Shrink.xcstrings`）
- 商店口径：`slim_ios` `docs/store-listing-1.0-draft.md`、`docs/rc-launch-prep.md` §1.2–§1.4/§2.1–§2.2、`docs/asc-launch-prep.md`；本仓 `slim/docs/store-listing-1.0-final.json`（item 664 定稿，25 locale 术语源）
- RC 现状：`docs/rc-launch-prep.md` §1.2/§1.3（live 输出：Hosted Paywall `pwffdc90da8275498d` rev 6，24 locale `pt_BR` 无 `zh_HK`，5 条旧 Flutter 权益原文）

---

## 1. 判断（一句话）

现 paywall 的 5 条权益是旧 Flutter 口径（`Custom target size` / `Unlimited batches` / `HEIC → JPG, high quality` / `Smallest HEIC tier` / `Weekly share card & history`），其中批量不限、最小档、周报分享卡在 1.0 三功能里**不存在**，留在付费墙等于对用户承诺不存在的功能（提审/退款/差评风险）；本次只做文案层重写为 1.0 三功能（Space Map / Shrink to fit / HEIC→JPG），不新增范围、不改价格与档位，是 1.0 提审前的必经项。

---

## 2. 事实基准与禁写项

**可写事实**（v3 设计 + 1.0 store listing 定稿）：

| 功能 | 可写事实（证据） |
|---|---|
| Space Map 空间地图 | 面积 = 体积：每颗气泡代表一张照片/一段视频，大小 = 真实文件体积；整场相加 = 全库总占用；ALL / VIDEO / PHOTO 筛选；可拖拽、缩放、点球；金弧 = 该文件占全库比例（`Slim-MassField-v3.html`；`store-listing-1.0-draft.md` §1） |
| Shrink to fit 按目标压缩 | 焦点球可选分辨率（视频 4K / 1080p / 720p；照片 48MP / 24MP / 12MP）与压缩档，估算体积实时更新；切档时气泡 Q 弹缩到结果尺寸、留幽灵环标原尺寸，Original 弹回；第五档「目标」打开目标体积 dial（视频 5–300 MB、照片 0.5–20 MB）；点 `Shrink` 打开**第二屏**并在第二屏完成压缩 |
| HEIC → JPG | HEIC（及 PNG）照片转 JPG，设备端处理，保留原图；第一屏照片格式行 HEIC/PNG→JPG + `Convert → JPG` CTA |
| 档位/链接 | 沿用两档 `slim_pro_lifetime` / `slim_pro_monthly`（不写价格数字）；隐私 `https://www.lababacy.com/slim/privacy/`、支持 `https://www.lababacy.com/slim/support/`、EULA `https://www.apple.com/legal/internet-services/itunes/dev/stdeula/` |

**禁写（本轮文案已全部回避）**：
- 旧 5 条里 1.0 没有的：`Unlimited batches`、`Smallest HEIC tier`、`Weekly share card & history`、`best-looking JPG tier`、任何「周报/分享卡/批量不限/最小档」；
- 未实现或未定的行为：`Instant` / `one-tap` / `CTA shake` / 自动压缩 / 第一屏即时压完（文案写 `then compress`，不写「立即完成」；压缩在第二屏完成）；
- 免费 vs Pro 边界：**未定，不写**（不写 free/免费次数/限制/试用量；只中性列出 Pro 的三项能力）；
- 价格、试用天数、4K 输出承诺、后台/云端处理（事实是 on-device）。

---

## 3. 字段结构与旧 → 新映射（en_US 示例）

| RC 组件字段（`components_localizations`） | 现状（rev 6） | 1.0 新值 |
|---|---|---|
| title | `Slim Pro` | **保留** `Slim Pro`（全 locale 相同，8 字符） |
| subtitle | 旧 Flutter 口径（如 zh_Hant「照片影片，一鍵瘦身。」） | `Find the big files. Shrink to fit.`（各 locale 见 §4） |
| features[1] | `Custom target size — any MB target, not just presets` | `Space Map — see your photos and videos sized by real storage.` |
| features[2] | `Unlimited batches — queue as many photos and videos as you like` | `Shrink to fit — pick a resolution or target size, then compress.` |
| features[3] | `HEIC → JPG, high quality — the best-looking JPG tier` | `HEIC → JPG — convert HEIC photos to JPG on-device, keeping the original.` |
| features[4] | `Smallest HEIC tier — small enough to send anywhere` | **删除** |
| features[5] | `Weekly share card & history — see what you saved and share it` | **删除** |
| CTA 按钮 | `Continue`（本地化） | **保留** `Continue` 及其本地化（新 locale 值见 §4） |
| 页脚 | `Restore Purchases` / `Terms` / `Privacy` | **保留**；隐私链接统一为 `www` 版 `https://www.lababacy.com/slim/privacy/`；EULA 不变；如组件有 Support 则 `https://www.lababacy.com/slim/support/` |
| 价卡 | `Lifetime` / `Monthly`（商品标题来自 RC/ASC） | **保留**，沿用两档（`slim_pro_lifetime` / `slim_pro_monthly`），文案不写价格数字 |

> 注：`Continue` / `Restore Purchases` / `Terms` / `Privacy` 的 24 个现有 locale 已有 RC 共享组件译文，**优先沿用后台现值**；§4 给出的是建议值（现有 locale 术语与 store listing 定稿对齐；`zh_HK` / `pt_PT` 为新增，必须写全）。

---

## 4. 全量文案（26 条目 = 24 现有 RC locale + 新增 `zh_HK` / `pt_PT`）

- 24 现有 RC locale 已 100% 覆盖（`en_US` 为 base）：`ar_SA, ca, da, de_DE, en_US, es_ES, fi, fr_FR, hu, id, it, ja, ko, nl_NL, pl, pt_BR, ro, ru, th, tr, uk, vi, zh_Hans, zh_Hant`。
- 另备 `zh_HK`、`pt_PT` 两份新增文案，并把现有 `pt_BR` 同步改为 1.0 三功能（不留旧 5 条）。
- 每条 feature = 一句短句（`标签 — 短句`）；不含表情、不含价格、不含换行；`ar_SA` 按 RTL 用 `HEIC ← JPG`（与商店阿语 describe 一致）。

### 4.1 覆盖与字数总表

| # | RC locale | ASC 映射 | 状态 | subtitle | f1 | f2 | f3 | 合计 |
|---|---|---|---|---|---|---|---|---|
| 1 | `en_US` | `en-US` | 现有 | 34 | 61 | 64 | 72 | 231 |
| 2 | `ar_SA` | `ar-SA` | 现有 | 40 | 62 | 54 | 64 | 220 |
| 3 | `ca` | `ca` | 现有 | 37 | 69 | 75 | 78 | 259 |
| 4 | `da` | `da` | 现有 | 35 | 72 | 79 | 74 | 260 |
| 5 | `de_DE` | `de-DE` | 现有 | 40 | 78 | 70 | 78 | 266 |
| 6 | `es_ES` | `es-ES` | 现有 | 42 | 76 | 69 | 75 | 262 |
| 7 | `fi` | `fi` | 现有 | 36 | 68 | 64 | 71 | 239 |
| 8 | `fr_FR` | `fr-FR` | 现有 | 40 | 68 | 78 | 80 | 266 |
| 9 | `hu` | `hu` | 现有 | 39 | 65 | 72 | 79 | 255 |
| 10 | `id` | `id` | 现有 | 38 | 69 | 73 | 66 | 246 |
| 11 | `it` | `it` | 现有 | 30 | 66 | 75 | 79 | 250 |
| 12 | `ja` | `ja` | 现有 | 25 | 30 | 34 | 42 | 131 |
| 13 | `ko` | `ko` | 现有 | 21 | 33 | 33 | 44 | 131 |
| 14 | `nl_NL` | `nl-NL` | 现有 | 37 | 69 | 72 | 79 | 257 |
| 15 | `pl` | `pl` | 现有 | 31 | 67 | 77 | 78 | 253 |
| 16 | `pt_PT` | `pt-PT` | 新增 | 38 | 76 | 74 | 76 | 264 |
| 17 | `pt_BR` | `pt-BR（asc 无）` | 现有 | 37 | 73 | 70 | 76 | 256 |
| 18 | `ro` | `ro` | 现有 | 38 | 69 | 73 | 77 | 257 |
| 19 | `ru` | `ru` | 现有 | 36 | 59 | 72 | 76 | 243 |
| 20 | `th` | `th` | 现有 | 28 | 48 | 56 | 62 | 194 |
| 21 | `tr` | `tr` | 现有 | 32 | 74 | 77 | 73 | 256 |
| 22 | `uk` | `uk` | 现有 | 35 | 57 | 75 | 74 | 241 |
| 23 | `vi` | `vi` | 现有 | 29 | 58 | 69 | 72 | 228 |
| 24 | `zh_Hans` | `zh-Hans` | 现有 | 11 | 24 | 24 | 38 | 97 |
| 25 | `zh_Hant` | `zh-Hant` | 现有 | 11 | 24 | 24 | 38 | 97 |
| 26 | `zh_HK` | `zh-HK` | 新增 | 12 | 24 | 24 | 38 | 98 |


### 4.2 逐 locale 文案

### `en_US`（现有）

```text
title:    Slim Pro
subtitle: Find the big files. Shrink to fit.
feature1: Space Map — see your photos and videos sized by real storage.
feature2: Shrink to fit — pick a resolution or target size, then compress.
feature3: HEIC → JPG — convert HEIC photos to JPG on-device, keeping the original.
cta:      Continue
restore:  Restore Purchases
terms:    Terms
privacy:  Privacy
```

### `ar_SA`（现有）

```text
title:    Slim Pro
subtitle: اعثر على الملفات الكبيرة. قلّصها لتناسب.
feature1: خريطة المساحة — شاهد صورك وفيديوهاتك بحسب حجم مساحتها الحقيقي.
feature2: التصغير ليناسب — اختر الدقة أو الحجم المستهدف ثم اضغط.
feature3: HEIC ← JPG — حوّل صور HEIC إلى JPG على جهازك مع الاحتفاظ بالأصل.
cta:      متابعة
restore:  استعادة المشتريات
terms:    الشروط
privacy:  الخصوصية
```

### `ca`（现有）

```text
title:    Slim Pro
subtitle: Troba els fitxers grans. Redueix-los.
feature1: Mapa d'espai — mira les fotos i vídeos dimensionats per l'espai real.
feature2: Redueix per encaixar — tria una resolució o una mida objectiu i comprimeix.
feature3: HEIC → JPG — converteix fotos HEIC a JPG al dispositiu, conservant l'original.
cta:      Continua
restore:  Restaura les compres
terms:    Condicions
privacy:  Privadesa
```

### `da`（现有）

```text
title:    Slim Pro
subtitle: Find de store filer. Formindsk dem.
feature1: Pladskort — se dine fotos og videoer målt efter deres reelle lagerplads.
feature2: Formindsk til at passe — vælg en opløsning eller en målstørrelse, og komprimér.
feature3: HEIC → JPG — konvertér HEIC-fotos til JPG på enheden og behold originalen.
cta:      Fortsæt
restore:  Gendan køb
terms:    Vilkår
privacy:  Privatliv
```

### `de_DE`（现有）

```text
title:    Slim Pro
subtitle: Finde die großen Dateien. Schrumpfe sie.
feature1: Speicherübersicht — sieh deine Fotos und Videos in ihrer echten Speichergröße.
feature2: Auf Größe schrumpfen — wähle Auflösung oder Zielgröße und komprimiere.
feature3: HEIC → JPG — konvertiere HEIC-Fotos auf dem Gerät zu JPG, das Original bleibt.
cta:      Weiter
restore:  Käufe wiederherstellen
terms:    Bedingungen
privacy:  Datenschutz
```

### `es_ES`（现有）

```text
title:    Slim Pro
subtitle: Encuentra los archivos grandes. Redúcelos.
feature1: Mapa de espacio — mira tus fotos y vídeos dimensionados por su espacio real.
feature2: Reducir para ajustar — elige resolución o tamaño objetivo y comprime.
feature3: HEIC → JPG — convierte HEIC a JPG en el dispositivo y conserva el original.
cta:      Continuar
restore:  Restaurar compras
terms:    Términos
privacy:  Privacidad
```

### `fi`（现有）

```text
title:    Slim Pro
subtitle: Löydä suurimmat tiedostot. Pienennä.
feature1: Tilakartta — näe kuvasi ja videosi todellisen tallennustilan mukaan.
feature2: Pienennä sopivaksi — valitse tarkkuus tai tavoitekoko ja pakkaa.
feature3: HEIC → JPG — muunna HEIC-kuvat JPG:ksi laitteella, alkuperäinen säilyy.
cta:      Jatka
restore:  Palauta ostokset
terms:    Ehdot
privacy:  Tietosuoja
```

### `fr_FR`（现有）

```text
title:    Slim Pro
subtitle: Repérez les gros fichiers. Réduisez-les.
feature1: Carte de l'espace — voyez vos photos et vidéos à leur taille réelle.
feature2: Réduire pour ajuster — choisissez résolution ou taille cible, puis compressez.
feature3: HEIC → JPG — convertissez les photos HEIC sur l'appareil, en gardant l'original.
cta:      Continuer
restore:  Restaurer les achats
terms:    Conditions
privacy:  Confidentialité
```

### `hu`（现有）

```text
title:    Slim Pro
subtitle: Találd meg a nagy fájlokat. Zsugorítsd.
feature1: Térkép — lásd a fotóidat és videóidat a valódi tárhelyük szerint.
feature2: Zsugorítsd mérethez — válassz felbontást vagy célméretet, majd tömöríts.
feature3: HEIC → JPG — alakítsd a HEIC fotókat JPG-vé az eszközön, az eredetit megtartva.
cta:      Folytatás
restore:  Vásárlások visszaállítása
terms:    Feltételek
privacy:  Adatvédelem
```

### `id`（现有）

```text
title:    Slim Pro
subtitle: Temukan file besar. Perkecil agar pas.
feature1: Peta Ruang — lihat foto dan video menurut ukuran penyimpanan aslinya.
feature2: Perkecil sesuai ukuran — pilih resolusi atau ukuran target, lalu kompres.
feature3: HEIC → JPG — ubah foto HEIC ke JPG di perangkat, simpan yang asli.
cta:      Lanjutkan
restore:  Pulihkan pembelian
terms:    Ketentuan
privacy:  Privasi
```

### `it`（现有）

```text
title:    Slim Pro
subtitle: Trova i file grandi. Riducili.
feature1: Mappa spazio — vedi foto e video dimensionati per lo spazio reale.
feature2: Riduci per adattare — scegli risoluzione o dimensione target, poi comprimi.
feature3: HEIC → JPG — converti le foto HEIC in JPG sul dispositivo, tenendo l'originale.
cta:      Continua
restore:  Ripristina acquisti
terms:    Termini
privacy:  Privacy
```

### `ja`（现有）

```text
title:    Slim Pro
subtitle: 大きいファイルを見つけて、サイズに合わせて縮める。
feature1: 空間マップ — 写真と動画を実際の容量どおりの大きさで表示。
feature2: Shrink to fit — 解像度または目標サイズを選んで圧縮。
feature3: HEIC → JPG — HEIC写真を端末内でJPGに変換、元ファイルはそのまま。
cta:      続ける
restore:  購入を復元
terms:    規約
privacy:  プライバシー
```

### `ko`（现有）

```text
title:    Slim Pro
subtitle: 큰 파일을 찾아 크기에 맞게 줄이세요.
feature1: 공간 지도 — 사진과 동영상을 실제 저장 용량 크기로 확인.
feature2: 목표 크기로 줄이기 — 해상도나 목표 크기를 고른 뒤 압축.
feature3: HEIC → JPG — 기기에서 HEIC 사진을 JPG로 변환, 원본은 그대로.
cta:      계속
restore:  구매 복원
terms:    약관
privacy:  개인정보 처리방침
```

### `nl_NL`（现有）

```text
title:    Slim Pro
subtitle: Vind de grote bestanden. Verklein ze.
feature1: Ruimtekaart — bekijk je foto's en video's op hun echte opslaggrootte.
feature2: Verklein tot het past — kies een resolutie of doelgrootte en comprimeer.
feature3: HEIC → JPG — converteer HEIC-foto's op het apparaat naar JPG, origineel blijft.
cta:      Doorgaan
restore:  Aankopen herstellen
terms:    Voorwaarden
privacy:  Privacy
```

### `pl`（现有）

```text
title:    Slim Pro
subtitle: Znajdź duże pliki. Zmniejsz je.
feature1: Mapa miejsca — zobacz zdjęcia i filmy w ich rzeczywistym rozmiarze.
feature2: Zmniejsz, aby zmieścić — wybierz rozdzielczość lub rozmiar celu i skompresuj.
feature3: HEIC → JPG — konwertuj zdjęcia HEIC do JPG na urządzeniu, zachowując oryginał.
cta:      Kontynuuj
restore:  Przywróć zakupy
terms:    Warunki
privacy:  Prywatność
```

### `pt_PT`（新增）

```text
title:    Slim Pro
subtitle: Encontre os ficheiros grandes. Reduza.
feature1: Mapa de espaço — veja as suas fotos e vídeos dimensionados pelo espaço real.
feature2: Reduzir para caber — escolha uma resolução ou tamanho objetivo e comprima.
feature3: HEIC → JPG — converta fotos HEIC em JPG no dispositivo, mantendo o original.
cta:      Continuar
restore:  Restaurar compras
terms:    Termos
privacy:  Privacidade
```

### `pt_BR`（现有）

```text
title:    Slim Pro
subtitle: Encontre os arquivos grandes. Reduza.
feature1: Mapa de espaço — veja suas fotos e vídeos dimensionados pelo espaço real.
feature2: Reduzir para caber — escolha uma resolução ou tamanho alvo e comprima.
feature3: HEIC → JPG — converta fotos HEIC em JPG no dispositivo, mantendo o original.
cta:      Continuar
restore:  Restaurar compras
terms:    Termos
privacy:  Privacidade
```

### `ro`（现有）

```text
title:    Slim Pro
subtitle: Găsește fișierele mari. Micșorează-le.
feature1: Hartă spațiu — vezi fotografiile și videoclipurile după spațiul real.
feature2: Micșorează la dimensiune — alege rezoluția sau mărimea țintă și comprimă.
feature3: HEIC → JPG — convertește foto HEIC în JPG pe dispozitiv, păstrând originalul.
cta:      Continuă
restore:  Restaurează achizițiile
terms:    Termeni
privacy:  Confidențialitate
```

### `ru`（现有）

```text
title:    Slim Pro
subtitle: Найдите большие файлы. Уменьшите их.
feature1: Карта хранилища — фото и видео в масштабе реального объёма.
feature2: Уменьшить под размер — выберите разрешение или целевой размер и сожмите.
feature3: HEIC → JPG — конвертируйте фото HEIC в JPG на устройстве, сохраняя оригинал.
cta:      Продолжить
restore:  Восстановить покупки
terms:    Условия
privacy:  Конфиденциальность
```

### `th`（现有）

```text
title:    Slim Pro
subtitle: ค้นหาไฟล์ใหญ่ แล้วย่อให้พอดี
feature1: แผนที่พื้นที่ — ดูรูปและวิดีโอตามขนาดพื้นที่จริง
feature2: ย่อให้พอดี — เลือกความละเอียดหรือขนาดเป้าหมาย แล้วบีบอัด
feature3: HEIC → JPG — แปลงรูป HEIC เป็น JPG บนอุปกรณ์ โดยเก็บต้นฉบับไว้
cta:      ดำเนินการต่อ
restore:  กู้คืนการซื้อ
terms:    ข้อกำหนด
privacy:  ความเป็นส่วนตัว
```

### `tr`（现有）

```text
title:    Slim Pro
subtitle: Büyük dosyaları bulun. Küçültün.
feature1: Alan haritası — fotoğraf ve videolarınızı gerçek depolama boyutuyla görün.
feature2: Sığacak şekilde küçült — çözünürlük veya hedef boyut seçin, sonra sıkıştırın.
feature3: HEIC → JPG — HEIC fotoğrafları cihazda JPG'ye çevirin, orijinali koruyun.
cta:      Devam
restore:  Satın alımları geri yükle
terms:    Koşullar
privacy:  Gizlilik
```

### `uk`（现有）

```text
title:    Slim Pro
subtitle: Знайдіть великі файли. Зменшіть їх.
feature1: Карта сховища — фото й відео у масштабі реального обсягу.
feature2: Зменшити під розмір — виберіть роздільність або цільовий розмір і стисніть.
feature3: HEIC → JPG — конвертуйте фото HEIC у JPG на пристрої, зберігаючи оригінал.
cta:      Продовжити
restore:  Відновити покупки
terms:    Умови
privacy:  Конфіденційність
```

### `vi`（现有）

```text
title:    Slim Pro
subtitle: Tìm tệp lớn. Thu nhỏ cho vừa.
feature1: Bản đồ dung lượng — xem ảnh và video theo dung lượng thực.
feature2: Thu nhỏ cho vừa — chọn độ phân giải hoặc kích thước mục tiêu rồi nén.
feature3: HEIC → JPG — chuyển ảnh HEIC sang JPG ngay trên máy, giữ nguyên bản gốc.
cta:      Tiếp tục
restore:  Khôi phục giao dịch mua
terms:    Điều khoản
privacy:  Quyền riêng tư
```

### `zh_Hans`（现有）

```text
title:    Slim Pro
subtitle: 找出大文件，缩到正好。
feature1: 空间地图 — 每张照片和视频按真实体积大小呈现。
feature2: 按目标体积压缩 — 选分辨率或目标大小，再压缩。
feature3: HEIC → JPG — 在设备上把 HEIC 照片转成 JPG，保留原图。
cta:      继续
restore:  恢复购买
terms:    条款
privacy:  隐私
```

### `zh_Hant`（现有）

```text
title:    Slim Pro
subtitle: 找出大檔案，縮到剛好。
feature1: 空間地圖 — 每張照片和影片按真實容量大小呈現。
feature2: 按目標體積壓縮 — 選解析度或目標大小，再壓縮。
feature3: HEIC → JPG — 在裝置上把 HEIC 照片轉成 JPG，保留原圖。
cta:      繼續
restore:  恢復購買
terms:    條款
privacy:  隱私
```

### `zh_HK`（新增）

```text
title:    Slim Pro
subtitle: 找出大檔案，縮到剛剛好。
feature1: 空間地圖 — 每張相片和影片按真實容量大小呈現。
feature2: 按目標體積壓縮 — 選解像度或目標大小，再壓縮。
feature3: HEIC → JPG — 在裝置上把 HEIC 相片轉成 JPG，保留原檔。
cta:      繼續
restore:  恢復購買
terms:    條款
privacy:  私隱
```


---

## 5. locale 口径建议

### 5.1 `zh_HK`：建议单独补一份（不要只靠 `zh_Hant` 回退）

- **事实**：1.0 目标 25 locale 含 `zh-HK`（`store-listing-1.0-final.json` 已单列 `zh-HK`，用 HK 词：`相片 / 影片 / 儲存空間 / 解像度`）；现 RC paywall 只有 `zh_Hans` / `zh_Hant`，无 `zh_HK`（`rc-launch-prep.md` §1.3）。
- **RC 能力**：Paywall Localization 页有 `+ Add locale`（RC 文档 "Localize an in-app paywall"），RevenueCatUI 自带 `zh_HK.lproj` 资源（purchases-ios PR #3080 文件清单）→ 后台加 `zh_HK` 可行。
- **建议**：在 RC 后台 `+ Add locale` 加 `zh_HK`，写 §4 `zh_HK`（用词：`相片 / 影片 / 解像度 / 原檔 / 私隱`）。
- **回退口径（若后台 locale 列表确实无 `zh_HK`）**：保留 `zh_Hant` 按 §4 重写（台湾用词：`照片 / 影片 / 解析度 / 原圖 / 隱私`），HK 设备按同语言回退到 `zh_Hant` — 可接受但非最优；**绝不能**让 `zh_Hant` 残留旧 5 条权益。

### 5.2 `pt`：建议新增 `pt_PT` + 同步把 `pt_BR` 改为 1.0 口径

- **事实**：ASC 1.0 目标是 `pt`（映射 `pt-PT`，`store-listing-1.0-final.json` 有 `pt` 无 `pt-BR`）；现 RC paywall 只有 `pt_BR`（无 `pt_PT`，`rc-launch-prep.md` §1.3），旧文案也是旧 Flutter 口径。
- **RC 能力**：RC 文档支持 `+ Add locale`；RevenueCatUI 资源含 `pt_PT.lproj` 与 `pt_BR.lproj`（purchases-ios PR #3080）→ 两者可并存。
- **建议**：
  1. 新增 `pt_PT`，写 §4 `pt_PT`（欧洲葡语用词：`ficheiros / ecrã / tamanho objetivo`，与 ASC `pt-PT` 一致）；
  2. 现有 `pt_BR` **保留但改为 1.0 三功能**（§4 `pt_BR`，巴西葡语：`arquivos / tela`），避免 BR 设备看到旧 5 条；
  3. 若 RC 后台最终只能保留一个 pt locale：保留 `pt_PT`（对齐 ASC `pt-PT`），删除 `pt_BR` 或确认其不再命中；**不建议**把 `pt_PT` 文案写进 `pt_BR` 键（巴西用户会看到欧洲葡语用词）。
- **需 owner/GUI 确认**：RC 后台 locale 列表里 `pt_PT` / `zh_HK` 是否能直接添加、以及设备 locale 回退顺序（`pt-BR` 设备是否命中 `pt_BR`、`zh-HK` 是否命中 `zh_HK`）。
- **pt_BR / pt_PT 的 subtitle**：不是逐字相同，结构一致、仅用词不同（`pt_PT`：`Encontre os ficheiros grandes. Reduza.`；`pt_BR`：`Encontre os arquivos grandes. Reduza.`），其余字段也分别按欧洲/巴西葡语用词（`tamanho objetivo` vs `tamanho alvo`）——有意区分，不是漏改。

---

## 6. 字数核验

- 限：`title ≤ 12`、`subtitle ≤ 42`（单行）、每条 feature `≤ 80`（一句，Hosted Paywall 3 条权益单行/短两行内）；无换行、无空字段。
- 结果：26 条目 × 9 文本值（title/subtitle/3 features/cta/restore/terms/privacy）= 234 值全部非空；**0 超限、0 换行**。最长：title 8（`Slim Pro` 全同）、subtitle 42（`es_ES`）、feature 80（`fr_FR` f3）。
- 机器复跑（读同目录 JSON）：

```bash
python3 - <<'EOF'
import json
d=json.load(open('slim/docs/paywall-1.0-copy-20261225.json'))
assert len(d['locales'])==26
for k in d['existing_rc_locales']: assert k in d['locales']
bad=[]
for k,v in d['locales'].items():
    if len(v['title'])>12: bad.append((k,'title'))
    if len(v['subtitle'])>42: bad.append((k,'subtitle'))
    for i,f in enumerate(v['features']):
        if len(f)>80 or '\n' in f: bad.append((k,f'f{i+1}'))
    for fld in ('cta','restore','terms','privacy'):
        if not v[fld]: bad.append((k,fld))
print('locales', len(d['locales']), 'errors', len(bad), bad)
EOF
# → locales 26 errors 0 []
```

---

## 7. RC 后台重写清单（交 电脑操作调度 执行；先经 owner 过稿）

> 写入范围仅限 RC Dashboard（paywall 文案/链接/locale 与人工核对项）；不写 ASC、不改工程代码。凭据：沿用旧 RC Apple App（bundle `com.lababacy.slim`）public key；secret/管理 API key 权限由 GUI 侧确认，**不入库、不出现在任何文档**。

### 7.1 先核对（人工，只读；确认项见 §8）

1. RC Project = Slim（沿用）；RC Apple App bundle = `com.lababacy.slim`（沿用旧 App 与旧 public SDK key，不新建、不换 key）。
2. Payment / Entitlements：`slim_pro` 存在，且 `slim_pro_lifetime`、`slim_pro_monthly` 都挂在 `slim_pro` 下。
3. Products：`slim_pro_lifetime`（Non-Consumable）、`slim_pro_monthly`（订阅，1 个月）可用；Offering `default` 仍为 current，packages 为 `$rc_lifetime → slim_pro_lifetime`、`$rc_monthly → slim_pro_monthly`。
4. **Test Store 商品映射**：现仍为旧 `lifetime` / `monthly`（$99.99 / $9.99）→ 改为 `slim_pro_lifetime` / `slim_pro_monthly` 并让价格对齐生产（不改 ASC 现价）。

### 7.2 Paywall `pwffdc90da8275498d`（rev 6）重写步骤

1. 进入 Paywalls → 该 paywall → **Localization** 页（或导出 CSV 修改后导入；RC 文档支持 CSV 导出/导入本地化）。
2. **title**：保留 `Slim Pro`（全 locale 同值）。
3. **subtitle**：24 现有 locale 全部替换为 §4 对应值（不留旧 Flutter 口径）。
4. **features**：删除现有 5 条，重写为 §4 的 3 条（顺序固定：Space Map → Shrink to fit → HEIC → JPG）；每条只写一句，不追加第 4 条。
5. **CTA**：保留本地化 `Continue`；`zh_HK` / `pt_PT` 按 §4 写入（`繼續` / `Continuar`）。
6. **页脚**：保留 `Restore Purchases` / `Terms` / `Privacy`；`zh_HK` / `pt_PT` 按 §4 写入。
7. **链接**：Privacy → `https://www.lababacy.com/slim/privacy/`（统一带 `www`）；Terms → `https://www.apple.com/legal/internet-services/itunes/dev/stdeula/`；如组件含 Support → `https://www.lababacy.com/slim/support/`。
8. **locale**：
   - 24 现有 locale 全部按 §4 重写（含 `pt_BR`，不得残留旧 5 条）；
   - `+ Add locale` 增 `zh_HK`、`pt_PT`（若后台无 `zh_HK` 选项，按 §5.1 回退 `zh_Hant` 并在回报中注明）；
   - 逐 locale 检查：`pt_BR` 与 `pt_PT` 并存时各自文案正确（见 §5.2）。
9. **发布前预览核查**：每个 locale 抽查（至少 `en_US`、`zh_Hans`、`zh_Hant`、`zh_HK`、`ar_SA`、`de_DE`、`pt_PT`、`pt_BR`）——title 单行、subtitle 单行、3 条权益完整显示不截断、CTA/页脚正常、没有旧权益残留词（`Unlimited batches` / `Custom target size` / `Smallest` / `Weekly share` / `周報` / `周报` / `分享卡`）。
10. 发布新 rev，记录：新 rev 号、变更后的 locale 列表（含是否加成功 `zh_HK` / `pt_PT`）、3 条权益 live 回读摘要、链接回读，回报到 item 674 评论（或 owner 指定处）。

### 7.3 本轮不做（挂 owner 后续）

- Hosted Paywall 头图仍是旧 RC 托管图（圆盘+钥匙，与 1.0 Mass Field 视觉不一致）；是否换 1.0 视觉需 owner 决定（14 张设计参考图为 780×1688，非上架尺寸，需另出 1.0 真机/设计图）。
- Customer Center Restore 入口（旧缺口）与 ASC 商品 `MISSING_METADATA`/价格不改：按 `rc-launch-prep.md` §2.1/§2.2 另行处理，不在本任务。

---

## 8. 未定项 / 需 owner 或 GUI 确认

| # | 事项 | 归属 | 当前处理 |
|---|---|---|---|
| 1 | 文案过稿（subtitle 主张：`Find the big files. Shrink to fit.`；3 条权益措辞） | owner | 已按事实写好 26 条目，待过稿 |
| 2 | `zh_HK` 单列 vs 回退 `zh_Hant` | owner/GUI | 建议单列；后台不支持则回退（§5.1） |
| 3 | `pt_PT` 新增 + `pt_BR` 重写 vs 只留一个 pt locale | owner/GUI | 建议并存（§5.2） |
| 4 | 免费 vs Pro 边界 | owner | 未定；本轮不写免费/次数/限制，只中性写三功能 |
| 5 | RC 后台核对：`slim_pro` 是否挂两产品；Test Store 商品 `lifetime`/`monthly` → `slim_pro_lifetime`/`slim_pro_monthly` 与价格对齐；Apple App 沿用与 private key 权限 | 人工/GUI | §7.1；本任务无 secret key、未 live 重验 |
| 6 | paywall 头图/视觉是否随 1.0 换 | owner | 未动；本轮仅文案 |
| 7 | 价卡两档与价格 | owner（已定沿用两档、ASC 现价不改） | 文案不写数字；由 RC/ASC 动态取 |

---

## 9. 来源

- `slim_ios` main/`ww/slim-672-listing`：`design/Slim-MassField-v3.html`、`design/screenshots/*.png`（14 张）、`docs/store-listing-1.0-draft.md`、`docs/rc-launch-prep.md`、`docs/asc-launch-prep.md`
- `slim_ios` `w4n9we1/feat-slim-shrink-screen`：`Slim/Resources/Shrink.xcstrings`、`Slim/Shrink/*`（第二屏压缩流程；确认压缩在第二屏完成）
- 本仓 `slim/docs/store-listing-1.0-final.json`、`slim/docs/aso-1.0-metadata-20261225.md`（25 locale 术语与定稿）
- 旧 RC 文案实测：`slim_flutter` `slim-dev/docs/rc-verify2.md` §2/§4、`docs/screens-rc-verify2/03_hosted_paywall_5_benefits.jpg`
- RC 本地化能力：RevenueCat 文档 "Localize an in-app paywall"（`+ Add locale`、CSV 导出/导入、按 locale 回退）；`RevenueCat/purchases-ios` PR #3080 资源清单含 `zh_HK.lproj`、`pt_PT.lproj`、`pt_BR.lproj`
