# r121 Batch 2 · Ewind 外部渠道、贸易提单、土耳其市场与中文实体实锤捕获记录（2026-12-14）

> 记录说明：本文件汇总 r121 Batch 2 及补充检索中对 Ewind 外部平台、土耳其分销/零售、印度提单及中国工商主体（`深圳翼丰达科技有限公司`）的 `fetch_page` 与 `web_search` 结果。

## 1. 一手实体锁定：`深圳翼丰达科技有限公司`（Apple App Store + 1688 + 88查交叉）

| 来源 | URL | 核心捕获事实 |
|---|---|---|
| Apple App Store (`Ewind Cloud` v1.0.6) | `https://apps.apple.com/jp/app/ewind-cloud/id6502283672` | 开发者：**`深圳翼丰达科技有限公司`**；销售元：**`Shenzhen Yifengda Technology Co., Ltd`**；版权：`© Shenzhen Yifengda Technology Co., LTD`；隐私链接：`http://www.ewindnet.com/`；版本历史：`1.0.1 (2024/05/16)` → `1.0.4 (2024/12/17)` → `1.0.5 (4月13日)` → `1.0.6 (8月18日)`，33.3 MB，简中/英语。 |
| 1688 官方工厂页 | `https://www.1688.com/factory/b2b-221156019645980dbe.html` | 明确声明：**「深圳翼丰达科技有限公司（以下简称“EWIND”）成立于2017年」**；地址：`广东深圳宝安区新安街道上合社区33区大宝路西一巷4楼房二301`；工厂档案：工商成立 `2019.08.29`、员工总数 **`11~50人`**、生产人数 `11~50人`、1688 年交易额 `50~100万`、知识产权 `22` 项、企业年报 `6` 份、税务评级 `A`、店铺 `92` 个商品。 |
| 88查企业档案 | `https://www.1688.com/enterprise/1H65XzdajDZ6kEE5TyrOY9wrlNyGQJrU1.html` | 统一社会信用代码：**`91440300MA5FRMP493`**；工商注册号：`440300207913966`；法定代表人及大股东：**`谢建华`**（持股 **`58.5%`**）；注册资本：**`500.0万人民币元`**；成立日期：`2019-08-29`；最新注册地址：`深圳市宝安区石岩街道塘头社区石岩街道松白路中运泰科技工业厂区厂房三五层`；ISO9001 & 科技型中小企业认定。 |
| 顺企网深圳黄页 | `https://www.11467.com/shenzhen/search/8441.htm` | 早期南山区西丽官龙村地址登记（`2019-08-29`，500 万）。 |

## 2. 海外 B2B 平台与社媒抓取

| 平台/来源 | URL | 状态 | 核心实测数据 |
|---|---|---|---|
| **Alibaba 店铺首页** | `https://ewindnet.en.alibaba.com/` (chunk 0/5) | success | **7 年店**；评分 **`4.8/5`**；准时发货率 **`100.0%`**；员工数 **`33` 人**；近 12 个月在线营收 **`US$180,000+`**（较 11-01 `$240K+`、11-17 `$200K+` 继续下滑）；左侧类目已同步官网新增 `Enterprise & ISP Switches`。 |
| **Alibaba 类目页（3 组）** | `productgrouplist-907025413/Industrial_PoE_Switch_New.html` (chunk 0/4)、`productgrouplist-976118507/Enterprise_ISP_Switches.html` (chunk 0/2)、`productgrouplist-825444145/8_port.html` (chunk 0/2) | success | 工业新类目与 8 口类目在售可见；`Enterprise_ISP_Switches` 类目在店铺侧尚为空挂。 |
| **LinkedIn 公司页** | `https://www.linkedin.com/company/ewind-technology-co-limited` | success | `2026-12-10` 数据构建，规模标注 `51–200 employees`。 |
| **Crunchbase** | `https://www.crunchbase.com/organization/ewind` (chunk 0/2) | success | 规模 `51–100`，`CB Rank 869245`，`Growth Score 85`，`Heat Score 52`。 |
| **Facebook** | `https://www.facebook.com/ewindpoe` | failed | HTTP `403` 拦截。 |

## 3. 印度贸易提单、乌克兰独家代理与土耳其分销/零售

- **印度出口提单（`volza.com` & `importgenius.com` 搜索命中）**：
  - `volza.com/company-profile/ewind-technology-co-ltd-65409601/`（更新 `2026-04-20`）与 `importgenius.com/india/suppliers/ewind-technology-co-limited`：出口地址为宝安区 33 区上合街道（与 1688 工厂地址完全一致），向印度 **`Discreet Solutions Pvt Ltd`**（10 票）、`Kiaan International`、`Hasti Impex` 出口 OEM 编码 **`OT-1708P`、`OT-1708PG`、`OT-1716P`**。
- **乌克兰独家代理 VIATEC**（`https://viatec.ua/news/budzhetna-merzha-ewind-cloud`，chunk 0/4）：
  - `2025-04-25` 发布、站点右侧最新新闻延至 `2026-12-11`；VIATEC 作为乌克兰独家渠道销售 `EW-ES2006CF-AP`、`EW-ES2010CF-AP`、`EW-ES2020CF-AP`、`EW-ES2028CF-AP` 等 `Ewind Cloud` 预算云管理交换机。
- **土耳其 Nokta Elektronik**（`https://www.noktaelektronik.net/tr/marka/ewind` + 搜索命中 `/en/markalar`）：
  - 页面标题明确标注 **`Ewind Ürünleri ve Türkiye Distribütörü`**，但品牌页显示 **`0 ürün`**（无在售商品挂出）。
- **土耳其 Atommarket**（`https://www.atommarket.com.tr/markalar/ewind`）：`Failed to fetch page`。
- **土耳其电商 Hepsiburada & N11（搜索命中）**：
  - Hepsiburada 仅见 **`8`** 款旧版 `EW-S17xx/18xx/19xx/29xx` PoE 机型（`864 – 15,020 TL`），供货商为 **`Atom Bilgisayar`** 与 **`Techtıkla Teknoloji`**；N11 见 `EW-S1810GU-AP`。未见 2.5G / 10G / `EW-S6830` / `EW-S6900` 新线。
- **1Net Telekom 排除**（`https://1net.com.tr/`，chunk 0/2）：纯粹土耳其 VoIP / 批量短信 / 云总机运营商，与 Ewind 交换机分销无关。
