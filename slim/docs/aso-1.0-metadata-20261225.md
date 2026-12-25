# Slim 1.0 · 产品名与 25 locale ASO 定稿（每词 aso-tools 词位证据）

日期：2026-12-25（+0800） · item 664 · 增长营销  

范围：只定 **name / subtitle / keywords**（25 个目标 locale + Base）；promotional_text / description / privacy_url / support_url 沿用 item 659 初稿不变。不写价格、不推 ASC、不改 App 代码。  

输入初稿：`ww-slim-659-launch-prep/docs/store-listing-1.0.json`（基线 `9e36e4b` 后）  

真源证据：本目录 `aso-1.0-evidence-20261225.json`（261 条 `aso-tools appstore-keyword-tracker snapshot` 查询，全部经 `apple_gate` 排队，0 errors）；原始快照在本机 `~/code/slim-aso-work/snapshots*/`（未入库）。  

结构化定稿：`slim/docs/store-listing-1.0-final.json`（26 条目 × 5 字段 + URL，可直接喂 slim_ios 仓库的 `docs/tools/check-store-listing.py`，实测 `errors: 0`）。

---

## 1. 产品名定稿与理由

### 1.1 en-US

| 字段 | 定稿 | 字数 |
|---|---|---|
| name | `Slim: HEIC to JPG & Compress` | 28/30 |
| subtitle | `Photo, Video, Storage Analyzer` | 30/30 |

理由（一句话版）：**title 放最容易拿位子的高意图精确词组 `HEIC to JPG`（Top1 仅 48 评）＋通用动作词 `Compress`；subtitle 收 `Photo / Video / Storage / Analyzer` 四个大需求 + 空间分析窄词**。

- `heic to jpg`：Top1 `HEIC to JPG Converter - H2JPG` 48 评、#3 173 评，前 3 供给极弱，是 1.0 最可能快速进 Top10 的词 → 必须进标题（标题权重最高），不能只放 keywords。  
- `compress`：与 subtitle 的 `photo`/`video` 跨字段组合成 `compress photo`（Top1 22737 评）、`compress video`（Top1 18262 评）两个大词，标题占位；单靠 keywords 权重不足。  
- `storage analyzer`：Top1 `Diskspace 3` 962 评（窄词、可打），`phone storage`/`clean storage` 被 79 万评 Cleanup 占死 → 空间线只押 analyzer，放弃 `phone storage` 进 title。  
- 不沿用旧 ASC 名 `HEIC to JPG, Compress Video`（27 字）：owner 661 已定**沿用既有 App `6850500977`（同 bundle `com.lababacy.slim`）**（`docs/asc-launch-prep.md` §1.4），该记录目前 0 build / 0 评分、无既有品牌与排名权重；旧名还丢了第三功能 Space Map/storage，也没有品牌 Slim。仍决定换成含品牌 `Slim` + `Storage`/`Analyzer` 的新名，并保留旧名最值钱的精确词组 `HEIC to JPG` + `Compress`。  
- 不用 `Space Map` 进字段：us 实测 `space map` Top1 是星图 `Sky Guide`（384457 评），语义跑偏（初稿 §1 已排除）；Space Map 只作功能名留在 description。  
- 不用 `converter`（初稿实测 Top1 是汇率换算，语义跑偏）。

### 1.2 zh-Hans

| 字段 | 定稿 | 字数 |
|---|---|---|
| name | `Slim - 照片视频压缩HEIC转JPG` | 21/30 |
| subtitle | `相册存储空间·手机存储清理` | 13/30 |

理由：**title 一次收 3 个词组的词根：照片/视频压缩（大词占位）＋HEIC转JPG（cn 实测 Top1 仅 12 评、Top2 4 评，最可打）；subtitle 收空间线 `存储空间` + `手机存储`（Top1 仅 53 评）+ `相册清理`**。

- `照片压缩` Top1 17763 评、`视频压缩` Top1 41462 评、`图片压缩` Top1 17763 评：中文大词供给重，必须标题占位，不指望短期夺位。  
- `heic转jpg`：Top1 `HEIC 转 JPG, PNG 转换器` 12 评、Top2 4 评（#3 才有 6429 评产品），是本市场最可打的词 → 标题里写成 `HEIC转JPG`（与搜索词逐字一致，实测词形）。  
- `手机存储` Top1 `ImgClean` 53 评（#3 才是 23.7 万评清理大师）→ 手机存储是最可能拿到前排的空间词；`存储空间` 被 OneDrive 52837 评占位，只作大词占位。  
- `相册清理` Top1 7528 评（中等，可打）。  
- subtitle 初稿 `相册空间地图·手机存储清理` 的「空间地图」改为「存储空间」：`空间地图` 无搜索量、`地图` 有跑偏风险（像地图 App）；`存储空间` 有实测词位证据。

---

## 2. 25 locale 定稿表（name / subtitle / keywords）

locale 集合以 `~/.orca/bots/bot-10/memory/release-checklist.md` ① 为准：Base + en/ar/ca/da/de/es/fi/fr/hu/id/it/ja/ko/nl/pl/pt/ro/ru/th/tr/uk/vi/zh-Hans/zh-Hant/zh-HK（含 `pt`）；`Base` = en-US 模板，不上传。

| locale | ASC | name（字数） | subtitle（字数） | keywords（字数） |
|---|---|---|---|---|
| `en` | `en-US` | Slim: HEIC to JPG & Compress（28） | Photo, Video, Storage Analyzer（30） | `shrink,reduce,size,image,resize,resizer,compressor,cleaner,clean,disk,jpeg,picture,phone`（88） |
| `ar` | `ar-SA` | Slim: مساحة التخزين والضغط（26） | ضغط الصور والفيديو وHEIC/JPG（28） | `تنظيف,تقليل,حجم,تحويل,محلل,هاتف,ضاغط`（36） |
| `ca` | `ca` | Slim: espai i comprimir（23） | Foto, vídeo i HEIC a JPG（24） | `emmagatzematge,reduir,mida,netejar,imatge,jpeg`（46） |
| `da` | `da` | Slim: Lagerplads & Komprimer（28） | Foto, video og HEIC til JPG（27） | `billede,formindsk,ryd,jpeg`（26） |
| `de` | `de-DE` | Slim: Speicher & Komprimieren（29） | Foto, Video & HEIC als JPG（26） | `analyse,speicherplatz,bild,verkleinern,größe,reinigen,jpeg`（58） |
| `es` | `es-ES` | Slim: Espacio & Compresión（26） | Foto, vídeo y HEIC a JPG（24） | `almacenamiento,comprimir,imagen,reducir,tamaño,limpiar,jpeg`（59） |
| `fi` | `fi` | Slim: Tallennustila & Pakkaa（28） | Pienennä kuva, video, HEIC JPG（30） | `siivoa,levytila,jpeg,kuvat`（26） |
| `fr` | `fr-FR` | Slim : Espace & Compression（27） | Photo, vidéo et HEIC en JPG（27） | `stockage,analyseur,comprimer,image,réduire,taille,nettoyer,jpeg`（63） |
| `hu` | `hu` | Slim: Tárhely és tömörítés（26） | Fotó, videó és HEIC JPG-be（26） | `kép,kicsinyít,tisztítás,elemzés,jpeg`（36） |
| `id` | `id` | Slim: Penyimpanan & Kompres（27） | Foto, video & HEIC ke JPG（25） | `analisis,gambar,perkecil,ukuran,bersihkan,galeri,jpeg`（53） |
| `it` | `it` | Slim: Spazio & Comprimi（23） | Foto, video e HEIC in JPG（25） | `comprimere,analizzatore,ridurre,dimensione,pulire,immagine,pulizia,jpeg`（71） |
| `ja` | `ja` | Slim - 写真と動画の圧縮・縮小（18） | HEIC JPG変換・容量削減（15） | `ストレージ,空き容量,画像,整理,jpeg`（21） |
| `ko` | `ko` | Slim: 사진·동영상 압축（15） | HEIC JPG 변환·용량 줄이기（18） | `저장공간,이미지 크기,사진 정리,공간 정리,jpeg`（28） |
| `nl` | `nl-NL` | Slim: Opslag & Comprimeren（26） | Foto, video & HEIC naar JPG（27） | `verkleinen,grootte,opschonen,afbeelding,opslagruimte,jpeg`（57） |
| `pl` | `pl` | Slim: Miejsce i kompresja（25） | Zdjęcia, wideo i HEIC do JPG（28） | `zmniejsz,czyszczenie,dysk,analiza,zdjęcie,jpeg`（46） |
| `pt` | `pt-PT` | Slim: Espaço & Compressão（25） | Foto, vídeo e HEIC para JPG（27） | `armazenamento,comprimir,imagem,reduzir,tamanho,limpar,analisar,jpeg`（67） |
| `ro` | `ro` | Slim: Spațiu & Comprimare（25） | Foto, video și HEIC în JPG（26） | `stocare,curățare,micșorare,dimensiune,imagine,jpeg`（50） |
| `ru` | `ru` | Slim: Хранилище и сжатие（24） | Фото, видео и HEIC в JPG（24） | `анализ,сжать,изображение,уменьшить,размер,очистка,память,jpeg`（61） |
| `th` | `th` | Slim: พื้นที่จัดเก็บและบีบอัด（29） | รูป วิดีโอ และ HEIC เป็น JPG（28） | `ย่อ,ขนาด,ล้าง,jpeg`（18） |
| `tr` | `tr` | Slim: Depolama & Sıkıştır（25） | Fotoğraf, video ve HEIC → JPG（29） | `analiz,resim,küçült,boyut,temizle,jpeg`（38） |
| `uk` | `uk` | Slim: Сховище та стиск（22） | Фото, відео та HEIC у JPG（25） | `аналіз,стиснути,зображення,зменшити,розмір,очистити,памʼять,jpeg`（64） |
| `vi` | `vi` | Slim: Dung lượng & Nén（22） | Ảnh, video & HEIC sang JPG（26） | `bộ nhớ,thu nhỏ,kích thước,dọn dẹp,jpeg`（38） |
| `zh-Hans` | `zh-Hans` | Slim - 照片视频压缩HEIC转JPG（21） | 相册存储空间·手机存储清理（13） | `图片压缩,缩小照片,缩小图片,图片缩小,heic转换,相册清理,照片压缩`（36） |
| `zh-Hant` | `zh-Hant` | Slim - 照片影片壓縮HEIC轉JPG（21） | 相簿儲存空間·手機儲存清理（13） | `圖片壓縮,縮小照片,縮小圖片,heic轉換,相簿清理,照片壓縮`（31） |
| `zh-HK` | `zh-HK` | Slim - 相片影片壓縮HEIC轉JPG（21） | 相簿儲存空間·手機儲存清理（13） | `圖片壓縮,縮小相片,縮小圖片,相片壓縮,相簿清理,heic轉換`（31） |

机器校验（用 slim_ios 仓库 `docs/tools/check-store-listing.py` 跑本定稿 JSON）：

```
locales: 25 target locales + Base=true (26 entries; expected 26)
fields checked: 130 / 130
url fields checked: 52 / 52
max chars: name=29/30 (de), subtitle=30/30 (Base), keywords=88/100 (Base)
keyword terms checked: 175 (duplicates: 0)
price-pattern hits: 0
errors: 0
```

说明：keywords 字符数未硬凑到 100；每个未占满的 locale 都是**没有更多已实测词可放**，不堆未验证词。

---

## 3. 证据方法

