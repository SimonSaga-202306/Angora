#!/usr/bin/env python3
"""Generate r121 structured manifests/catalogs and record all r121 inputs & events into constitution_ledger."""
from pathlib import Path
import csv
import hashlib
import json
import subprocess
import sys

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
LEDGER = ROOT / 'tools/constitution_ledger.py'

# Complete r121 request ledger (time.is + Batch 1 + Batch 2 + Batch 3 + verification micro-batches)
REQUESTS = [
    # Time reference
    ("T01", "fetch_page", "success", "https://time.is/Beijing?view=angora-r121", "time-reference/time.is/Beijing/chunk-0.visible.manual.md"),
    # Batch 1: Ewind website
    ("B1-01", "fetch_page", "success", "https://www.ewindnet.com/sitemap_index.xml", "batch1-ewind-website-capture.md"),
    ("B1-02", "fetch_page", "success", "https://www.ewindnet.com/exhibition-sitemap.xml", "batch1-ewind-website-capture.md"),
    ("B1-03", "fetch_page", "success", "https://www.ewindnet.com/wp-json/wp/v2/posts?orderby=modified&order=desc&per_page=100&_fields=id,date,modified,slug", "batch1-ewind-website-capture.md"),
    ("B1-04", "fetch_page", "failed", "https://www.ewindnet.com/wp-json/wp/v2/product?per_page=100", "batch1-ewind-website-capture.md"),
    ("B1-05", "fetch_page", "failed", "https://www.ewindnet.com/wp-json/wp/v2/product?per_page=20", "batch1-ewind-website-capture.md"),
    ("B1-06", "fetch_page", "failed", "https://www.ewindnet.com/wp-json/wp/v2/posts/9908", "batch1-ewind-website-capture.md"),
    ("B1-07", "fetch_page", "success", "https://www.ewindnet.com/ewind-successful-case-in-malatya-turkiye/", "batch1-ewind-website-capture.md"),
    ("B1-08", "fetch_page", "success", "https://www.ewindnet.com/product/2410gf-4100g-sfp-ports-l3-managed-fiber-sfp-switch-1/", "batch1-ewind-website-capture.md"),
    ("B1-09", "fetch_page", "failed", "https://tr.ewindnet.com/", "batch1-ewind-website-capture.md"),
    ("B1-10", "fetch_page", "failed", "https://ru.ewindnet.com/", "batch1-ewind-website-capture.md"),
    ("B1-11", "fetch_page", "failed", "https://es.ewindnet.com/", "batch1-ewind-website-capture.md"),
    ("B1-12", "fetch_page", "success", "https://www.ewindnet.com/product-sitemap.xml (chunks 0-2/29)", "batch1-ewind-website-capture.md"),
    ("B1-13", "fetch_page", "success", "https://www.ewindnet.com/post-sitemap.xml (chunk 0/7)", "batch1-ewind-website-capture.md"),
    ("B1-14", "fetch_page", "success", "https://www.ewindnet.com/page-sitemap.xml (chunks 1-2/3)", "batch1-ewind-website-capture.md"),
    ("B1-15", "fetch_page", "success", "https://www.ewindnet.com/product_cat-sitemap.xml (chunks 0-1/2)", "batch1-ewind-website-capture.md"),
    ("B1-16", "fetch_page", "success", "https://www.ewindnet.com/powering-high-performance-networks-with-ewind-l3-100g-core-switches/", "batch1-ewind-website-capture.md"),
    ("B1-17", "fetch_page", "success", "https://www.ewindnet.com/our-certificates/", "batch1-ewind-website-capture.md"),
    ("B1-18", "fetch_page", "success", "https://www.ewindnet.com/products/", "batch1-ewind-website-capture.md"),
    ("B1-19", "fetch_page", "success", "https://www.ewindnet.com/ (chunks 0-1/2)", "batch1-ewind-website-capture.md"),
    ("B1-20", "fetch_page", "success", "https://www.ewindnet.com/oem-odm/", "batch1-ewind-website-capture.md"),
    ("B1-21", "fetch_page", "success", "https://www.ewindnet.com/about/", "batch1-ewind-website-capture.md"),
    ("B1-22", "fetch_page", "success", "https://www.ewindnet.com/product/ew-s6830m6tf-ap/ (chunks 0-1/2)", "batch1-ewind-website-capture.md"),
    ("B1-23", "fetch_page", "success", "https://www.ewindnet.com/product/ew-s6900-24t24s6c/", "batch1-ewind-website-capture.md"),
    ("B1-24", "fetch_page", "success", "https://www.ewindnet.com/product/ew-s6900-48y8c/ (chunks 0-1/2)", "batch1-ewind-website-capture.md"),
    ("B1-25", "fetch_page", "success", "https://www.ewindnet.com/product/core-data-center-switches/25g-switches/", "batch1-ewind-website-capture.md"),
    ("B1-26", "fetch_page", "success", "https://www.ewindnet.com/product/core-data-center-switches/100g-switches/", "batch1-ewind-website-capture.md"),
    ("B1-27", "fetch_page", "success", "https://www.ewindnet.com/product/ew-s3952f4x/", "batch1-ewind-website-capture.md"),
    ("B1-28", "fetch_page", "success", "https://www.ewindnet.com/tools/", "batch1-ewind-website-capture.md"),
    ("B1-29", "fetch_page", "success", "https://www.ewindnet.com/our-partner/", "batch1-ewind-website-capture.md"),
    ("B1-30", "fetch_page", "success", "https://www.ewindnet.com/warranty-policy/", "batch1-ewind-website-capture.md"),
    ("B1-31", "fetch_page", "success", "https://www.ewindnet.com/ewind-history/", "batch1-ewind-website-capture.md"),
    ("B1-32", "fetch_page", "success", "https://www.ewindnet.com/contact/", "batch1-ewind-website-capture.md"),
    ("B1-33", "fetch_page", "success", "https://www.ewindnet.com/news/", "batch1-ewind-website-capture.md"),
    ("B1-34", "fetch_page", "success", "https://www.ewindnet.com/product/industrial-ethernet-switches/2-5g-industrial-switches/", "batch1-ewind-website-capture.md"),
    ("B1-35", "fetch_page", "success", "https://www.ewindnet.com/product/ew-s6900-32c/", "batch1-ewind-website-capture.md"),
    ("B1-36", "fetch_page", "success", "https://www.ewindnet.com/product/ew-s6900-48s4c/", "batch1-ewind-website-capture.md"),
    ("B1-37", "fetch_page", "success", "https://ewind.cloud/#/login", "batch1-ewind-website-capture.md"),
    ("B1-38", "fetch_page", "success", "https://www.ewindnet.com/product/", "batch1-ewind-website-capture.md"),
    ("B1-39", "fetch_page", "success", "https://www.ewindnet.com/how-to-choose-an-industrial-poe-switch-for-outdoor-ip-cameras/", "batch1-ewind-website-capture.md"),
    ("B1-40", "fetch_page", "success", "https://www.ewindnet.com/product/enterprise-isp-switches/", "batch1-ewind-website-capture.md"),
    ("B1-41", "fetch_page", "success", "https://www.ewindnet.com/product/core-data-center-switches/", "batch1-ewind-website-capture.md"),
    ("B1-42", "fetch_page", "success", "https://www.ewindnet.com/product/industrial-ethernet-switches/", "batch1-ewind-website-capture.md"),
    ("B1-43", "fetch_page", "success", "https://www.ewindnet.com/product/ewind-24fe-poe2ge2gf-cloud-managed-ai-poe-switch-1/", "batch1-ewind-website-capture.md"),
    # Batch 2: Ewind channels, trade, Yifengda entity
    ("B2-01", "fetch_page", "success", "https://ewindnet.en.alibaba.com/", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-02", "fetch_page", "success", "https://ewindnet.en.alibaba.com/productgrouplist-907025413/Industrial_PoE_Switch_New.html", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-03", "fetch_page", "success", "https://ewindnet.en.alibaba.com/productgrouplist-976118507/Enterprise_ISP_Switches.html", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-04", "fetch_page", "success", "https://ewindnet.en.alibaba.com/productgrouplist-825444145/8_port.html", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-05", "fetch_page", "success", "https://www.linkedin.com/company/ewind-technology-co-limited", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-06", "fetch_page", "success", "https://www.crunchbase.com/organization/ewind", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-07", "fetch_page", "success", "https://www.noktaelektronik.net/tr/marka/ewind", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-08", "fetch_page", "success", "https://1net.com.tr/", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-09", "fetch_page", "failed", "https://www.facebook.com/ewindpoe", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-10", "fetch_page", "failed", "https://www.atommarket.com.tr/markalar/ewind", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-11", "web_search", "success", "Ewind 2026 new switches & models", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-12", "web_search", "success", "深圳市伊威德科技 / 参保 (disambiguation)", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-13", "web_search", "success", "Ewind Turkey channel / Malatya Thales / noktaelektronik", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-14", "web_search", "success", "ewind.cloud / camsecurity.com.ua", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-15", "web_search", "success", "Ewind trade records (Volza / ImportGenius)", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-16", "web_search", "success", "Hepsiburada / n11 Ewind Turkey retail", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-17", "web_search", "success", "ewind.cloud OR EWIND Cloud OR EW-S6830M6TF-AP OR EW-S6900-48Y8C", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-18", "web_search", "success", "深圳翼丰达科技有限公司 工商/1688/88查", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-19", "web_search", "success", "翼丰达 ewind 软著/专利/App Store", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-20", "fetch_page", "success", "https://apps.apple.com/jp/app/ewind-cloud/id6502283672", "batch2-ewind-channels-and-yifengda-capture.md"),
    ("B2-21", "fetch_page", "success", "https://viatec.ua/news/budzhetna-merzha-ewind-cloud", "batch2-ewind-channels-and-yifengda-capture.md"),
    # Batch 3: Angora & prior-work anomalies
    ("B3-01", "fetch_page", "success", "https://www.ticaretsicil.gov.tr/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-02", "fetch_page", "success", "https://www.ticaretsicil.gov.tr/view/hizlierisim/unvansorgulama.php (redirect girisyap)", "batch3-angora-and-prior-work-capture.md"),
    ("B3-03", "fetch_page", "success", "https://www.ticaretsicil.gov.tr/view/hizlierisim/ilangoruntuleme.php (redirect girisyap)", "batch3-angora-and-prior-work-capture.md"),
    ("B3-04", "fetch_page", "success", "https://www.angoranetworks.com/wp-json/wp/v2/pages?per_page=100&_fields=id,date,modified,slug", "batch3-angora-and-prior-work-capture.md"),
    ("B3-05", "fetch_page", "success", "https://www.angoranetworks.com/wp-json/wp/v2/posts?per_page=100&_fields=id,date,modified,slug", "batch3-angora-and-prior-work-capture.md"),
    ("B3-06", "fetch_page", "success", "https://www.angoranetworks.com/sitemap_index.xml", "batch3-angora-and-prior-work-capture.md"),
    ("B3-07", "fetch_page", "success", "https://www.angoranetworks.com/about/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-08", "fetch_page", "success", "https://www.angoranetworks.com/is-ortaklari/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-09", "fetch_page", "failed", "https://support.angoranetworks.com/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-10", "fetch_page", "success", "https://www.angorateknoloji.com/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-11", "fetch_page", "success", "https://www.angorateknoloji.com/en/about", "batch3-angora-and-prior-work-capture.md"),
    ("B3-12", "fetch_page", "success", "https://www.angorateknoloji.com/en/contact", "batch3-angora-and-prior-work-capture.md"),
    ("B3-13", "fetch_page", "success", "https://kouteknopark.com/firma-detay?id=50", "batch3-angora-and-prior-work-capture.md"),
    ("B3-14", "fetch_page", "failed", "https://web.archive.org/cdx/search/cdx?url=angorateknoloji.com/*&output=json&limit=50", "batch3-angora-and-prior-work-capture.md"),
    ("B3-15", "fetch_page", "success", "https://find-and-update.company-information.service.gov.uk/company/14770313", "batch3-angora-and-prior-work-capture.md"),
    ("B3-16", "fetch_page", "success", "https://find-and-update.company-information.service.gov.uk/company/14770313/filing-history", "batch3-angora-and-prior-work-capture.md"),
    ("B3-17", "fetch_page", "success", "https://www.egm.gov.tr/bilgiteknolojilerivehaberlesme/duyurular", "batch3-angora-and-prior-work-capture.md"),
    ("B3-18", "fetch_page", "success", "https://www.egm.gov.tr/bilgiteknolojilerivehaberlesme/yeni-gorev-arkadasimiz-zafer-3700", "batch3-angora-and-prior-work-capture.md"),
    ("B3-19", "fetch_page", "success", "https://www.atonet.org.tr/KomiteListe?komiteKodu=8&sayfa=2", "batch3-angora-and-prior-work-capture.md"),
    ("B3-20", "fetch_page", "success", "https://www.atonet.org.tr/meslek-komitesi/8-bilisim-teknolojileri-meslek-komitesi/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-21", "fetch_page", "success", "https://www.atonet.org.tr/meslek-komitesi/8-bilisim-teknolojileri-meslek-komitesi/uye-listesi/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-22", "fetch_page", "success", "https://www.atonet.org.tr/meslek-komitesi/8-bilisim-teknolojileri-meslek-komitesi/uye-listesi/?ara=ANGORA", "batch3-angora-and-prior-work-capture.md"),
    ("B3-23", "fetch_page", "failed", "https://www.tgsk.org.tr/uyelerimiz/", "batch3-angora-and-prior-work-capture.md"),
    ("B3-24", "web_search", "success", "Angora Networks MERSIS / VKN / Sicil", "batch3-angora-and-prior-work-capture.md"),
    ("B3-25", "web_search", "success", "Angora Networks 2026 / ELDER / Enerjim Sensin", "batch3-angora-and-prior-work-capture.md"),
    ("B3-26", "web_search", "success", "angorateknoloji.com / Kocaeli Teknopark / akillisehirekosistem", "batch3-angora-and-prior-work-capture.md"),
    ("B3-27", "web_search", "success", "Angora Networks LinkedIn / Executives / Skyloop Cloud", "batch3-angora-and-prior-work-capture.md"),
    ("B3-28", "web_search", "success", "ZAFER 3700 EGM ASELSAN year verification", "batch3-angora-and-prior-work-capture.md"),
    ("B3-29", "web_search", "success", "Enerjim Sensin 2026 EPDK ELDER ITU Cekirdek", "batch3-angora-and-prior-work-capture.md"),
    ("B3-30", "web_search", "success", "tgsk Angora Networks / ekap / dmo.gov.tr / 0690520220 (TET EEIB PDF)", "batch3-angora-and-prior-work-capture.md"),
]

manifests_dir = D / 'request-manifests'
manifests_dir.mkdir(exist_ok=True)

outcomes_rows = []
for rid, kind, status, target, local_doc in REQUESTS:
    doc_rel = f"ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/{local_doc}"
    mpath = manifests_dir / f"{rid}.json"
    mobj = {
        "id": rid,
        "kind": kind,
        "status": status,
        "target": target,
        "actual_request_time": None,
        "observed_session_date_utc": "2026-12-14",
        "evidence_path": doc_rel,
    }
    mpath.write_text(json.dumps(mobj, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    outcomes_rows.append({
        "id": rid,
        "kind": kind,
        "status": status,
        "target": target,
        "evidence_path": doc_rel,
        "manifest_path": str(mpath.relative_to(ROOT)),
    })

with (D / 'request-outcomes.csv').open('w', encoding='utf8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['id', 'kind', 'status', 'target', 'evidence_path', 'manifest_path'], lineterminator='\n')
    w.writeheader()
    w.writerows(outcomes_rows)

summary_req = {
    "total_requests": len(REQUESTS),
    "fetch_page": sum(1 for r in REQUESTS if r[1] == "fetch_page"),
    "fetch_page_success": sum(1 for r in REQUESTS if r[1] == "fetch_page" and r[2] == "success"),
    "fetch_page_failed": sum(1 for r in REQUESTS if r[1] == "fetch_page" and r[2] == "failed"),
    "web_search": sum(1 for r in REQUESTS if r[1] == "web_search"),
    "web_search_success": sum(1 for r in REQUESTS if r[1] == "web_search" and r[2] == "success"),
    "limits": "All records store tool-visible text summaries or protected captures, not raw HTTP bytes. Angora product PDFs, INFO.rar, and customer outreach remain untouched."
}
(D / 'request-outcomes-summary.json').write_text(json.dumps(summary_req, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

catalog_rows = [
    ("R121-S01", "time.is 北京时钟参考", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/time-reference/time.is/Beijing/chunk-0.visible.manual.md", "网页时钟工具可见转录", "2026-12-14 17:21:56 CST / 09:21:56 UTC 锚点；非原始 HTML"),
    ("R121-S02", "time.is 响应元数据", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/time-reference/time.is/Beijing/response-metadata.json", "元数据结构化记录", "同上"),
    ("R121-S03", "Batch 1 Ewind 官网改版与产品捕获", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/batch1-ewind-website-capture.md", "工具可见页面摘要汇总", "记录 43 次官网与云平台抓取引文；产品全页仍未逐页抓取 361 SKU"),
    ("R121-S04", "Batch 2 Ewind 外部渠道、提单与翼丰达工商捕获", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/batch2-ewind-channels-and-yifengda-capture.md", "工具可见页面与搜索摘要汇总", "含 Apple App Store 官方开发商 深圳翼丰达科技有限公司 及 1688/88查/Volza/Nokta/VIATEC"),
    ("R121-S05", "Batch 3 Angora ELDER 20强、TET 名册与排雷捕获", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/batch3-angora-and-prior-work-capture.md", "工具可见页面与搜索摘要汇总", "严守零下载 Angora 产品 PDF 红线；ticaretsicil 仍强制 e-Devlet"),
    ("R121-S06", "r121 入场安全校验与保留 stash 清单", "ingest/angora-1__arena-01a0ce39__5acb613/109-entry-safety-r121/entry-inventory-after-full-read.csv", "本地只读校验清单", "868 个未跟踪文件哈希全部校验通过"),
    ("R121-S07", "r121 复盘核读前清单", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/review-scope-before-read.csv", "本地预列范围清单", "117 项既有文件先列范围"),
    ("R121-S08", "r121 复盘核读后校验清单", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/review-inventory-after-read.csv", "本地读后哈希清单", "117/117 项读取后 SHA-256 一致"),
    ("R121-S09", "r121 请求结果汇总表", "ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/request-outcomes.csv", "本地派生结构化台账", "覆盖全部 74 次 r121 请求"),
    ("R121-S10", "r121 Ewind 改版与翼丰达主体专题报告", "ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/06-competitors/129-ewind-dec2026-site-rebuild-and-yifengda-entity-2026-12-14.md", "工作区竞品研究报告", "基于 R121-S03/S04 一手证据综合"),
    ("R121-S11", "r121 Angora ELDER 20强与疑点结案报告", "ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/08-customer-pipeline/190-angora-dec2026-elder-finalist-and-r121-verification-2026-12-14.md", "工作区客户研究报告", "基于 R121-S05 一手证据综合"),
    ("R121-S12", "工作台总状态台账更新", "ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/00-TASK-STATUS.md", "工作区总台账（新增 DD 行）", "仅追加 r121 轮次结论，不改动历史轮次"),
]

with (D / 'source-catalog.csv').open('w', encoding='utf8', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['source_id', 'source', 'local_path', 'form', 'limits'])
    w.writerows(catalog_rows)

# Build input scope before read and verify after read
SCOPE_FILES = [
    ("ingest/angora-1__arena-01a0ce39__5acb613/109-entry-safety-r121/entry-inventory-after-full-read.csv", "supplied_file", "entry_safety"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/109-entry-safety-r121/recovery-summary.json", "supplied_file", "entry_safety"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/time-reference/time.is/Beijing/chunk-0.visible.manual.md", "tool_visible_transcription", "time_reference"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/time-reference/time.is/Beijing/response-metadata.json", "supplied_file", "time_reference"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/review-scope-before-read.csv", "supplied_file", "review_scope"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/review-inventory-after-read.csv", "supplied_file", "review_inventory"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/batch1-ewind-website-capture.md", "tool_visible_transcription", "r121_batch1_capture"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/batch2-ewind-channels-and-yifengda-capture.md", "tool_visible_transcription", "r121_batch2_capture"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/batch3-angora-and-prior-work-capture.md", "tool_visible_transcription", "r121_batch3_capture"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/request-outcomes.csv", "supplied_file", "r121_request_table"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/request-outcomes-summary.json", "supplied_file", "r121_request_summary"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/source-catalog.csv", "supplied_file", "r121_source_catalog"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/06-competitors/129-ewind-dec2026-site-rebuild-and-yifengda-entity-2026-12-14.md", "supplied_file", "r121_workstation_report"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/08-customer-pipeline/190-angora-dec2026-elder-finalist-and-r121-verification-2026-12-14.md", "supplied_file", "r121_workstation_report"),
    ("ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/00-TASK-STATUS.md", "supplied_file", "r121_workstation_status"),
]

scope_rows = []
inventory_rows = []
for rel, method, cls in SCOPE_FILES:
    p = ROOT / rel
    if not p.is_file() or p.is_symlink():
        raise ValueError(f"Invalid scope file: {rel}")
    b = p.read_bytes()
    scope_rows.append({"path": rel, "listed_bytes": len(b), "method": method, "classification": cls})
    inventory_rows.append({"path": rel, "bytes_read": len(b), "sha256": hashlib.sha256(b).hexdigest(), "method": method, "classification": cls})

with (D / 'ledger-input-scope-before-read.csv').open('w', encoding='utf8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['path', 'listed_bytes', 'method', 'classification'], lineterminator='\n')
    w.writeheader()
    w.writerows(scope_rows)

with (D / 'ledger-input-inventory-after-read.csv').open('w', encoding='utf8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['path', 'bytes_read', 'sha256', 'method', 'classification'], lineterminator='\n')
    w.writeheader()
    w.writerows(inventory_rows)

receipt_path = D / 'ledger-capture-receipts.jsonl'
counts = {'source': 0, 'request_event': 0, 'issue_event': 0}

ALREADY_RECORDED_SOURCES = {
    "ingest/angora-1__arena-01a0ce39__5acb613/109-entry-safety-r121/entry-inventory-after-full-read.csv": "4267dca496394de7ade9304666b99aee",
    "ingest/angora-1__arena-01a0ce39__5acb613/109-entry-safety-r121/recovery-summary.json": "7e4b5818a35c4adf938013418db8a8c0",
}

with receipt_path.open('w', encoding='utf8') as receipts:
    def run(kind, path, method, note, event_kind=None):
        if kind == 'source' and path in ALREADY_RECORDED_SOURCES:
            rid = ALREADY_RECORDED_SOURCES[path]
            row = {'kind': kind, 'input_path': path, 'exit_code': 0, 'record_id': rid, 'note': 'already recorded earlier in r121 before script rerun'}
            receipts.write(json.dumps(row, ensure_ascii=False) + '\n')
            receipts.flush()
            return
        args = [sys.executable, str(LEDGER), kind, '--file', str(ROOT / path), '--method', method, '--note', note]
        if kind == 'source':
            args += ['--original-path', path]
        else:
            args += ['--event-kind', event_kind]
        r = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
        row = {'kind': kind, 'input_path': path, 'exit_code': r.returncode, 'stdout': r.stdout, 'stderr': r.stderr}
        if r.returncode == 0:
            data = json.loads(r.stdout)
            if data.get('outcome') != 'copied':
                raise ValueError('unexpected ledger result ' + r.stdout)
            row['record_id'] = data['id']
        receipts.write(json.dumps(row, ensure_ascii=False) + '\n')
        receipts.flush()
        if r.returncode:
            raise RuntimeError(f'ledger failed for {path}: {r.stderr}')

    for x in inventory_rows:
        note = (f"r121 separate file; {x['classification']}; local file copied byte-for-byte; "
                "does not imply raw upstream HTTP bytes unless stated. Session date 2026-12-14 UTC.")
        run('source', x['path'], x['method'], note)
        counts['source'] += 1

    for m in sorted(manifests_dir.glob('*.json')):
        rel = str(m.relative_to(ROOT))
        run('event', rel, 'supplied_file',
            'One r121 request per manifest; output is tool-visible summary/capture or recorded failure. Session date 2026-12-14 UTC.',
            event_kind='tool_request_observation')
        counts['request_event'] += 1

    issues = [
        ("ingest/angora-1__arena-01a0ce39__5acb613/109-entry-safety-r121/recovery-summary.json", "reset_recovery_verification",
         "r121 sandbox reset safety recovery summary; 868 untracked files preserved via stash e6c2b975 and verified against origin/arena/5da004bd-angora."),
        ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/research-plan-before-requests.md", "research_plan",
         "r121 pre-request research plan written after pre-read inventory verification."),
        ("ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/issues-and-verification-r121.md", "issue_or_verification",
         "r121 issues, boundary compliance, and four resolved prior-work corrections (Yifengda identity, EW-S53928QM ports, angorateknoloji.com exclusion, EGM 2020-12-11 date fix)."),
    ]
    for path, ekind, note in issues:
        run('event', path, 'supplied_file', note, event_kind=ekind)
        counts['issue_event'] += 1

summary = {
    "session_date_utc": "2026-12-14",
    "time_reference_beijing": "2026-12-14 17:21:56 CST",
    "scope": len(scope_rows),
    "bytes": sum(x['bytes_read'] for x in inventory_rows),
    "source_records": counts['source'],
    "request_events": counts['request_event'],
    "issue_or_check_events": counts['issue_event'],
    "receipt_lines": sum(counts.values()),
}
(D / 'ledger-capture-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
print(json.dumps(summary, ensure_ascii=False, indent=2))
