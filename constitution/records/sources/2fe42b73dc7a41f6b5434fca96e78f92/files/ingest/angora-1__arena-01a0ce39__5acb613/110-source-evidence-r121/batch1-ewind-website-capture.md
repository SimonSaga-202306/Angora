# r121 Batch 1 · Ewind 官网改版与产品/固件/案例抓取记录（2026-12-14）

> 记录说明：本文件保存 r121 Batch 1 对 `www.ewindnet.com` 与 `ewind.cloud` 的全部 `fetch_page` 工具可见摘要与实测参数；未抓取任何非公开页面，未保存原始 HTML 字节。

## 1. 站点结构、产品数与技术重构

| 请求 ID | 目标 URL | 状态 | 核心可见内容与时间戳 |
|---|---|---|---|
| `R121-B1-01` | `https://www.ewindnet.com/sitemap_index.xml` | success | 含 `post-sitemap.xml`、`page-sitemap.xml`、`exhibition-sitemap.xml`、`product-sitemap.xml`、`product_cat-sitemap.xml` 等；改版后大量节点 `lastmod` 集中在 `2026-11-26` 至 `2026-12-13` |
| `R121-B1-02` | `https://www.ewindnet.com/product-sitemap.xml` (chunks 0, 1, 2 of 29) | success | 扩至 29 个分块；含新上架 `ew-s6830m6tf-ap`、`ew-s6900-*`、`ew-s3914f2x`、`ew-s3928f4x`、`ew-s3952f4x`、`ew-s5914f2x`、`ew-pis6812m-8ge-bt` 等 |
| `R121-B1-03` | `https://www.ewindnet.com/post-sitemap.xml` (chunk 0/7) | success | 文章扩至 147 篇（旧为 125 篇），最新至 `2026-12-11` |
| `R121-B1-04` | `https://www.ewindnet.com/page-sitemap.xml` (chunks 1, 2/3) | success | 含 `/ewind-history/`、`/our-certificates/`、`/tools/`、`/warranty-policy/`、`/our-partner/`、`/oem-odm/`、`/about/`、`/contact/` |
| `R121-B1-05` | `https://www.ewindnet.com/product_cat-sitemap.xml` (chunks 0, 1/2) | success | 5 大主类目重构，含 `tsn-switches`、`di-do-switches`、`100g-switches`、`25g-switches`、`2-5g-industrial-switches` |
| `R121-B1-06` | `https://www.ewindnet.com/exhibition-sitemap.xml` | success | 保留原有展会条目，无 2026-12 新增展会 |
| `R121-B1-07` | `https://www.ewindnet.com/wp-json/wp/v2/posts?orderby=modified&order=desc&per_page=100&_fields=id,date,modified,slug` (chunk 0/2) | success | 返回最新文章发布与修改时间，含 `how-to-choose-an-industrial-poe-switch-for-outdoor-ip-cameras`（2026-12-07）与 `powering-high-performance-networks-with-ewind-l3-100g-core-switches`（2026-12-11） |
| `R121-B1-08` | `https://www.ewindnet.com/wp-json/wp/v2/product`（两参数组合） | failed | WP REST 产品端点禁用/不可公开访问 |
| `R121-B1-09` | `https://www.ewindnet.com/wp-json/wp/v2/posts/9908` | failed | `Failed to fetch page` |
| `R121-B1-10` | `https://{tr,ru,es}.ewindnet.com/`（3 个子域） | failed | GTranslate 多语言子域在改版后全部不可达 |

## 2. 首页与家族目录计数（361 SKU）

- `https://www.ewindnet.com/`（chunks 0–1/2）：全新 Astro（`/_astro/`）前端架构，宣传核心数据及 5 大家族入口。
- `https://www.ewindnet.com/product/`：全站总产品数 **`361`** 个。
- `https://www.ewindnet.com/product/enterprise-isp-switches/`：**`158` Products**（含 `EW-ES2006CFSH-AP`、`EW-ES2006CF-AP`、`EW-S1806CF-AP`、`EW-EPIS3906FGSH-4GE`、`EW-ES3006FGSH-AP` 等）。
- `https://www.ewindnet.com/product/core-data-center-switches/`：**`63` Products**（含 `25g-switches`、`100g-switches`、10G/Access & Aggregation）。
- `https://www.ewindnet.com/product/industrial-ethernet-switches/`：**`89` Products**（含 `2-5g-industrial-switches`、`EW-PIS3606M-4GE-BT` 等，类目导航含空占位 `TSN Switches`、`DI/DO Switches`）。