- 工具：`python3 ~/.agents/skills/aso-tools/scripts/aso_tools.py appstore-keyword-tracker snapshot --terms-file ... --country <storefront> --lang <lang> --limit 25`（全部经 `apple_gate` search 队列，client `slim_664_aso`）。  
- 规模：25 locale × 261 条查询（5 轮 + 1 条补充：首轮 179 词覆盖三功能核心短语；补轮 29 + 23 + 7 + 22 + 1 条补缺口/去歧义），全部 HTTP 200、0 errors；261 次查询含 1 次重复（nl `opslagruimte` 在第 1、2 轮各查 1 次），唯一词 260 个。  
- storefront/lang：en=us/en-US，ar=sa/ar-SA，ca=es/ca-ES，da=dk/da-DK，de=de/de-DE，es=es/es-ES，fi=fi/fi-FI，fr=fr/fr-FR，hu=hu/hu-HU，id=id/id-ID，it=it/it-IT，ja=jp/ja-JP，ko=kr/ko-KR，nl=nl/nl-NL，pl=pl/pl-PL，pt=pt/pt-PT，ro=ro/ro-RO，ru=ru/ru-RU，th=th/th-TH，tr=tr/tr-TR，uk=ua/uk-UA，vi=vn/vi-VN，zh-Hans=cn/zh_cn，zh-Hant=tw/zh_tw，zh-HK=hk/zh_hk（`zh-Hans` 会 HTTP 400，须 `zh_cn`；`zh_tw`/`zh_hk` 同）。  
- 判词规则（写死、未逐 locale 自由发挥）：  
  1. **进字段的词**：必须是某条实测查询的原词/词根（CJK 同形；屈折语允许格/性/派生形式，如 ru `хранилище` ← `хранилища`）；  
  2. **降级/丢弃**：实测 0 结果、或 Top1/Top2 语义跑偏（如 `pamięć`→记忆游戏、`stocare`→Stocard 会员卡、`памʼять`→追思/脑力训练、`phân tích dung lượng`→测地、`压缩器`→ZIP 解压），或同一 token 已被 name/subtitle 占用（避免跨字段重复）；  
  3. 1.0 尚无构建与评分/排名基线（沿用既有 ASC 记录 6850500977，1.0 版本页 PREPARE_FOR_SUBMISSION），故只取「结果集 + Top1 评分人数/品类」做供给判断，不填 own rank。  

---

## 4. 无证据 / 降级词与改动（相对 item 659 初稿）

### 4.1 逐 locale 改动与降级

| locale | 初稿 → 定稿改动 | 降级/丢弃且原因（证据见附录） |
|---|---|---|
| en | name `Slim: Space Map & Compress`→`Slim: HEIC to JPG & Compress`；subtitle `Photo, Video & HEIC to JPG`→`Photo, Video, Storage Analyzer`；keywords 重排去重、补 `resize/compressor/clean` | `space map` 语义是星图（Sky Guide 384457）、`converter` 汇率跑偏；`phone storage`/`clean storage` 79 万评大词不占 title |
| zh-Hans | name `Slim - 相册空间地图与压缩`→`Slim - 照片视频压缩HEIC转JPG`；subtitle `照片压缩、视频压缩·HEIC转JPG`→`相册存储空间·手机存储清理`；keywords 去 `存储空间`/`视频压缩`、补 `图片缩小` | `压缩器` Top1 解压专家(ZIP) 798425 评、语义跑偏→删；`空间地图` 无搜索量→改 `存储空间`；跨字段去重：`存储空间` 与 subtitle、`视频压缩` 与 name 重复→删，补实测 `图片缩小`（n=24，Top1 图片压缩-照片压缩软件 17763 评） |
| zh-Hant | 同 zh-Hans 结构，用台港用词（照片/影片/相簿/儲存）；keywords 去 `儲存空間`/`影片壓縮` | 同 zh-Hans（`壓縮器` 跑偏 ZIP→删；`相簿清理` 实测 Top1 15 评可打）；跨字段去重：`儲存空間` 与 subtitle、`影片壓縮` 与 name 重复→删（无更多已实测且不重复的词，不硬凑） |
| zh-HK | 同 zh-Hant，用香港用词（相片/影片/相簿/儲存）；keywords 去 `儲存空間`/`影片壓縮` | 同 zh-Hans；`縮小相片`/`相片壓縮` 为 hk 实测原词；跨字段去重：`儲存空間` 与 subtitle、`影片壓縮` 与 name 重复→删 |
| ar | name 去 `خريطة`→`Slim: مساحة التخزين والضغط`；keywords 去 `تخزين`、补 `تحويل/محلل/هاتف/ضاغط` | `معرض` 无实测→删；`محول` 非查询原词→改 `تحويل`；`مساحة الهاتف` Top1 44303 评大词只留 token；跨字段去重：`تخزين` 与 name `التخزين` 同词根（带定冠词）→删 |
| ca | name `mapa d'espai`→`espai`；去 `analitzador` | `analitzador d'espai` **实测 0 结果**、`analitzador` 无证据→删 |
| da | name `Pladskort`→`Lagerplads`；去 `analysator`/`disk`/`størrelse` | `analysér diskplads` **0 结果**、`analysator` 无证据→删；`størrelse` 无实测查询→删；`lager`+`plads` 合并为实测原词 `lagerplads` |
| de | name/subtitle 保留；补 `analyse`（实测 `speicher analyse` 有目标词位） | `analyse` 原初稿无证据，本轮补测 `speicher analyse`/`bildgröße` 后保留 |
| es | name/subtitle 保留；去 `analizador`/`disco` | `analizador de almacenamiento` Top1 是系统微件（跑偏）、仅 4 结果→`analizador` 降级删；`disco` 无实测→删 |
| fi | name `Tilakartta & Pakkaus`→`Tallennustila & Pakkaa`；subtitle 改 `Pienennä kuva, video, HEIC JPG` | `tilakartta` 无搜索量→删；`analysaattori`/`levy`/`koko` 无实测→删；`pakkaa video` Top1 ChatGPT/Messenger 噪声→只用 `pakkaa kuva` 证据 |
| fr | name/subtitle 保留；去 `disque` | `disque` 无实测→删；`analyseur de stockage` 仅 2 结果（Top1 还是荷兰语清理 App）→`analyseur` 保留但标注 **弱证据** |
| hu | name `Térkép`→`Tárhely`；去 `analizátor`/`lemez`/`térkép`/`méret` | `tárhely elemzés` 仅 1 结果→`elemzés` 弱证据保留；`térkép`/`lemez`/`analizátor` 无实测→删 |
| id | name `Peta Ruang`→`Penyimpanan`；去 `ruang`/`disk` | `peta ruang`/`ruang` 无搜索量；`analisis penyimpanan` 仅 6 结果→`analisis` 弱证据保留 |
| it | name `Mappa spazio`→`Spazio`；去 `archivio`/`disco` | `archivio`（非查询词 `archiviazione`）/`disco` 无实测→删；`analizzatore di spazio` 仅 2 结果→弱证据保留 |
| ja | name `写真の空間マップと圧縮`→`写真と動画の圧縮・縮小`；subtitle `HEIC JPG変換・容量削減` | `空間`/`マップ` 无搜索量；`ストレージ 分析` Top1 是发热检测（跑偏）→ 只保留 `ストレージ` token（`空き容量` 实测 Top1 30160 评占位） |
| ko | name `공간 지도 & 압축`→`사진·동영상 압축`；subtitle `HEIC JPG 변환·용량 줄이기` | `분석`/`디스크`/`공간` 无实测（`공간 정리` 实测后保留该短语）→删单 token |
| nl | name `Ruimte`→`Opslag`（`Opslagruimte` 超 30 字）；去 `analyse`/`schijf` | `opslag analyseren`/`ruimte analyseren` **均 0 结果**→`analyse` 删；`schijf` 无实测→删 |
| pl | name/subtitle 保留；去 `pamięć`/`czyść`/`rozmiar`/`obraz`，保留 `czyszczenie` | `pamięć` Top1 记忆游戏(13) 跑偏；`analiza pamięci` Top1 数学游戏→弃；`analiza dysku` 仅 1 结果（Reclaimer）→`analiza` **弱证据**保留 |
| pt | name/subtitle 保留；去 `análise`/`disco`（改 `analisar`） | `disco` 无实测→删；`analisar armazenamento` 仅 5 结果→弱证据保留 |
| ro | name/subtitle 保留；去 `analiză`/`disc` | `stocare` 单查 Top1 是 Stocard 会员卡(购物)→单独不成立，改由 `curățare stocare`/`spațiu de stocare` 实测背书；`analiză stocare` Top1 是吃药提醒(Medical) 跑偏→删 |
| ru | name `Карта памяти`→`Хранилище`（`Карта памяти`=存储卡，误译）；keywords 保留 `память` 但只由 `очистка памяти` 背书 | `память` 单查 Top1 脑力训练(17245)，靠 `очистка памяти`（Top1 Cleanup 27449）成短语；`анализ хранилища` 仅 3 结果→弱证据 |
| th | name `แผนที่พื้นที่`→`พื้นที่จัดเก็บ`；去 `วิเคราะห์`/`ดิสก์`/`ภาพ` | `วิเคราะห์พื้นที่` Top1/2 跑偏（Reclaimer/PriceLocus，3 结果）→删 `วิเคราะห์`；`ย่อขนาดรูป` Top1 PhotoGrid/Meitu 大修图 App（噪声），只留 `ย่อ`/`ขนาด` 弱证据 |
| tr | name `Alan Haritası`→`Depolama`；keywords 去 `depolama`（与 name 重复）、去 `disk` | `depolama analizi` 仅 8 结果（Top1 Smart Cleaner 0 评）→弱证据；`fotoğraf küçült` Top1 Rookie Cam 10552 评修图（噪声）→靠 `boyut küçült`/`fotoğraf sıkıştır` 支撑；跨字段去重：`depolama` 与 name 重复→删 |
| uk | name `Карта пам'яті`→`Сховище`（`Карта пам'яті`=存储卡，误译）；去 `диск` | `памʼять` 单查 Top1 追思纪念 App(29) 跑偏→只由 `очистити памʼять` 背书；`аналіз сховища` 仅 2 结果→弱证据 |
| vi | name `Bản đồ dung lượng`→`Dung lượng & Nén`；去 `phân tích`/`ổ đĩa`/`hình` | `phân tích dung lượng` Top1 测地 App(21745) 跑偏→删；`kiểm tra dung lượng` 工资/借款跑偏→弃；`dọn dẹp dung lượng`/`dọn dẹp bộ nhớ` 实测可用 |

### 4.2 降级/弱证据清单（汇总）

- **无证据直接删**：ca `analitzador`（0 结果）、da `analysator`/`disk`（0 结果）、nl `analyse`（0 结果）、es `analizador`（4 结果且 Top1 跑偏）、ro `analiză`（Top1 跑偏）、vi `phân tích`（Top1 测地）、th `วิเคราะห์`（3 结果全跑偏）、pl `pamięć`/`analiza pamięci`（记忆游戏/数学游戏）、ru/uk `память` 单词（脑力/追思，仅保留短语背书）、zh `压缩器`（ZIP 解压 798425）、以及所有未测过的 `disco/disque/disco/disk` 等。  
- **弱证据保留（1–8 条结果、Top1 ≤1 评或 Top1 跑偏但 Top2/3 对口）**：fr `analyseur`（2 结果）、hu `elemzés`（1 结果）、id `analisis`（6 结果）、it `analizzatore`（2 结果）、pl `analiza`（1 结果）、pt `analisar`（5 结果）、ru `анализ`（3 结果）、th `ย่อ`/`ขนาด`（Top1 修图大 App）、tr `analiz`（8 结果）、uk `аналіз`（2 结果）。这些是「空间分析」窄词，保留 token 但**不作为主打词**；上线后 14 天复测若仍无排名/无展现，下一版删。  
- **format token `jpeg`**：21 个 locale 补测 `heic jpeg`，Top1 多为「图片转 PDF」格式转换器、Top2 常见 `HEIC to JPEG` 转换器 → 属 HEIC→JPG 功能对口的格式词（非压缩意图），保留在 keywords 低位；zh 三线不加 `jpeg`（实测 `heic转jpg` 用 jpg 即可）。  
- **品牌功能名 `Space Map`**：因 `space map` 在 us 是星图（Sky Guide）、在其他语种直译（Карта памяти=存储卡、pl mapa pamięci 等）还会误译，**不进任何 locale 的 name/subtitle**；只留在 description 作功能名。  
- **无证据 locale**：25 个 locale 的最终 keywords **每个词**都有本轮（或本轮+item 659 的 zh/en 首轮）实测查询背书；`Base` 同 en-US。没有任何 locale 处于「完全无证据」状态；上表这些弱词是唯一需要标注置信度低的部分。

---

## 5. 证据附录（每 locale：全部实测查询与 Top1–3）

