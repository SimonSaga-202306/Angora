# r121 Batch 3 · Angora Networks 与历史疑点核验捕获记录（2026-12-14）

> 记录说明：本文件保存 r121 Batch 3 对 Angora Networks、土耳其/英国官方公开路径以及历史未决疑点（`angorateknoloji.com`、EGM `Duyurular` 日期）的全部抓取与检索结果。严格遵守红线：**零下载 Angora 官网产品 PDF**。

## 1. EPDK & ELDER 2026《Enerjim Sensin》20 强突破 + İMMİB/TET 名册

| 主题 | 来源 URL | 核心事实摘录 |
|---|---|---|
| **EPDK & ELDER《Enerjim Sensin》决赛 20 强** | `https://www.enerjimagazin.com/haber-epdk-ve-elder-in-enerjim-sensin-programinda-finalistler-aciklandi-12770.html`、`https://www.ekonomim.com/ekonomi/enerji-ihtiyaclarina-iyi-cozum-getiren-3-proje-odullendirildi-haberi-927872`、`https://www.enerjigunlugu.net/enerjim-sensinde-218-projenin-ilk-3-belirlendi-70378h.htm` | 2026 年 10 月由 EPDK、ELDER、İTÜ ARI Teknokent / İTÜ Çekirdek 主办；从 218 个项目中选出 20 强于 `2026-10-26..28` 在安卡拉决赛舞台及 3 天展台展示。**Angora Networks** 入围 20 强，主题为 **「Kritik ağları siber saldırılara karşı koruyan yerli çözüm」**；最终前 3 名为 E-Optix（100 万 TL）、Reaktif İnovasyon（75 万 TL）、Weyra Enerji（50 万 TL），Angora 未进前 3。 |
| **İMMİB / TET 电气电子出口商协会名册** | `https://tet.org.tr/upload/EEIB_GK_KATILMAYA_HAIZ_FIRMALAR.pdf`（搜索片段） | 第 **`274`** 行：`0690520220 \| ANGORA NETWORKS BILISIM TEKNOLOJI TICARET SANAYI A.S \| SERHAT MAH. 1147. CAD. NO:14/12 PK:06374 YENİMAHALLE - ANKARA \| +90(312)241 77 47 \| BORÇ DURUMU: VAR \| İMALATÇI/TEDARİKÇİ: HAYIR`。 |

## 2. Angora 官网、贸易公报网、英国法人与 ATO 商会状态（2026-12-14）

| 目标 URL | 状态 | 核心实测结果 |
|---|---|---|
| `https://www.angoranetworks.com/wp-json/wp/v2/pages?per_page=100&_fields=id,date,modified,slug` | success | 25 个页面，最新条目仍为 `2026-04-03` `verge-network-switch-serisi`（零新增）。 |
| `https://www.angoranetworks.com/wp-json/wp/v2/posts?per_page=100&_fields=id,date,modified,slug` | success | 10 篇文章，最新发布日 `2023-12-06`，全量 `modified` 仍停在 `2026-06-15`（零新增）。 |
| `https://www.angoranetworks.com/sitemap_index.xml`、`/about/`、`/is-ortaklari/` | success | `/is-ortaklari/` 仍列 4 家伙伴（A Bilişim、Arelcon、Asır Digital、Fi Teknoloji）。 |
| `https://support.angoranetworks.com/` | failed | `Failed to fetch page`。 |
| `https://www.ticaretsicil.gov.tr/`、`/view/hizlierisim/unvansorgulama.php`、`/view/hizlierisim/ilangoruntuleme.php` | success（跳转登录） | 仍挂 `01.12.2026` 强制 e-Devlet/e-imza 公告；`Yeni Üye Kayıt` 已关闭；匿名查询页均强制跳转 `girisyap.php`。 |
| `https://find-and-update.company-information.service.gov.uk/company/14770313` & `/filing-history` | success | `CONNEXITE LTD`（`Active`），最新申报仍为 `10 Apr 2026`（`PSC04`/`CH01`/`AD01`：Mehmet Taylan Esen 迁址至 Lonsto House 276 Chase Road）；截至 `2026-03-31` 财报截止 `2026-12-31` 未提交；确认声明截止 `2027-01-10`。 |
| `https://www.atonet.org.tr/KomiteListe?komiteKodu=8&sayfa=2`、`https://www.atonet.org.tr/meslek-komitesi/8-bilisim-teknolojileri-meslek-komitesi/`、`/uye-listesi/`、`.../uye-listesi/?ara=ANGORA` | success | 旧链接跳转新版 `/meslek-komiteleri/`；新名册页总计 **`6.760` 名会员**，前端每页仅显前 20 条，`?ara=ANGORA` 参数未生效，页内带 `?indir=1` 下载入口。 |
| `https://www.tgsk.org.tr/uyelerimiz/` | failed | `Failed to fetch page`。 |

## 3. 历史疑点正式排雷（100% 一手实证）

1. **`angorateknoloji.com` 归属核查（排除 `152` §5.6 假说）**：
   - `https://www.angorateknoloji.com/`、`https://www.angorateknoloji.com/en/about`、`https://www.angorateknoloji.com/en/contact`：域名与 `angoratech.com` 均属 **`ANGORA Teknoloji Çözümleri San. ve Tic. Ltd. Şti.`**（Kocaeli Üniversitesi Teknopark C-2A, Yeniköy, Başiskele / Kocaeli，+90 850 305 41 21，`info@angoratech.com`），主营电子价签（ESL）与 IoT 硬件。
   - `https://kouteknopark.com/firma-detay?id=50` 及 `https://akillisehirekosistem.csb.gov.tr/ActorBank/Detail?mId=360030003300`（搜索命中）：双重确认其为 Kocaeli 科技园独立主体，与安卡拉 `Angora Networks A.Ş.` 无关。
   - `https://web.archive.org/cdx/search/cdx?url=angorateknoloji.com/*&output=json&limit=50`：`Failed to fetch page`（已通过活站及两家官方名录完成排除，无需 Wayback）。
2. **EGM `Duyurular` `2026-12-11` 异常日期核查（排除 `154` §4.3 误读）**：
   - `https://www.egm.gov.tr/bilgiteknolojilerivehaberlesme/duyurular` & `https://www.egm.gov.tr/bilgiteknolojilerivehaberlesme/yeni-gorev-arkadasimiz-zafer-3700`：列表卡片仅打印 **`11 Ara`**（无年份），标题 `Yeni Görev Arkadaşımız "ZAFER 3700"`；详情页亦无年份。
   - `https://www.defenceturk.net/turk-polisinin-yeni-gorev-arkadasi-zafer-3700-kullanimda`（`2021-01-05`）及 ASELSAN *a-bülten* 第 31 期（`Ocak 2021`）检索证实：ZAFER 3700 为 2020 年 12 月 / 2021 年 1 月新闻，EGM 实为 **`2020-12-11`** 发布，前作系因无年份 `11 Ara` 误读成 `2026-12-11`。