## 3. 2026-12 重点新品规格摘录

1. **`EW-S6830M6TF-AP`**（`/product/ew-s6830m6tf-ap/`, chunks 0–1/2）：
   - 端口：24×2.5G RJ45 PoE（1–8 口 90W 802.3bt，9–24 口 30W 802.3af/at）+ 6×10G SFP+ + 1×Console
   - 性能/电源：168Gbps 交换容量，内置 800W 电源
   - 协议：L3+ 动态路由（RIP/OSPF/BGP/VRRP/PIM）、只读 Modbus TCP、PoE Watchdog/PD 检测、−20~+55°C、3 年质保
2. **`EW-S6900` 100G/25G L3+ 核心家族**（`/product/ew-s6900-32c/`, `/ew-s6900-48y8c/`, `/ew-s6900-48s4c/`, `/ew-s6900-24t24s6c/`）：
   - `EW-S6900-32C`：32×100G QSFP28（6.4Tbps）
   - `EW-S6900-48Y8C`（及 `-S`）：48×25G SFP28 + 8×100G QSFP28（4Tbps）
   - `EW-S6900-24T24S6C`：24×10G RJ45 + 24×10G SFP+ + 6×100G QSFP28（2.16Tbps）
   - `EW-S6900-48S4C` / `24S4C`：48/24×10G SFP+ + 4×100G QSFP28
   - 共性软件栈：MPLS L2VPN/L3VPN、VPLS、VXLAN/EVPN、MLAG、8 台堆叠、ISSU、RoCEv2（PFC/ECN）、NETCONF/OpenFlow/gRPC/Telemetry
3. **`EW-S3952F4X` / `EW-S3914F2X` / `EW-S5914F2X`**：2026-12-05 上传照片与数据表的高密度光口 L2+/L3+ 机型。
4. **`EW-ES2028CFSH-AP`**（`/product/ewind-24fe-poe2ge2gf-cloud-managed-ai-poe-switch-1/`）：24×10/100M PoE（21–24 口 90W bt，总 300W）+ 2×GE RJ45 + 2×SFP，支持 `Ewind Cloud` 与 ONVIF 拓扑发现，IP30 −20~+55°C。
5. **`EW-S53928QM` 历史纠错**（`/product/2410gf-4100g-sfp-ports-l3-managed-fiber-sfp-switch-1/`）：实测 **`24 × 1G/10G SFP+ + 4 × 40G/100G QSFP28`**，纠正 `113` §11 的 `28×10G` 笔误。

## 4. 官网云平台、固件、证书、历史与土耳其案例

- `/tools/` 与 `https://ewind.cloud/#/login`：云平台登录页面在线；公开提供 3 份 V6.1 固件（`ew-pis3806m-4ge-v6.1.dat`、`ew-s3936gm-ap-v6.1.dat`、`s5928gm-ap-v6.1.bix`）及 SHA-256 校验值。
- `/our-certificates/`：列 12 份证书，含 **2026 版 ISO 9001、2026 EMC、2026 IEC 62368、2025 UKCA、ECE R10**、高新技术企业及 4 项软件著作权。
- `/ewind-history/` & `/about/` & `/oem-odm/` & `/warranty-policy/` & `/our-partner/` & `/contact/`：2022 年扩厂 3,000 m²，2024 年推 Ewind Cloud，2026 年发力 L2+/L3/L3+ 10G/100G；1–3 年保修政策。
- `/ewind-successful-case-in-malatya-turkiye/`（`2025-08-22`）：全文确认 Malatya İlkokul 校园项目与土耳其合作方 **`Thales`** 联合实施，使用工业 PoE 交换机与光纤网关。
- `/news/`、`how-to-choose-an-industrial-poe-switch-for-outdoor-ip-cameras/`（2026-12-07）、`powering-high-performance-networks-with-ewind-l3-100g-core-switches/`（2026-12-11）：147 篇新闻更新至 12 月中旬。