说明：`n` = 返回结果数（limit=25）；括号内为评分人数；品类取自 Search API `primaryGenreName`。所有快照 `captured_at_utc` 见 `aso-1.0-evidence-20261225.json`（均为 2026-12-25 UTC 当日采集；`captured_at_utc` 为首轮批次启动时间，补测轮次见 JSON `queries[].phase`）。

### en（us/en-US）

name `Slim: HEIC to JPG & Compress` · subtitle `Photo, Video, Storage Analyzer` · keywords `shrink,reduce,size,image,resize,resizer,compressor,cleaner,clean,disk,jpeg,picture,phone`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| heic to jpg | 25 | HEIC to JPG Converter - H2JPG（48，Utilities） | The Image Converter □（16743，Productivity） | HEIC to JPEG : image converter（173，Productivity） |
| compress video | 25 | Compress Videos & Resize Video（18262，Photo & Video） | Video Compress - Shrink Videos（11610，Photo & Video） | Video Compressor - HQ Compress（2233，Photo & Video） |
| photo compressor | 23 | Compress Photos & Pictures（22737，Photo & Video） | Photo Compressor & Resize（303，Utilities） | Photo Compress - Shrink Pics（3544，Photo & Video） |
| compress photo | 25 | Compress Photos & Pictures（22737，Photo & Video） | Photo Compress - Shrink Pics（3544，Photo & Video） | Photo Compress - Resize Pics（23，Utilities） |
| reduce photo size | 25 | Compress Photos & Pictures（22737，Photo & Video） | Image Size（29842，Photo & Video） | Reduce Photo Size - Resizer（11，Utilities） |
| storage analyzer | 25 | Diskspace 3（962，Utilities） | TAME Storage Analyzer（0，Utilities） | Cleanup: Phone Storage Cleaner（797309，Utilities） |
| phone storage | 24 | Cleanup: Phone Storage Cleaner（797309，Utilities） | Dropbox: Cloud Storage Backup（954533，Productivity） | Google Photos: Backup & Edit（1765599，Photo & Video） |
| clean storage | 24 | Cleanup: Phone Storage Cleaner（797309，Utilities） | Cleaner Kit - Clean Up Storage（360289，Utilities） | Swipewipe: Photo Cleaner（109728，Utilities） |
| resize photo | 23 | Image Size（29842，Photo & Video） | Square Fit Photo Video Editor（76814，Photo & Video） | Photo & Picture Resizer（554，Photo & Video） |
| video compressor | 24 | Compress Videos & Resize Video（18262，Photo & Video） | Video Compress - Shrink Videos（11610，Photo & Video） | Video Compressor : Save Space（547，Photo & Video） |
| storage cleaner | 22 | Cleanup: Phone Storage Cleaner（797309，Utilities） | Phone Storage Cleaner: Free up（74247，Utilities） | Cleaner Kit - Clean Up Storage（360289，Utilities） |
| shrink photo | 25 | Image Size（29842，Photo & Video） | Compress Photos & Pictures（22737，Photo & Video） | Smart Reduce: Photo Shrink（0，Photo & Video） |
| disk space | 19 | Diskspace 3（962，Utilities） | Storage Widget - DiskState（0，Productivity） | Disk Space Analyzer & Cleaner（7，Utilities） |
| jpeg compressor | 25 | Compress Photos & Pictures（22737，Photo & Video） | Compress JPEG（0，Photo & Video） | Resize it - compress any image（1133，Photo & Video） |
| image compressor | 24 | Compress Photos & Pictures（22737，Photo & Video） | Image Compressor - MB to kB（53，Photo & Video） | Resize it - compress any image（1133，Photo & Video） |
| resizer | 24 | Image Resizer Free（86，Shopping） | ReSIZER - Simple Photo Resizer（29，Photo & Video） | Image Size（29842，Photo & Video） |
| photo shrinker | 25 | Image Size（29842，Photo & Video） | Compress Photos & Pictures（22737，Photo & Video） | Resize it - compress any image（1133，Photo & Video） |
| picture compressor | 25 | Compress Photos & Pictures（22737，Photo & Video） | Photo Compress - Shrink Pics（3544，Photo & Video） | Resize it - compress any image（1133，Photo & Video） |

keywords 词 → 背书查询：`shrink`→`shrink photo`；`reduce`→`reduce photo size`；`size`→`reduce photo size`；`image`→`image compressor`；`resize`→`resize photo`；`resizer`→`resizer`；`compressor`→`photo compressor`；`cleaner`→`storage cleaner`；`clean`→`clean storage`；`disk`→`disk space`；`jpeg`→`jpeg compressor`；`picture`→`picture compressor`；`phone`→`phone storage`

### ar（sa/ar-SA）

name `Slim: مساحة التخزين والضغط` · subtitle `ضغط الصور والفيديو وHEIC/JPG` · keywords `تنظيف,تقليل,حجم,تحويل,محلل,هاتف,ضاغط`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| ضغط الصور | 17 | ضغط الصور - تقليل الحجم بسرعة（20，Photo & Video） | ضغط الصور - تقليل حجم الصورة（123，Photo & Video） | ضغط فيديو وصور - تصغير الحجم（100，Photo & Video） |
| ضغط الفيديو | 23 | ضغط الفيديو（3961，Photo & Video） | ضغط فيديو وصور - تصغير الحجم（100，Photo & Video） | إدارة الملفات (حمّل)（759628，Photo & Video） |
| تحويل heic إلى jpg | 24 | تحويل HEIC إلى JPG（0，Utilities） | تحويل الصور إلى JPG HEIC PNG（41，Utilities） | محول الصور - تحويل إلى ملف PDF（549，Productivity） |
| تقليل حجم الصور | 25 | ضغط الصور - تقليل حجم الصورة（123，Photo & Video） | حجم الصورة - مقاس الصورة（2263，Photo & Video） | ضاغط الفيديو والصور（1332，Productivity） |
| مساحة التخزين | 25 | TeraBox: 1TB سحابي & مساحة AI（9286，Productivity） | Cleanup: تنظيف مساحة الهاتف（44303，Utilities） | Phone Cleaner - تنظيف الايفون（1886，Utilities） |
| تنظيف الصور | 22 | ‫Snapseed: محرّر الصور، كاميرا（2916，Photo & Video） | Photo Retouch:تعديل الصور مسح（38277，Photo & Video） | Cleanup: تنظيف مساحة الهاتف（44303，Utilities） |
| محلل التخزين | 3 | TAME محلل تخزين الآيفون（0，Utilities） | Universal Speed Test（0，Utilities） | Reclaimer（0，Utilities） |
| ضاغط الصور | 23 | ضغط الصور - تقليل حجم الصورة（123，Photo & Video） | ضاغط الصور（1，Photo & Video） | ضاغط الفيديو والصور（1332，Productivity） |
| مساحة الهاتف | 25 | Cleanup: تنظيف مساحة الهاتف（44303，Utilities） | نظف الآن: موفر مساحة الهاتف（112，Utilities） | تنظيف مساحة الهاتف - Clearo（23，Utilities） |
| heic jpeg | 25 | محول الصور - تحويل إلى ملف PDF（549，Productivity） | محول JPG / PNG（1749，Photo & Video） | JPEG-PNG Image file converter（1718，Photo & Video） |

keywords 词 → 背书查询：`تنظيف`→`تنظيف الصور`；`تقليل`→`تقليل حجم الصور`；`حجم`→`تقليل حجم الصور`；`تحويل`→`تحويل heic إلى jpg`；`محلل`→`محلل التخزين`；`هاتف`→`مساحة الهاتف`；`ضاغط`→`ضاغط الصور`

### ca（es/ca-ES）

name `Slim: espai i comprimir` · subtitle `Foto, vídeo i HEIC a JPG` · keywords `emmagatzematge,reduir,mida,netejar,imatge,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| comprimir foto | 24 | Compresor de Fotos（561，Photo & Video） | Compresor de fotos fácil（45，Photo & Video） | Compressor de vídeo i foto（115，Productivity） |
| comprimir vídeo | 25 | Comprimir vídeo - compressió（3649，Photo & Video） | Comprimir vídeo - dividir（12，Photo & Video） | Comprimir Video y Fotos Master（207，Photo & Video） |
| reduir mida foto | 23 | Mida d'imatge（661，Photo & Video） | Comprimir vídeo - compressió（3649，Photo & Video） | Compressor de vídeo i foto（115，Productivity） |
| heic a jpg | 23 | Convertidor HEIC a JPG, PNG（29，Photo & Video） | HEIC a JPG - Convertidor（1，Photo & Video） | HEIC a JPG – Media Toolkit（0，Photo & Video） |
| emmagatzematge | 20 | Optimitzador Emmagatzematge AI（9，Utilities） | Netejador d'emmagatzematge Neo（2，Utilities） | Google Fotos（139151，Photo & Video） |
| netejar fotos | 25 | Meerabel - Netejar fotos（0，Photo & Video） | Clear − Netejar fotos i espai（2，Utilities） | Netejar Fotos - Swipekit（0，Utilities） |
| analitzador d'espai | 0 | — | — | — |
| espai d'emmagatzematge | 23 | Google Drive（848117，Productivity） | GlidePic: Neteja de Galeria（11，Utilities） | Allibera espai : Declutta（9，Utilities） |
| reduir imatge | 24 | Comprimir vídeo - compressió（3649，Photo & Video） | Mida d'imatge（661，Photo & Video） | Photo Compressor: AI Cleaner（40，Photo & Video） |
| heic jpeg | 22 | HEIC, JPEG, PNG Image Convert（0，Utilities） | Convertir Foto en PDF（161，Productivity） | HEIC to JPEG - Photo Converter（11，Photo & Video） |

keywords 词 → 背书查询：`emmagatzematge`→`emmagatzematge`；`reduir`→`reduir mida foto`；`mida`→`reduir mida foto`；`netejar`→`netejar fotos`；`imatge`→`reduir imatge`；`jpeg`→`heic jpeg`

### da（dk/da-DK）

name `Slim: Lagerplads & Komprimer` · subtitle `Foto, video og HEIC til JPG` · keywords `billede,formindsk,ryd,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| komprimer foto | 25 | Komprimer foto - mindre filer（0，Photo & Video） | Komprimer Fotos og Videoer（1，Productivity） | Fotokompressor: Komprimér Foto（1，Photo & Video） |
| komprimer video | 23 | Komprimer video - Reducer fil（26，Photo & Video） | Komprimer video: spar plads（0，Productivity） | Komprimer video: Frigør plads（0，Photo & Video） |
| formindsk billede | 25 | Billedestørrelse（125，Photo & Video） | Konverter: video, billede, lyd（0，Utilities） | Billedkompressor（1，Photo & Video） |
| heic til jpg | 24 | HEIC til JPG Konverter（1，Utilities） | ConvertMagic: HEIC til JPG（1，Photo & Video） | HEIC til JPG, PNG-konverter（4，Photo & Video） |
| lagerplads | 23 | Frigør lagerplads : Declutta（2，Utilities） | Google Drev（74432，Productivity） | Cleaner Kit - Enkel telefon（1537，Utilities） |
| ryd op for billeder | 25 | CleanX: Ryd op i dine billeder（234，Utilities） | Swipewipe: Ryd Op & Slet（1325，Utilities） | Picnic: Ryd op i lager（357，Photo & Video） |
| analysér diskplads | 0 | — | — | — |
| ryd op i lager | 25 | Ryd op i lager: Master Swiper（1，Utilities） | Picnic: Ryd op i lager（357，Photo & Video） | Ryd op i lageret - Sweep（2，Utilities） |
| komprimer billede | 25 | Komprimer billede（7，Graphics & Design） | Komprimer billede: Fotos（0，Productivity） | Komprimer billede - MB til KB（0，Photo & Video） |
| heic jpeg | 22 | Image Converter: Photo to PDF­（25，Productivity） | HEIC to JPEG - Image Converter（1，Photo & Video） | HEIC to JPEG : image converter（1，Productivity） |

keywords 词 → 背书查询：`billede`→`formindsk billede`；`formindsk`→`formindsk billede`；`ryd`→`ryd op for billeder`；`jpeg`→`heic jpeg`

### de（de/de-DE）

