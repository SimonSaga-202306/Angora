# r121 研究与复爬计划（请求执行前预立）

- **制定时间（系统墙钟）**：`2026-12-14 09:24 UTC` / `2026-12-14 17:24 +08:00`（已核 `time.is` 北京参考 `2026-12-14 17:21:56 +08:00` = `09:21:56 UTC`）
- **延续规则**：严格执行 `constitution/rules/01`–`06`、`policies/preexisting-boundaries.md`、所有既有 PASS（不下载 Angora 官网产品 PDF 数据表、不解压 `INFO.rar`、不联系任何客户、不登录或绕过验证码、不读取或公开 Google Drive / 已关闭的 Gmail 用户账户数据）。
- **前置复盘已发现线索（执行前记录）**：
  1. `06-web-crawl-2026-10-27/ewind/api/wp-api-posts.tsv` 已列有 `9908	2025-08-22	ewind-successful-case-in-malatya-turkiye`，但 r39/r40/r83 恢复直连后均未抓取该文及 `/wp-json/wp/v2/posts/9908`，致 `113` 仍留“Malatya 案例正文未入索引”。
  2. `154` §4.3（写于 `2026-11-17`）记录 EGM 公告“2026-12-11 机器人 ZAFER 3700”，疑似把土耳其文 `dd.mm.yyyy`（`12.11.2026`）误读为 `2026-12-11`，本轮实测复核。
  3. `112` 记 `EW-S53928QM` 为 `24×10G + 4×100G`，`113` §11 记 `28×10G + 4×40/100G`，本轮抓产品页实测对照。
  4. `152` §5.6 遗留 `angorateknoloji.com` 历史归属问题（究竟曾属 Angora Networks 后易手，还是始终为 Kocaeli 同名公司），本轮拟查 Wayback CDX 验证。
  5. r119 P13 所载 `ticaretsicil.gov.tr` 自 `2026-12-01` 起的登录规则变化日期在 `2026-12-14 UTC` 已成过去，本轮以匿名只读重新核实。

## 计划批次

1. **Batch 1（Ewind 官网全量重爬，基线 r39/r40/r83）**：
   - `www.ewindnet.com` `sitemap_index.xml`、`page-sitemap.xml`、`exhibition-sitemap.xml`
   - WP REST `product`（全量计数与按 modified 倒序）与 `posts`（全量计数与排序）
   - `ewind-successful-case-in-malatya-turkiye`（页面与 REST `posts/9908`）
   - 缺口页补齐：`our-certificates`、`after-sales-service` chunk 1、`active-warranty` chunk 1、`EW-S53928QM` 产品页
   - 语言子站重测：`tr.ewindnet.com`、`ru.ewindnet.com`、`es.ewindnet.com`
2. **Batch 2（Ewind 宣传网站 / B2B / 社媒 / 土耳其零售与代理 / 国内与贸易公开信息）**：
   - `ewindnet.en.alibaba.com`（首页及 `Industrial_PoE_Switch_New` / `8_port` 类目，遇 CAPTCHA 即止）
   - LinkedIn 公司页、Facebook（`ewindpoe` 及 `EUAmerican`）、Crunchbase
   - 土耳其渠道页（`atommarket.com.tr/markalar/ewind`、`noktaelektronik.net/tr/marka/ewind`）
   - 公开 `web_search`：EwindCloud、近期新品/展会、中国公开工商/公安厅案例、“EWIND Malatya”、土耳其电商/1Net Telekom、ImportGenius/Volza 公开摘要
3. **Batch 3（Angora Networks 深挖与历史疑点核验，禁抓官网产品 PDF）**：
   - `ticaretsicil.gov.tr` 首页与两个匿名查询入口（`2026-12-01` 后实态）
   - `angoranetworks.com` WP REST `pages`/`posts` 与 `sitemap_index.xml`、`support.angoranetworks.com`、`about`、`is-ortaklari`
   - `angorateknoloji.com` 现页与 Wayback CDX 历史归属核验
   - `find-and-update.company-information.service.gov.uk/company/14770313`（及 `filing-history`）2026 新申报核查
   - `atonet.org.tr/KomiteListe?komiteKodu=8` 分页参数可见性、`egm.gov.tr/bilgiteknolojilerivehaberlesme/duyurular` 复核
   - `web_search`：MERSİS `0069052022000017`、VKN `0690520220`、Sicil `401714`、TGSK/İMMİB/EKAP/DMO/ELDER 2026 最新公开记录

## 产出与入库规范

- 所有抓取结果逐项保存于 `ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/`，每项写明 URL、请求时刻（UTC 与 `Asia/Shanghai` +08:00）、HTTP/工具状态、边界/截断说明。
- 完成后：撰写变化对照与新发现主报告、更新 `110-turkey-local-competitors` 三件套？Wait — 核查既有规则再决定是否动 `workstation/` 既有台账或新建增量报告，不擅自合并历史档案；执行 `constitution_ledger.py` 全量入账、快照校验、本地交叉检查与单元测试，最后提交并推送至 `origin/arena/5da004bd-angora`。