name `Slim: Speicher & Komprimieren` · subtitle `Foto, Video & HEIC als JPG` · keywords `analyse,speicherplatz,bild,verkleinern,größe,reinigen,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| foto komprimieren | 22 | Foto Komprimierer（1500，Photo & Video） | Bildgröße（3105，Photo & Video） | Foto & Video komprimieren Bild（0，Productivity） |
| video komprimieren | 24 | Video Komprimierer（2969，Photo & Video） | Einfacher Video Kompressor（564，Photo & Video） | Video kompressor - Schrumpfen（2359，Photo & Video） |
| fotos verkleinern | 25 | Bildgröße（3105，Photo & Video） | Foto Komprimierer（1500，Photo & Video） | Fotos und Bilder Verkleinern（71，Photo & Video） |
| heic in jpg | 24 | HEIC in JPG – Media Toolkit（0，Photo & Video） | HEIC in JPG: Bilder umwandeln（0，Photo & Video） | HEIC in JPG: Bildkonverter（1，Utilities） |
| speicherplatz | 23 | Cleanup: Speicher-Reiniger（37886，Utilities） | Speicherplatz 3（6886，Utilities） | Cleaner Kit: Speicher Reinigen（14083，Utilities） |
| speicher reinigen | 25 | Cleanup: Speicher-Reiniger（37886，Utilities） | AI Cleaner: Speicher Reinigen（7021，Utilities） | Cleaner Kit: Speicher Reinigen（14083，Utilities） |
| speicher analysieren | 6 | Roulette-Analyse（0，Utilities） | Scanner-Dokumente PDF（0，Utilities） | Speicher Cleaner - Fotoordner（0，Utilities） |
| speicher analyse | 22 | OrbitDisk – Speicheranalyse（1，Utilities） | FileScope - Speicheranalyse（0，Utilities） | Speicher Reiniger & Analyse（0，Utilities） |
| bild komprimieren | 22 | Foto Komprimierer（1500，Photo & Video） | Bild komprimieren（10，Graphics & Design） | Foto & Video komprimieren Bild（0，Productivity） |
| bildgröße | 22 | Bildgröße（3105，Photo & Video） | Bildgröße ändern: PreciseSize（0，Photo & Video） | Croc Foto: Bildgröße & NoCrop（16，Photo & Video） |
| heic jpeg | 24 | Bild Konverter: Foto zu PDF（512，Productivity） | HEIC to JPEG - Image Converter（177，Photo & Video） | HEIC, JPEG, PNG Image Convert（0，Utilities） |

keywords 词 → 背书查询：`analyse`→`speicher analyse`；`speicherplatz`→`speicherplatz`；`bild`→`bild komprimieren`；`verkleinern`→`fotos verkleinern`；`größe`→`bildgröße`；`reinigen`→`speicher reinigen`；`jpeg`→`heic jpeg`

### es（es/es-ES）

name `Slim: Espacio & Compresión` · subtitle `Foto, vídeo y HEIC a JPG` · keywords `almacenamiento,comprimir,imagen,reducir,tamaño,limpiar,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| comprimir fotos | 23 | Compresor de Fotos（561，Photo & Video） | iZip –  Zip Unzip Unrar（14783，Utilities） | Compresor de fotos fácil（45，Photo & Video） |
| comprimir video | 24 | Compresor de Video Fácil（471，Photo & Video） | Compresor vídeo - encoger（3649，Photo & Video） | Panda Video Compress & Convert（168，Photo & Video） |
| reducir tamaño foto | 25 | Compresor de Fotos（561，Photo & Video） | Tamaño de Foto（661，Photo & Video） | Reducir el tamaño de la foto（0，Utilities） |
| heic a jpg | 23 | Convertidor HEIC a JPG, PNG（29，Photo & Video） | HEIC a JPG - Convertidor（1，Photo & Video） | HEIC a JPG – Media Toolkit（0，Photo & Video） |
| almacenamiento | 22 | Cleanup: Limpiador de fotos（38978，Utilities） | TeraBox: 1TB en la Nube e IA（1300，Productivity） | Limpiador de espacio（480，Utilities） |
| limpiar fotos | 24 | Swipewipe: Limpiar Fotos（1176，Utilities） | Cleanup: Limpiador de fotos（38978，Utilities） | Clever Cleaner: Limpiador（10354，Productivity） |
| analizador de almacenamiento | 4 | Actividad del Sistema - Widget（0，Reference） | Reclaimer（1，Utilities） | Felix Cronología y Limpiador（0，Utilities） |
| espacio de almacenamiento | 24 | Cleanup: Limpiador de fotos（38978，Utilities） | AI Cleaner - Liberar Espacio（6509，Utilities） | Movistar Cloud（25851，Productivity） |
| reducir imagen | 23 | Comprimir y Reducir Fotos（0，Photo & Video） | Comprimir vídeo - Reducir foto（35，Productivity） | Redimensionar Foto - Reducir（0，Photo & Video） |
| heic jpeg | 22 | HEIC, JPEG, PNG Image Convert（0，Utilities） | Convertidor de Foto a PDF（161，Productivity） | HEIC to JPEG - Photo Converter（11，Photo & Video） |

keywords 词 → 背书查询：`almacenamiento`→`almacenamiento`；`comprimir`→`comprimir fotos`；`imagen`→`reducir imagen`；`reducir`→`reducir tamaño foto`；`tamaño`→`reducir tamaño foto`；`limpiar`→`limpiar fotos`；`jpeg`→`heic jpeg`

### fi（fi/fi-FI）

name `Slim: Tallennustila & Pakkaa` · subtitle `Pienennä kuva, video, HEIC JPG` · keywords `siivoa,levytila,jpeg,kuvat`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| pienennä kuva | 21 | Resize Photo : Pakkaa kuva（1，Graphics & Design） | Kompressoi Video ja Kuva（0，Productivity） | Pakkaa video ja pienennä kuvat（0，Photo & Video） |
| pienennä video | 22 | Videomuunnin ja pakkaaja（7，Photo & Video） | Resize Video Compressor App（1，Productivity） | Videopakkaaja - HEVCut（1，Photo & Video） |
| pakkaa video | 24 | ChatGPT（69881，Productivity） | Messenger（33804，Social Networking） | Pakkaa Video - Pienenna Kokoa（0，Photo & Video） |
| heic jpg | 24 | HEIC-JPG-Muunnin（0，Utilities） | Image Converter: HEIC/JPG/PDF（0，Utilities） | Image Converter: HEIC-JPG-PNG（0，Photo & Video） |
| tallennustila | 21 | Cleanup: Puhelimen Puhdistin（2439，Utilities） | Google Drive – verkossa（43344，Productivity） | Google Kuvat（5582，Photo & Video） |
| levytila | 2 | Video Compressor - Reduce size（10，Photo & Video） | QuickExplorer - Tiedostot（0，Utilities） | — |
| siivoa kuvat | 24 | GlidePic: Siivoa Kuvat（8，Utilities） | Meerabel – Siivoa kuvat（0，Photo & Video） | Picalune – Siivoa Kuvat（0，Utilities） |
| pakkaa kuva | 23 | Pakkaa Kuvat ja Videot（0，Utilities） | Pakkaa kuva - MB:stä KB:hen（0，Photo & Video） | Resize Photo : Pakkaa kuva（1，Graphics & Design） |
| heic jpeg | 22 | Image Converter: Photo to PDF（12，Productivity） | HEIC to JPEG : image converter（3，Productivity） | HEIC to JPEG - Convert to jpg（0，Utilities） |

keywords 词 → 背书查询：`siivoa`→`siivoa kuvat`；`levytila`→`levytila`；`jpeg`→`heic jpeg`；`kuvat`→`siivoa kuvat`

### fr（fr/fr-FR）

name `Slim : Espace & Compression` · subtitle `Photo, vidéo et HEIC en JPG` · keywords `stockage,analyseur,comprimer,image,réduire,taille,nettoyer,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| comprimer photo | 23 | TidyByte: Photo Cleaner（18，Utilities） | Compresser Photos & Images（1，Photo & Video） | Compression Vidéo Facile（211，Photo & Video） |
| comprimer vidéo | 24 | Compression Vidéo Facile（211，Photo & Video） | compresser video + redim image（14，Photo & Video） | Comprimer vidéos - OneShrink（0，Photo & Video） |
| réduire taille photo | 25 | Compression Photo（1891，Photo & Video） | Taille de l'image（1813，Photo & Video） | Compresser Photo Vidéo Réduire（3，Productivity） |
| heic en jpg | 24 | HEIC en JPG: Convertir Photo（0，Productivity） | HEIC en JPG - HEICase（0，Utilities） | Convertisseur HEIC en JPG, PNG（21，Photo & Video） |
| stockage | 21 | Cleanup: Nettoyeur de stockage（52930，Utilities） | Cleaner Kit: Nettoyage iPhone（21037，Utilities） | Swipewipe: Nettoyer Photos（8883，Utilities） |
| nettoyer photos | 24 | Swipewipe: Nettoyer Photos（8883，Utilities） | Cleanup: Nettoyeur de stockage（52930，Utilities） | AI Cleaner: Nettoyage iPhone（9597，Utilities） |
| analyseur de stockage | 2 | Telefoonreiniger・Schone Opslag（1，Utilities） | Tidywake: Analyse du stockage（0，Utilities） | — |
| espace de stockage | 24 | Libérer de l'espace : Declutta（24，Utilities） | Nettoyage Phone: Photo Cleaner（1829，Utilities） | Swipewipe: Nettoyer Photos（8883，Utilities） |
| réduire image | 25 | Taille de l'image（1813，Photo & Video） | Compresser l'image（8，Graphics & Design） | Compression Photo（1891，Photo & Video） |
| heic jpeg | 24 | Convertir des Photos en PDF­（642，Productivity） | Converter JPEG PNG HEIC（495，Photo & Video） | HEIC to JPEG : image converter（38，Productivity） |

keywords 词 → 背书查询：`stockage`→`stockage`；`analyseur`→`analyseur de stockage`；`comprimer`→`comprimer photo`；`image`→`réduire image`；`réduire`→`réduire taille photo`；`taille`→`réduire taille photo`；`nettoyer`→`nettoyer photos`；`jpeg`→`heic jpeg`

### hu（hu/hu-HU）

name `Slim: Tárhely és tömörítés` · subtitle `Fotó, videó és HEIC JPG-be` · keywords `kép,kicsinyít,tisztítás,elemzés,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| fotó tömörítés | 25 | Fotó tömörítés: PREON（0，Photo & Video） | Fotó tömörítés - Image Tool（0，Photo & Video） | Fotó Tömörítés & Átméretezés（0，Photo & Video） |
| videó tömörítés | 23 | Top Compressor-Videó tömörítés（0，Photo & Video） | Fotó és videó tömörítés（0，Productivity） | Minőségi Videó Tömörítés（0，Utilities） |
| kép kicsinyítése | 24 | Fotóméret - Kép átméretezés（3，Photo & Video） | Kép tömörítő（1，Photo & Video） | Videó és kép tömörítés（0，Photo & Video） |
| heic jpg | 24 | HEIC & PDF to JPG Converter（1，Photo & Video） | HEIC konverter HEIC JPG PDF（0，Productivity） | HEIC-JPG Konverter（0，Utilities） |
| tárhely | 25 | Cleanup: Telefon Tisztító（3048，Utilities） | Tiszta Tárhely - Fotó Tisztító（15，Utilities） | Google Drive（132289，Productivity） |
| fotó tisztítás | 25 | Fotó tisztítás & javítás（0，Photo & Video） | Fotó Tisztítás: Okos Album（0，Utilities） | Photo Recovery: tisztítás（0，Utilities） |
| tárhely elemzés | 1 | TidyHero: Fotó Tisztító（0，Utilities） | — | — |
| heic jpeg | 22 | Image Converter: Photo to PDF（34，Productivity） | HEIC to JPEG : image converter（7，Productivity） | HEIC to JPEG - Image Converter（24，Photo & Video） |

keywords 词 → 背书查询：`kép`→`kép kicsinyítése`；`kicsinyít`→`kép kicsinyítése`；`tisztítás`→`fotó tisztítás`；`elemzés`→`tárhely elemzés`；`jpeg`→`heic jpeg`

### id（id/id-ID）

name `Slim: Penyimpanan & Kompres` · subtitle `Foto, video & HEIC ke JPG` · keywords `analisis,gambar,perkecil,ukuran,bersihkan,galeri,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| kompres foto | 25 | Compress Photos & Pictures（7111，Photo & Video） | CamScanner - PDF Scanner App（465243，Productivity） | Kompres Foto - MB ke KB（1，Photo & Video） |
| kompres video | 21 | Kompres video - Kurangi ukuran（5302，Photo & Video） | Compress Videos & Resize Video（11381，Photo & Video） | Panda Video Compress & Convert（2424，Photo & Video） |
| perkecil ukuran foto | 25 | Compress Photos & Pictures（7111，Photo & Video） | Kompres Foto & Perkecil Ukuran（22，Photo & Video） | Perkecil Ukuran Foto & Gambar（0，Photo & Video） |
| heic ke jpg | 23 | Pengonversi HEIC ke JPG, PNG（4，Photo & Video） | HEIC ke JPG - HEICase（0，Utilities） | Image Converter - JPG PNG HEIC（70，Photo & Video） |
| penyimpanan | 21 | TeraBox: 1TB Cloud & Ruang AI（14692，Productivity） | Cleanup: Pembersih Penyimpanan（34931，Utilities） | Google Drive – penyimpanan（928476，Productivity） |
| bersihkan galeri | 25 | CleanX: Pembersih Galeri Foto（520，Utilities） | Swiper Bersihkan Galeri Anda（0，Photo & Video） | Swipeo – Bersihkan Galeri Foto（0，Utilities） |
| analisis penyimpanan | 6 | Cleaner AI: Free Up Space（1，Utilities） | Pembersih Utama（0，Utilities） | TidyHero: AI Cleaner（0，Utilities） |
| kompres gambar | 25 | Compress Photos & Pictures（7111，Photo & Video） | Kompres Foto - MB ke KB（1，Photo & Video） | Kompres Foto & Perkecil Ukuran（22，Photo & Video） |
| heic jpeg | 24 | Image Converter: JPG to PDF（169，Productivity） | HEIC to JPEG - Image Converter（20，Photo & Video） | JPEG-PNG Image file converter（1081，Photo & Video） |

keywords 词 → 背书查询：`analisis`→`analisis penyimpanan`；`gambar`→`kompres gambar`；`perkecil`→`perkecil ukuran foto`；`ukuran`→`perkecil ukuran foto`；`bersihkan`→`bersihkan galeri`；`galeri`→`bersihkan galeri`；`jpeg`→`heic jpeg`

### it（it/it-IT）

name `Slim: Spazio & Comprimi` · subtitle `Foto, video e HEIC in JPG` · keywords `comprimere,analizzatore,ridurre,dimensione,pulire,immagine,pulizia,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| comprimere foto | 23 | Foto Compress: Comprimere foto（1015，Photo & Video） | CamScanner - PDF Scanner App（125648，Productivity） | Comprimi Foto: Compressore（11，Photo & Video） |
| comprimere video | 22 | Compressore video - ridurre（3434，Photo & Video） | Compressione Video Facile（306，Photo & Video） | Comprimere Video e Foto Master（222，Photo & Video） |
| ridurre dimensione foto | 23 | Dimensione Immagine（790，Photo & Video） | Compressore video - ridurre（3434，Photo & Video） | Comprimere Video e Foto Master（222，Photo & Video） |
| heic in jpg | 24 | Convertitore HEIC in JPG PNG（0，Utilities） | HEIC in JPG - HEICase（0，Utilities） | Convertitore HEIC in JPG, PDF（0，Photo & Video） |
| spazio di archiviazione | 23 | Swipewipe: Pulizia Foto（1351，Utilities） | Google Drive – archiviazione（606459，Productivity） | Spazio 3（8151，Utilities） |
| pulire foto | 24 | Ritocco foto - Rimuovi oggetti（404，Photo & Video） | Swipewipe: Pulizia Foto（1351，Utilities） | Rripristinare vecchie foto（9，Photo & Video） |
| analizzatore di spazio | 2 | Felix Cronologia & Pulizia（0，Utilities） | Reclaimer（0，Utilities） | — |
| ridurre immagine | 25 | Dimensione Immagine（790，Photo & Video） | Ridimensionatore di Immagini.（0，Photo & Video） | Comprimi immagine（2，Graphics & Design） |
| pulizia foto | 23 | Swipewipe: Pulizia Foto（1351，Utilities） | Cleanup: Pulizia del telefono（35593，Utilities） | Slidebox: Pulizia Foto（556，Photo & Video） |
| heic jpeg | 22 | Convertitore di Foto in PDF（670，Productivity） | HEIC to JPEG : image converter（15，Productivity） | HEIC to JPEG - Image Converter（13，Photo & Video） |

keywords 词 → 背书查询：`comprimere`→`comprimere foto`；`analizzatore`→`analizzatore di spazio`；`ridurre`→`ridurre dimensione foto`；`dimensione`→`ridurre dimensione foto`；`pulire`→`pulire foto`；`immagine`→`ridurre immagine`；`pulizia`→`pulizia foto`；`jpeg`→`heic jpeg`

### ja（jp/ja-JP）

name `Slim - 写真と動画の圧縮・縮小` · subtitle `HEIC JPG変換・容量削減` · keywords `ストレージ,空き容量,画像,整理,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| 写真 圧縮 | 23 | 画像圧縮・動画圧縮・写真圧縮で空き容量を増やすリサイズ圧縮（3409，Productivity） | かんたん写真圧縮 - まとめてサイズを小さく・容量削減（3401，Photo & Video） | かんたん動画圧縮 - リサイズやファイル形式の変換（16543，Photo & Video） |
| 動画 圧縮 | 25 | かんたん動画圧縮 - リサイズやファイル形式の変換（16543，Photo & Video） | 動画やビデオを圧縮 - 動画サイズを小さくする,写真画像縮小（11320，Photo & Video） | かんたん動画圧縮 - 動画サイズを小さくする（6，Photo & Video） |
| 写真 縮小 | 25 | 画像サイズ（14233，Photo & Video） | 写真リサイズ 画像サイズ変更 & 縮小アプリ（4509，Photo & Video） | 画像圧縮・動画圧縮・写真圧縮で空き容量を増やすリサイズ圧縮（3409，Productivity） |
| heic jpg 変換 | 22 | JPEG - PNG 変換 〜画像フォーマットを変換（20953，Photo & Video） | HEIC JPG 変換（5，Photo & Video） | 写真リサイズ - 画像圧縮・画像サイズ変更・容量削減アプリ（765，Photo & Video） |
| ストレージ 分析 | 21 | Device Kit: スマホの発熱・温度チェック（31，Utilities） | バッテリー分析：充電・端末診断（0，Utilities） | ストレージ空き容量を増やす（0，Utilities） |
| 写真 整理 | 20 | Cleanup：スマホ写真をかんたん整理！（30160，Utilities） | SwipeNow - 写真整理アプリ（120，Productivity） | 簡単写真整理: スワイプで写真削除（23，Utilities） |
| 容量 削減 | 25 | 画像圧縮・動画圧縮・写真圧縮で空き容量を増やすリサイズ圧縮（3409，Productivity） | クリーナー - 写真整理, ストレージ容量を掃除（2014，Utilities） | 動画と写真の容量削減 - ストレージを整理して節約（3，Utilities） |
| 写真圧縮 | 20 | 画像圧縮・動画圧縮・写真圧縮で空き容量を増やすリサイズ圧縮（3409，Productivity） | かんたん写真圧縮 - まとめてサイズを小さく・容量削減（3401，Photo & Video） | 写真圧縮‐画像のサイズを減らし（2370，Photo & Video） |
| 空き容量 | 24 | Cleanup：スマホ写真をかんたん整理！（30160，Utilities） | クリーンアップマスター - スマートクリーナー（44661，Productivity） | 容量を軽くするアプリ - フォトヘルパー（40，Utilities） |
| 画像 圧縮 | 25 | 画像圧縮・動画圧縮・写真圧縮で空き容量を増やすリサイズ圧縮（3409，Productivity） | かんたん写真圧縮 - まとめてサイズを小さく・容量削減（3401，Photo & Video） | 画像サイズ（14233，Photo & Video） |
| heic jpeg | 25 | JPEG - PNG 変換 〜画像フォーマットを変換（20953，Photo & Video） | HEIC, JPEG, PNG Image Convert（0，Utilities） | 簡単写真変換：画像形式変換/HEIC/JPEG/PNG（2，Utilities） |

keywords 词 → 背书查询：`ストレージ`→`ストレージ 分析`；`空き容量`→`空き容量`；`画像`→`画像 圧縮`；`整理`→`写真 整理`；`jpeg`→`heic jpeg`

### ko（kr/ko-KR）

name `Slim: 사진·동영상 압축` · subtitle `HEIC JPG 변환·용량 줄이기` · keywords `저장공간,이미지 크기,사진 정리,공간 정리,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| 사진 압축 | 24 | 사진압축 - 사진용량 줄이기（175，Photo & Video） | 사진 압축기 - 이미지 사이즈 축소（981，Photo & Video） | Unzip - Zip압박 붕대 Unrar압축 해제（27349，Productivity） |
| 동영상 압축 | 23 | 비디오 압축기 - 비디오 압축,파일 크기 줄이다（5101，Photo & Video） | 동영상 압축 - 영상 용량 줄이기（2，Utilities） | 간편한 동영상 압축 - 영화 크기 조정（237，Photo & Video） |
| 사진 줄이기 | 23 | 이미지 사이즈（3333，Photo & Video） | InstaSize 이미지 크기 조정 및 사진 자르기（69551，Photo & Video） | Wallpaper Optimizer Lite（620，Photo & Video） |
| heic jpg 변환 | 25 | HEIC JPG 변환（0，Photo & Video） | 확장자변환 - 사진 확장자 변경（2241，Utilities） | HEIC JPG 변환: Convertly（0，Photo & Video） |
| 저장공간 | 21 | TeraBox: 1TB 클라우드 저장소 & AI 공간（5091，Productivity） | 네이버 MYBOX - NAVER MYBOX（9537，Utilities） | Cleanup: 핸드폰 저장 공간 정리（4757，Utilities） |
| 사진 정리 | 25 | Slidebox: 사진 정리 앱（24499，Photo & Video） | 사진청소기 - 사진정리, 클린업, 압축（5933，Utilities） | ALPACA - 앨범의 사진을 간단 정리 삭제하여 용량 확보하기（9333，Productivity） |
| 용량 줄이기 | 24 | 사진압축 - 사진용량 줄이기（175，Photo & Video） | 비디오 압축기 - 비디오 압축,파일 크기 줄이다（5101，Photo & Video） | Velo - 사진 용량 줄이기, 동영상 압축（17，Photo & Video） |
| 이미지 크기 | 25 | 이미지 사이즈（3333，Photo & Video） | 이미지 크기 - 사진 압축 및 크기 조정 및 포맷 변환（242，Photo & Video） | InstaSize 이미지 크기 조정 및 사진 자르기（69551，Photo & Video） |
| 공간 정리 | 25 | Cleanup: 핸드폰 저장 공간 정리（4757，Utilities） | Cleaner Kit - 사진, 휴대폰 정리, 청소（8453，Utilities） | Clean upup - AI 휴대폰 공간 정리 전문가（3，Utilities） |
| heic jpeg | 25 | 이미지 변환기: 사진을 PDF 파일 확장자로 변환（1425，Productivity） | 이미지 변환 JPG 변환 PNG HEIC JPEG（0，Productivity） | HEIC, JPEG, PNG Image Convert（0，Utilities） |

keywords 词 → 背书查询：`저장공간`→`저장공간`；`이미지 크기`→`이미지 크기`；`사진 정리`→`사진 정리`；`공간 정리`→`공간 정리`；`jpeg`→`heic jpeg`

### nl（nl/nl-NL）

name `Slim: Opslag & Comprimeren` · subtitle `Foto, video & HEIC naar JPG` · keywords `verkleinen,grootte,opschonen,afbeelding,opslagruimte,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| foto comprimeren | 23 | Comprimeer & Verklein Foto's（0，Photo & Video） | Fotocompressie - verkleinen（11，Photo & Video） | Foto Verkleinen & Comprimeren（2，Photo & Video） |
| video comprimeren | 25 | Compress Videos & Resize Video（399，Photo & Video） | Video Compressor - Resize（37，Photo & Video） | Compressor - video comprimeren（219，Photo & Video） |
| foto verkleinen | 24 | Foto Verkleinen（60，Utilities） | Foto Verkleinen & Comprimeren（2，Photo & Video） | Foto Grootte（599，Photo & Video） |
| heic naar jpg | 24 | HEIC naar JPG: Foto converter（0，Photo & Video） | ConvertMagic: HEIC naar JPG（19，Photo & Video） | HEIC Converter HEIC naar JPG（0，Productivity） |
| opslagruimte | 21 | Opslagruimte creëren（0，Photo & Video） | Tidy: Opslagruimte vrijmaken（0，Utilities） | SlimPix Opslagruimte Opruimer（0，Utilities） |
| foto's opschonen | 25 | Foto's opschonen - Swipe（0，Utilities） | Cleanup: Telefoon Opschoner（11155，Utilities） | Foto's opschonen: Pure Cleaner（0，Utilities） |
| opslag analyseren | 0 | — | — | — |
| opslagruimte | 21 | Opslagruimte creëren（0，Photo & Video） | Tidy: Opslagruimte vrijmaken（0，Utilities） | SlimPix Opslagruimte Opruimer（0，Utilities） |
| ruimte analyseren | 0 | — | — | — |
| afbeelding verkleinen | 23 | Foto verkleinen & afbeeldingen（0，Photo & Video） | Foto Verkleinen（60，Utilities） | Resize Everything: Verkleinen（0，Photo & Video） |
| heic jpeg | 23 | Image Converter: Photo to PDF（121，Productivity） | HEIC to JPEG - Image Converter（9，Photo & Video） | ConvertMagic: HEIC naar JPG（19，Photo & Video） |
| foto grootte | 23 | Foto Grootte（599，Photo & Video） | InstaSize AI Photo Editor（4018，Photo & Video） | Fotogrootte - Formaat Wijzigen（3，Photo & Video） |

keywords 词 → 背书查询：`verkleinen`→`foto verkleinen`；`grootte`→`foto grootte`；`opschonen`→`foto's opschonen`；`afbeelding`→`afbeelding verkleinen`；`opslagruimte`→`opslagruimte`；`jpeg`→`heic jpeg`

### pl（pl/pl-PL）

name `Slim: Miejsce i kompresja` · subtitle `Zdjęcia, wideo i HEIC do JPG` · keywords `zmniejsz,czyszczenie,dysk,analiza,zdjęcie,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| kompresja zdjęć | 24 | Kompresja Zdjęć: Obraz & Wideo（0，Productivity） | Kompresja zdjęć - mniej MB（4，Photo & Video） | Kompresja zdjęć: PREON（1，Photo & Video） |
| kompresja wideo | 23 | Kompresja wideo - Resize Video（67，Photo & Video） | Konwerter wideo-wyodrębnić mp3（293，Utilities） | Kompresuj wideo - kompresja（78，Photo & Video） |
| zmniejsz zdjęcie | 25 | Zmniejsz Zdjęcie（55，Photo & Video） | Zmniejsz zdjęcie - SizeFit（0，Utilities） | Zmniejsz Zdjęcie do KB, KBora（0，Photo & Video） |
| heic na jpg | 24 | HEIC na JPG: Konwerter Zdjęć（0，Productivity） | Konwerter HEIC na JPG PNG SVG（3，Productivity） | HEIC na JPG - HEICase（0，Utilities） |
| pamięć | 25 | Gry na pamięć: Memz（13，Games） | Memory • Memosy klasyczne（289，Games） | NeuroNation - Trening Umysłu（1466，Education） |
| czyszczenie pamięci | 24 | Cleanup : Wyczyść Telefonu（10651，Utilities） | Czyszczenie pamięci: Cleaner（0，Utilities） | Czyszczenie Pamięci - CleanLab（0，Utilities） |
| analiza pamięci | 1 | Mathy: gra matematyczna（0，Education） | — | — |
| analiza dysku | 1 | Reclaimer（0，Utilities） | — | — |
| miejsce na dysku | 3 | Kompresja zdjęć i filmów（1，Productivity） | Disk Graph（0，Utilities） | Spaceback: Czyszczenie dysku（0，Utilities） |
| heic jpeg | 22 | Image Converter: Photo to PDF（59，Productivity） | Konwertuj Zdjęcia JPEG to PDF（9，Productivity） | HEIC to JPEG : image converter（14，Productivity） |

keywords 词 → 背书查询：`zmniejsz`→`zmniejsz zdjęcie`；`czyszczenie`→`czyszczenie pamięci`；`dysk`→`analiza dysku`；`analiza`→`analiza dysku`；`zdjęcie`→`zmniejsz zdjęcie`；`jpeg`→`heic jpeg`

### pt（pt/pt-PT）

name `Slim: Espaço & Compressão` · subtitle `Foto, vídeo e HEIC para JPG` · keywords `armazenamento,comprimir,imagem,reduzir,tamanho,limpar,analisar,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| comprimir foto | 22 | Compressão de Fotos（105，Photo & Video） | Compressor de fotos fácil（12，Photo & Video） | Compressor de vídeo e foto（16，Productivity） |
| comprimir vídeo | 24 | Comprimir vídeo - Encolher（243，Photo & Video） | Comprimir Vídeo: Reduzir MB（7，Photo & Video） | Compressor de Vídeo Fácil（47，Photo & Video） |
| reduzir tamanho foto | 24 | Reduzir o tamanho da foto -（0，Utilities） | Compressão de Fotos（105，Photo & Video） | Compressor de fotos fácil（12，Photo & Video） |
| heic para jpg | 24 | HEIC para JPG: Conversor（12，Photo & Video） | Conversor HEIC para JPG（1，Utilities） | Conversor HEIC para JPG/PNG（0，Productivity） |
| armazenamento | 22 | Cleanup - Limpeza de Fotos（11280，Utilities） | Google Drive – armazenamento（146109，Productivity） | Limpador de espaço（203，Utilities） |
| limpar fotos | 15 | Swipewipe: Limpar Fotos（434，Utilities） | Slidebox: Limpeza de Fotos（111，Photo & Video） | Cleanup - Limpeza de Fotos（11280，Utilities） |
| analisar armazenamento | 5 | Limpar Fotos & Comprimir Lote（0，Photo & Video） | Reclaimer（0，Utilities） | Felix Cronologia e Limpeza（0，Utilities） |
| reduzir imagem | 25 | Comprimir Fotos Vídeos Reduzir（1，Productivity） | Compressão de Fotos（105，Photo & Video） | Reduzir o tamanho da foto -（0，Utilities） |
| espaço de armazenamento | 24 | Cleanup - Limpeza de Fotos（11280，Utilities） | AI Cleaner: Limpeza de Celular（2985，Utilities） | Smart Cleaner ：Limpe o álbum（93，Utilities） |
| heic jpeg | 23 | Conversor de Foto para PDF（35，Productivity） | HEIC para JPG: Conversor（12，Photo & Video） | HEIC to JPEG : image converter（0，Productivity） |

keywords 词 → 背书查询：`armazenamento`→`armazenamento`；`comprimir`→`comprimir foto`；`imagem`→`reduzir imagem`；`reduzir`→`reduzir tamanho foto`；`tamanho`→`reduzir tamanho foto`；`limpar`→`limpar fotos`；`analisar`→`analisar armazenamento`；`jpeg`→`heic jpeg`

### ro（ro/ro-RO）

name `Slim: Spațiu & Comprimare` · subtitle `Foto, video și HEIC în JPG` · keywords `stocare,curățare,micșorare,dimensiune,imagine,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| comprimare foto | 25 | Comprimare Foto: Dimensiune（0，Utilities） | Comprimare Foto şi Video（0，Utilities） | Comprimare foto și video（0，Productivity） |
| comprimare video | 25 | Comprimare Video（0，Photo & Video） | Comprimare Video - Micșorare（0，Photo & Video） | Comprimare video: Compresor（0，Utilities） |
| micșorare dimensiune foto | 24 | Dimensiune Foto - Modificare（1，Photo & Video） | Comprimare Foto: Dimensiune（0，Utilities） | Compresie Video și Foto（0，Productivity） |
| heic în jpg | 24 | HEIC în JPG: Convertor foto（12，Photo & Video） | Convertor HEIC HEIC în JPG PDF（2，Productivity） | Convertor HEIC în JPG, PNG（1，Photo & Video） |
| stocare | 24 | Stocard - loyalty card wallet（13，Shopping） | SuperCards Carduri Fidelitate（1292，Shopping） | Stocard: Store Cards Wallet（6，Shopping） |
| curățare foto | 24 | Curățare Foto: Șterge Poze（0，Utilities） | Curățare Foto: Spațiu（0，Utilities） | Curățare Foto: Glisează（0，Utilities） |
| analiză stocare | 7 | Pill Monitor Pro（2，Medical） | TidyHero: Curățare Foto Clean（0，Utilities） | Klaro Retail（0，Business） |
| spațiu de stocare | 23 | Google Drive（84271，Productivity） | Creator de spațiu de stocare（0，Photo & Video） | Curățător de telefon（1，Utilities） |
| curățare stocare | 23 | AI Cleaner – Curățare Stocare（0，Utilities） | AI Cleaner - Curăță Stocarea（439，Utilities） | Cleanup AI: Curățare Stocare（1，Utilities） |
| micșorare imagine | 23 | Micșorare Poze și Imagini（0，Photo & Video） | Comprimare Poze şi Imagine（0，Photo & Video） | Compresare PDF: Micșorare（0，Utilities） |
| heic jpeg | 22 | Image Converter: Photo to PDF（20，Productivity） | HEIC în JPG: Convertor foto（12，Photo & Video） | HEIC to JPEG - Image Converter（1，Photo & Video） |

keywords 词 → 背书查询：`stocare`→`curățare stocare`；`curățare`→`curățare foto`；`micșorare`→`micșorare dimensiune foto`；`dimensiune`→`micșorare dimensiune foto`；`imagine`→`micșorare imagine`；`jpeg`→`heic jpeg`

### ru（ru/ru-RU）

name `Slim: Хранилище и сжатие` · subtitle `Фото, видео и HEIC в JPG` · keywords `анализ,сжать,изображение,уменьшить,размер,очистка,память,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| сжать фото | 20 | Compress Photos & Pictures（1201，Photo & Video） | сжать фото - МБ в КБ（14，Photo & Video） | Photo Compress - Уменьшайте（715，Photo & Video） |
| сжать видео | 23 | Сжатие видео - снижать размер（8522，Photo & Video） | Легкий Видео Компрессор（300，Photo & Video） | Сжать видео - Сжать фотографии（559，Productivity） |
| уменьшить размер фото | 24 | Сжать Фото: Сжатие（59，Photo & Video） | Размер Фотографии（1504，Photo & Video） | сжать фото - МБ в КБ（14，Photo & Video） |
| heic в jpg | 24 | HEIC в JPG: Конвертер в Фото（0，Productivity） | Конвертер HEIC в JPG, PNG（39，Photo & Video） | HEIC в JPG: Конвертер фото（0，Photo & Video） |
| память | 23 | NeuroNation - тренировка мозга（17245，Education） | Memoris - развитие памяти（331，Education） | BrainSpot Память Логикa Ребусы（6151，Health & Fitness） |
| очистка памяти | 23 | Cleanup: Очистка телефона（27449，Utilities） | Очистка памяти чистка телефона（5707，Utilities） | чистка памяти очистка телефона（44，Utilities） |
| анализ хранилища | 3 | Анализ и очистка памяти（0，Utilities） | TidyHero: очистка iPhone（0，Utilities） | Felix Хронология и Очистка（0，Utilities） |
| сжать изображение | 24 | Compress Photos & Pictures（1201，Photo & Video） | Размер Фотографии（1504，Photo & Video） | Простое сжатие фото（29，Photo & Video） |
| heic jpeg | 25 | Конвертер Фото в Формат ПДФ（765，Productivity） | JPEG - Конвертер изображений（136，Photo & Video） | HEIC to JPEG（0，Utilities） |

keywords 词 → 背书查询：`анализ`→`анализ хранилища`；`сжать`→`сжать фото`；`изображение`→`сжать изображение`；`уменьшить`→`уменьшить размер фото`；`размер`→`уменьшить размер фото`；`очистка`→`очистка памяти`；`память`→`очистка памяти`；`jpeg`→`heic jpeg`

### th（th/th-TH）

name `Slim: พื้นที่จัดเก็บและบีบอัด` · subtitle `รูป วิดีโอ และ HEIC เป็น JPG` · keywords `ย่อ,ขนาด,ล้าง,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| บีบอัดรูป | 25 | บีบอัดรูป: ลดขนาดรูป（2，Utilities） | บีบอัดรูป: ย่อขนาดไฟล์（0，Utilities） | บีบอัดรูป ลดขนาด MB เป็น KB（0，Photo & Video） |
| บีบอัดวิดีโอ | 25 | บีบอัดวิดีโอ - ลดขนาดวิดีโอ（3228，Photo & Video） | บีบอัดวิดีโอ - ย่อขนาดไฟล์（440，Photo & Video） | บีบอัดวิดีโอ - ย่อขนาดรูปภาพ（423，Productivity） |
| ย่อขนาดรูป | 24 | PhotoGrid - แก้ไขรูปภาพ（49694，Photo & Video） | Meitu เหมยตู AI แต่งรูป วิดีโอ（152184，Photo & Video） | บีบไฟล์รูป - ลดขนาดไฟล์ภาพ（34，Photo & Video） |
| heic เป็น jpg | 24 | ตัวแปลง HEIC เป็น JPG, PNG（11，Photo & Video） | โปรแกรมแปลง HEIC เป็น JPG JPEG（3，Productivity） | ตัวแปลง HEIC, HEIC เป็น JPG（0，Utilities） |
| พื้นที่จัดเก็บ | 23 | TeraBox: 1TB คลาวด์ & AI（11134，Productivity） | Dropbox: ไฟล์พื้นที่จัดเก็บ（20543，Productivity） | ทำความสะอาดพื้นที่（633，Utilities） |
| ล้างพื้นที่จัดเก็บ | 22 | CleanPro: ล้างพื้นที่จัดเก็บ（20，Utilities） | ตัวล้างลึก: ล้างพื้นที่จัดเก็บ（4，Productivity） | PhoneSafe-ล้างพื้นที่จัดเก็บ（1，Utilities） |
| วิเคราะห์พื้นที่ | 3 | Reclaimer（0，Utilities） | PriceLocus: App Price Localize（0，Developer Tools） | Felix ไทม์ไลน์และล้างเครื่อง（0，Utilities） |
| heic jpeg | 25 | แปลงรูปภาพ JPG เป็นไฟล์ PDF（55，Productivity） | JPEG-PNG Image file converter（2469，Photo & Video） | แปลงรูปภาพ - JPG PNG HEIC（195，Photo & Video） |

keywords 词 → 背书查询：`ย่อ`→`ย่อขนาดรูป`；`ขนาด`→`ย่อขนาดรูป`；`ล้าง`→`ล้างพื้นที่จัดเก็บ`；`jpeg`→`heic jpeg`

### tr（tr/tr-TR）

name `Slim: Depolama & Sıkıştır` · subtitle `Fotoğraf, video ve HEIC → JPG` · keywords `analiz,resim,küçült,boyut,temizle,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| fotoğraf sıkıştır | 24 | Fotoğraf Sıkıştır - Shrink Pic（0，Photo & Video） | Compressly: Fotoğraf Sıkıştır（1，Photo & Video） | Fotoğraf Sıkıştır: Küçült（0，Utilities） |
| video sıkıştır | 25 | video sıkıştırıcı - sıkıştırma（368，Photo & Video） | Video Compressor - Reduce size（397，Photo & Video） | Video Sıkıştır: Boyut Küçült（0，Photo & Video） |
| fotoğraf küçült | 25 | Rookie Cam Fotoğraf Düzenleme（10552，Photo & Video） | Fotoğraf Küçült: KB Ayarla（0，Photo & Video） | PICSPLAY 2 Fotoğraf Düzenleme（3652，Photo & Video） |
| heic jpg | 25 | HEIC ve PDF'den JPG'ye Çevir（0，Photo & Video） | HEICJPG - HEIC'i JPG'ye Çevir（0，Photo & Video） | Image Converter: HEIC-JPG-PNG（0，Photo & Video） |
| depolama alanı | 22 | lifebox: Depolama & Yedekleme（170677，Productivity） | Google Drive – depolama（347596，Productivity） | Google Fotoğraflar（90000，Photo & Video） |
| depolama temizle | 24 | Picnic: Depolama Temizle（85，Photo & Video） | Cleaner Kit - Temiz Telefon（7029，Utilities） | Photo Sorter: Depolama Temizle（0，Photo & Video） |
| depolama analizi | 8 | Smart Cleaner: Cihaz Analizi（0，Utilities） | Cihaz Karnesi（0，Utilities） | Cihaz Doktoru Batarya Testi（2，Utilities） |
| resim sıkıştır | 25 | Resim sıkıştırma - CompressKIT（0，Graphics & Design） | Foto Sıkıştır: Resim Boyutu（1，Utilities） | Resim Sıkıştırıcı（2，Photo & Video） |
| boyut küçült | 25 | Video Sıkıştırma: Boyut Küçült（42，Photo & Video） | Video Sıkıştır: Boyut Küçült（0，Photo & Video） | PDF Compressor: Boyut Küçült（0，Utilities） |
| heic jpeg | 25 | Fotoğraftan PDF ye Dönüştürücü（40，Productivity） | HEIC to JPEG - Image Converter（13，Photo & Video） | HEIC to JPEG : image converter（7，Productivity） |

keywords 词 → 背书查询：`analiz`→`depolama analizi`；`resim`→`resim sıkıştır`；`küçült`→`fotoğraf küçült`；`boyut`→`boyut küçült`；`temizle`→`depolama temizle`；`jpeg`→`heic jpeg`

### uk（ua/uk-UA）

name `Slim: Сховище та стиск` · subtitle `Фото, відео та HEIC у JPG` · keywords `аналіз,стиснути,зображення,зменшити,розмір,очистити,памʼять,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| стиснути фото | 25 | Стиснути Фото та Відео（0，Utilities） | Стиснути фото - MB в KB（0，Photo & Video） | Розмір Фото（261，Photo & Video） |
| стиснути відео | 25 | Стиснути відео - Компресор（832，Photo & Video） | Video Compressor: Стиснення（12，Photo & Video） | Стиснути Фото та Відео（0，Utilities） |
| зменшити розмір фото | 23 | стиснення зображень - МБ до КБ（4，Photo & Video） | Компресор фото（113，Photo & Video） | Компресор відео та фото（78，Productivity） |
| heic в jpg | 24 | Конвертер Фото: JPG, GIF, HEIC（0，Photo & Video） | HEIC в JPG: Конвертер в Фото（0，Productivity） | Конвертер HEIC у JPG, PNG（7，Photo & Video） |
| памʼять | 24 | Хвилина памʼяті (мовчання)（29，Utilities） | Kalpa: ШІ-памʼять і диктофон（1，Productivity） | AI-очищувач: Очищення телефона（4276，Utilities） |
| очистити памʼять | 25 | AI-очищувач: Очищення телефона（4276，Utilities） | Розумний Очищувач - Майстер（2747，Productivity） | AI Cleaner: Очистити Сховище（2986，Utilities） |
| аналіз сховища | 2 | PixelSpace: Фототека（1，Photo & Video） | Felix Хронологія та Очищення（0，Utilities） | — |
| стиснути зображення | 24 | Стиснути зображення（2，Graphics & Design） | Стиснути зображення: фотографі（0，Productivity） | Стиснути відео - Компресор（832，Photo & Video） |
| heic jpeg | 25 | Конвертер Фото в Формат PDF（128，Productivity） | HEIC to JPEG（0，Utilities） | HEIC у JPG: Конвертер фото（6，Photo & Video） |

keywords 词 → 背书查询：`аналіз`→`аналіз сховища`；`стиснути`→`стиснути фото`；`зображення`→`стиснути зображення`；`зменшити`→`зменшити розмір фото`；`розмір`→`зменшити розмір фото`；`очистити`→`очистити памʼять`；`памʼять`→`очистити памʼять`；`jpeg`→`heic jpeg`

### vi（vn/vi-VN）

name `Slim: Dung lượng & Nén` · subtitle `Ảnh, video & HEIC sang JPG` · keywords `bộ nhớ,thu nhỏ,kích thước,dọn dẹp,jpeg`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| nén ảnh | 24 | Nén Video ảnh - giảm kích cỡ（542，Productivity） | Nén Ảnh（4，Photo & Video） | Compress Photos & Pictures（1539，Photo & Video） |
| nén video | 22 | Máy nén video - giảm kích cỡ（4478，Photo & Video） | Dễ dàng nén video（677，Photo & Video） | Unzip - nén và giải nén（31654，Productivity） |
| thu nhỏ ảnh | 24 | Kích cỡ Hình ảnh（781，Photo & Video） | Thu nhỏ ảnh, nén ảnh（0，Photo & Video） | Tạo hình thu nhỏ cho Youtube（1056，Photo & Video） |
| heic sang jpg | 24 | Bộ Chuyển đổi HEIC sang JPG（0，Productivity） | Chuyển đổi ảnh HEIC sang JPG（12，Photo & Video） | Chuyển đổi HEIC sang JPG（11，Photo & Video） |
| dung lượng | 22 | TeraBox: 1TB Cloud & AI Space（22847，Productivity） | Cleanup: Dọn Dẹp Bộ Nhớ（72991，Utilities） | LiteSize: Dọn Dẹp Dung Lượng（2，Utilities） |
| dọn dẹp ảnh | 22 | Cleanup: Dọn Dẹp Bộ Nhớ（72991，Utilities） | Cleaner Kit - Dọn rác（23620，Utilities） | Hyper Cleaner: Dọn dẹp ảnh（2340，Utilities） |
| phân tích dung lượng | 21 | Đo Đất - Measure Map（21745，Utilities） | Thước Đo - Đo Chiều Dài và Cao（961，Utilities） | ProxyPin - Bắt gói tin HTTP(S)（282，Developer Tools） |
| kiểm tra dung lượng | 25 | Vui - Chạm là có lương（3470，Finance） | Battery Life: thời lượng pin（97775，Utilities） | VayÊm: Kiểm Tra Hồ Sơ Vay（3，Finance） |
| dọn dẹp dung lượng | 24 | Cleanup: Dọn Dẹp Bộ Nhớ（72991，Utilities） | Dọn dẹp dung lượng điện thoại（2861，Utilities） | Dọn Rác Cho Phone App Quét Rác（500，Utilities） |
| kích thước ảnh | 25 | Kích cỡ Hình ảnh（781，Photo & Video） | Thay đổi kích thước ảnh（76，Photo & Video） | Kích Thước Ảnh - Thay Đổi（5，Photo & Video） |
| dọn dẹp bộ nhớ | 21 | Cleanup: Dọn Dẹp Bộ Nhớ（72991，Utilities） | Dọn dẹp dung lượng điện thoại（2861，Utilities） | Smart Cleaner: Dọn dẹp bộ nhớ（7414，Productivity） |
| heic jpeg | 25 | HEIC, JPEG, PNG Image Convert（0，Utilities） | Image Converter: Photo to PDF（58，Productivity） | Image Converter & HEIC to JPEG（1，Utilities） |

keywords 词 → 背书查询：`bộ nhớ`→`dọn dẹp bộ nhớ`；`thu nhỏ`→`thu nhỏ ảnh`；`kích thước`→`kích thước ảnh`；`dọn dẹp`→`dọn dẹp dung lượng`；`jpeg`→`heic jpeg`

### zh-Hans（cn/zh_cn）

name `Slim - 照片视频压缩HEIC转JPG` · subtitle `相册存储空间·手机存储清理` · keywords `图片压缩,缩小照片,缩小图片,图片缩小,heic转换,相册清理,照片压缩`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| heic转jpg | 25 | HEIC 转 JPG, PNG 转换器（12，Photo & Video） | HEIC转JPG/PNG – HEICase（4，Utilities） | 图片格式转换-png,heic,jpg转换照片压缩软件（6429，Utilities） |
| 照片压缩 | 22 | 图片压缩-照片压缩软件（17763，Utilities） | 照片压缩 - 缩小图片（12266，Photo & Video） | 照片压缩-图片视频压缩专业版（6，Lifestyle） |
| 视频压缩 | 22 | 视频压缩 - 批量视频照片文件压缩（41462，Productivity） | 视频压缩软件（14595，Photo & Video） | 视频压缩 - 影音压缩大师,文件瘦身软件（4641，Photo & Video） |
| 图片压缩 | 21 | 图片压缩-照片压缩软件（17763，Utilities） | 图片压缩-调整照片大小尺寸（1578，Utilities） | 图片压缩-快速缩小电子证照尺寸（6400，Graphics & Design） |
| 缩小照片 | 24 | 照片压缩 - 缩小图片（12266，Photo & Video） | 图片压缩-快速缩小电子证照尺寸（6400，Graphics & Design） | 图片尺寸调整与照片缩小（364，Photo & Video） |
| 手机存储 | 23 | ImgClean：相册清理与照片瘦身（53，Utilities） | Cleanup：手机存储空间清理工具（5760，Utilities） | 清理大师 - 手机管家相册清理助手&智能储存空间清理（237752，Utilities） |
| 相册清理 | 22 | 减法相册 - 整理相册&清理图片视频（7528，Photo & Video） | Slidebox: 照片清理助手（51935，Photo & Video） | 清理大师 - 手机管家相册清理助手&智能储存空间清理（237752，Utilities） |
| 存储空间 | 20 | Microsoft OneDrive（52837，Productivity） | 一刻相册-百度网盘出品（57849，Productivity） | 手机清理:清理助手（181579，Reference） |
| 缩小图片 | 25 | 照片压缩 - 缩小图片（12266，Photo & Video） | 图片压缩-快速缩小电子证照尺寸（6400，Graphics & Design） | 图片尺寸调整与照片缩小（364，Photo & Video） |
| 图片缩小 | 24 | 图片压缩-照片压缩软件（17763，Utilities） | 照片压缩 - 缩小图片（12266，Photo & Video） | 图片压缩-图片大小调整修改图片尺寸软件（1495，Lifestyle） |
| heic转换 | 25 | 图片格式转换-png,heic,jpg转换照片压缩软件（6429，Utilities） | 照片格式转换-照片视频格式转换压缩器（2027，Graphics & Design） | 立即转换为JPG,HEIC,PNG:HEIF,JPEG也可以（960，Productivity） |
| 压缩器 | 25 | 解压专家 - DZIP ZIP RAR 7Z 快速解压和压缩（798425，Productivity） | 图片压缩-照片压缩软件（17763，Utilities） | 解压缩 - zip,rar,7zip,tar压缩包打开,解压（8507，Productivity） |

keywords 词 → 背书查询：`图片压缩`→`图片压缩`；`缩小照片`→`缩小照片`；`缩小图片`→`缩小图片`；`图片缩小`→`图片缩小`；`heic转换`→`heic转换`；`相册清理`→`相册清理`；`照片压缩`→`照片压缩`

### zh-Hant（tw/zh_tw）

name `Slim - 照片影片壓縮HEIC轉JPG` · subtitle `相簿儲存空間·手機儲存清理` · keywords `圖片壓縮,縮小照片,縮小圖片,heic轉換,相簿清理,照片壓縮`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| heic轉jpg | 24 | HEIC 轉 JPG, PNG 轉換器（19，Photo & Video） | 圖片壓縮・照片轉檔・格式轉換 - HEIC轉JPG（8，Photo & Video） | 圖片轉換器：照片壓縮HEIC轉JPG（2，Graphics & Design） |
| 照片壓縮 | 21 | 圖片壓縮-快速縮小電子證照尺寸（1510，Graphics & Design） | 圖片壓縮-照片壓縮程式（123，Utilities） | 簡單照片壓縮 - 圖片轉檔、縮小與容量瘦身（100，Photo & Video） |
| 影片壓縮 | 24 | 影片壓縮器 - 壓縮視頻瘦身,相冊存儲空間文件清理（2414，Photo & Video） | 簡單影片壓縮 - 可大量調整視訊大小與格式轉換（505，Photo & Video） | 影片壓縮 - 調整影片大小（0，Photo & Video） |
| 圖片壓縮 | 24 | 圖片壓縮-快速縮小電子證照尺寸（1510，Graphics & Design） | 圖片壓縮-照片壓縮程式（123，Utilities） | 圖片格式轉換器-影像文檔處理軟體（1697，Productivity） |
| 縮小照片 | 25 | InstaSize AI圖片編輯照片拼圖修圖軟件圖片處理（14432，Photo & Video） | 圖片壓縮-快速縮小電子證照尺寸（1510，Graphics & Design） | 圖片大小（298，Photo & Video） |
| 手機儲存 | 21 | 手機儲存空間清理優化管理助手專業版工具包（9，Photo & Video） | 百度網盤（3394，Productivity） | CleanSnap - 清理手機儲存空間（123，Utilities） |
| 相簿清理 | 25 | 相簿清理·照片整理 - Poca（15，Photo & Video） | Slidebox: 照片清理工具（2968，Photo & Video） | AI CleanKit：智慧清理（0，Utilities） |
| 儲存空間 | 24 | Clever Cleaner: 手機清理助手（2152，Productivity） | Google 相簿：雲端儲存空間（126088，Photo & Video） | 清理大師 - 手機儲存清理（0，Utilities） |
| 縮小圖片 | 25 | 圖片壓縮-快速縮小電子證照尺寸（1510，Graphics & Design） | 照片影片壓縮 圖片縮小檔案瘦身 釋放儲存空間容量清理批次（8，Productivity） | 簡單照片壓縮 - 圖片轉檔、縮小與容量瘦身（100，Photo & Video） |
| heic轉換 | 25 | JPG/PNG 轉換器（50，Photo & Video） | 圖像格式轉換器 - JPG PNG HEIC（101，Photo & Video） | 圖片格式轉換-轉png jpg轉檔器圖片壓縮（5，Utilities） |
| 壓縮器 | 25 | 影片壓縮器 - 壓縮視頻瘦身,相冊存儲空間文件清理（2414，Photo & Video） | 視頻轉換器和壓縮器 MP4, MOV, MKV, 3GP（72，Photo & Video） | 照片壓縮器 - 壓縮圖片（81，Photo & Video） |

keywords 词 → 背书查询：`圖片壓縮`→`圖片壓縮`；`縮小照片`→`縮小照片`；`縮小圖片`→`縮小圖片`；`heic轉換`→`heic轉換`；`相簿清理`→`相簿清理`；`照片壓縮`→`照片壓縮`

### zh-HK（hk/zh_hk）

name `Slim - 相片影片壓縮HEIC轉JPG` · subtitle `相簿儲存空間·手機儲存清理` · keywords `圖片壓縮,縮小相片,縮小圖片,相片壓縮,相簿清理,heic轉換`

| 实测查询 | n | Top1（评分人数，品类） | Top2 | Top3 |
|---|---|---|---|---|
| heic轉jpg | 25 | HEIC 轉 JPG, PNG 轉換器（10，Photo & Video） | 圖片壓縮・照片轉檔・格式轉換 - HEIC轉JPG（12，Photo & Video） | 照片壓縮・影片壓縮・HEIC轉JPG（0，Utilities） |
| 相片壓縮 | 24 | 压缩专家 - 文件压缩、照片图片视频压缩格式转换工具（140，Utilities） | 圖片壓縮-照片壓縮程式（21，Utilities） | Google 相簿：雲端儲存空間（14551，Photo & Video） |
| 影片壓縮 | 21 | 簡單影片壓縮 - 可大量調整視訊大小與格式轉換（185，Photo & Video） | 影片壓縮器 - 壓縮視頻瘦身,相冊存儲空間文件清理（767，Photo & Video） | 影片壓縮 – 縮小影片檔案（0，Photo & Video） |
| 圖片壓縮 | 24 | 圖片壓縮-快速縮小電子證照尺寸（342，Graphics & Design） | 圖片壓縮-照片壓縮程式（21，Utilities） | 图片压缩-调整照片大小尺寸（21，Utilities） |
| 縮小相片 | 24 | 簡單照片壓縮 - 圖片轉檔、縮小與容量瘦身（95，Photo & Video） | 影片壓縮器 - HEVCut（17，Photo & Video） | Clever Cleaner: 手機清理助手（973，Productivity） |
| 手機儲存 | 24 | Tidyfoto: 手機儲存空間一鍵清理大師&AI相簿管理（6，Productivity） | CleanSnap - 清理手機儲存空間（3，Utilities） | 手機儲存空間清理大師 - Clearo（15，Utilities） |
| 相簿清理 | 25 | Slidebox: 照片清理工具（1086，Photo & Video） | Speedy Clean：AI相簿清理（6，Utilities） | Phone Cleaner - 手機助手&手機清理相簿管家（100，Utilities） |
| 儲存空間 | 23 | CleanX：智慧清理儲存空間（73，Utilities） | Google 相簿：雲端儲存空間（14551，Photo & Video） | MEGA：加密雲端儲存（2127，Productivity） |
| 縮小圖片 | 25 | 簡單照片壓縮 - 圖片轉檔、縮小與容量瘦身（95，Photo & Video） | 圖片壓縮-快速縮小電子證照尺寸（342，Graphics & Design） | 照片影片壓縮 圖片縮小檔案瘦身 釋放儲存空間容量清理批次（4，Productivity） |
| heic轉換 | 24 | 圖像格式轉換器 - JPG PNG HEIC（46，Photo & Video） | JPG/PNG 轉換器（33，Photo & Video） | 圖片格式轉換-轉png jpg轉檔器圖片壓縮（6，Utilities） |
| 壓縮器 | 25 | 視頻轉換器和壓縮器 MP4, MOV, MKV, 3GP（48，Photo & Video） | 影片壓縮器 - HEVCut（17，Photo & Video） | 影片壓縮器 - 壓縮視頻瘦身,相冊存儲空間文件清理（767，Photo & Video） |

keywords 词 → 背书查询：`圖片壓縮`→`圖片壓縮`；`縮小相片`→`縮小相片`；`縮小圖片`→`縮小圖片`；`相片壓縮`→`相片壓縮`；`相簿清理`→`相簿清理`；`heic轉換`→`heic轉換`

---

## 6. 复现命令与文件

```bash
# 1) 词位快照（串行、经 apple_gate；zh-Hans 必须 zh_cn）
python3 ~/.agents/skills/aso-tools/scripts/aso_tools.py \
  appstore-keyword-tracker snapshot --terms-file terms/<loc>.txt \
  --country <storefront> --lang <lang> --limit 25 --output snapshots/<loc>.json \
  --gate-client slim_664_aso --gate-task 664-<loc>

# 2) 定稿校验：校验器在 slim_ios 仓库（PR #2），JSON 在本仓库，单仓库 checkout 跑不通
cd /Users/ww/orca/workspaces/slim_ios/ww-slim-659-launch-prep
python3 docs/tools/check-store-listing.py \
  --json /Users/ww/code/app-support/slim/docs/store-listing-1.0-final.json
# → errors: 0
```

文件：  
- `slim/docs/store-listing-1.0-final.json`：25 locale + Base 五字段定稿（name/subtitle/keywords 已替换，其余沿用 659 初稿）  
- `slim/docs/aso-1.0-evidence-20261225.json`：261 条实测查询（term / n / Top1–3 名称+评分人数+品类；唯一词 260，nl `opslagruimte` 重复 1 次）  
- `slim/docs/aso-1.0-metadata-20261225.md`：本文件  
- 原始快照（本机临时）：`~/code/slim-aso-work/snapshots{2,3,4,5}/<loc>.json`（含完整 Top25 结果；如需入库再拷）  
