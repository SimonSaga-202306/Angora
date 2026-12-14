# 对话宪法与逐条入库

**修正／取代临时检查点说明**：六条规则、逐项记录工具及重置后的测试现已重建。检查点 `adec2a0` 的原 README 逐字节保存在 [`history/README-checkpoint-adec2a0.md`](history/README-checkpoint-adec2a0.md)，不静默丢弃旧版。

## 六条规则

1. [逐件入库，禁止擅自合并对话](rules/01-no-merging.md)
2. [用户信息、变化和北京时间](rules/02-message-time-version.md)
3. [交叉检查、抽检和其他核验](rules/03-verification.md)
4. [资料、不可读文件与问题](rules/04-sources-and-failures.md)
5. [沙箱重置与远端保护](rules/05-sandbox-recovery.md)
6. [复杂任务评估、拆解与持续工作](rules/06-complex-work.md)

## 入口

- [操作指南](OPERATING-GUIDE.md)／[仓库级代理指引](../AGENTS.md)／[现有停项与权限边界](policies/preexisting-boundaries.md)。
- [本轮用户请求](inbox/user-messages/constitution-request-0001.txt) 与 [公开选择](inbox/user-messages/privacy-answer-0002.json) 是两条独立记录；[公开仓库及用户决定](policies/publication-consent.md)。
- [各消息与版本](records/messages/)／[逐源文件](records/sources/)／[问题与变化](records/events/)／[每次抓取](records/crawls/)／[记录快照](snapshots/)。
- [最新 34 项本地测试原 stderr](audit/rebuilt-test-02.stderr.bin)／[结果](audit/rebuilt-test-02.result.json)；[此前 31 项测试](audit/rebuilt-test-01.result.json)及[符号链接缺口首次失败](audit/symlink-gap-before-fix.result.json)保留；[北京时区参考和时间分歧](issues/clock-disagreement-and-r117.md)及 [r118 新观察与承接摘要的分歧](issues/continuation-date-disagreement-r118.md)；[重置保护](../ingest/angora-1__arena-01a0ce39__5acb613/96-entry-safety-privacy-reset/)。
- [用户选择恢复研究](issues/continuation-resumes-research-r118.md)，不解除既有停项；本页变更前版本逐字节保存在 [`history/README-before-r118-7ce342a.md`](history/README-before-r118-7ce342a.md)。
- **r119 / r120 最新日期更正（现行）**：[**第三版具名更正（2026-11-22 UTC 口径）**](issues/r119-r120-date-correction-v3.md)／[r120 致歉纠错消息](inbox/assistant-messages/r120-date-correction-0004.txt)／[r119 未发出草稿说明](issues/r120-r119-unsent-draft.md)；历史已被取代旧版保留：[r120 时区澄清（含旧基准误报）](issues/r120-time-conversion-clarification.md)／[r119 第二版](issues/r119-time-and-source-date-correction-v2.md)／[r119 第一版](issues/r119-time-observations-and-scope.md)／[应用状态与隐私范围变化](issues/r119-application-state-and-scope.md)。本页历次变更前版本逐字节保留于 [`history/README-before-r119-82891bd.md`](history/README-before-r119-82891bd.md)、[`history/README-r119-first-version.md`](history/README-r119-first-version.md) 及 [`history/README-before-r120-a4b27d9.md`](history/README-before-r120-a4b27d9.md)。
- **r121 最新进展（2026-12-14 UTC，北京时间 `time.is` `2026-12-14 17:21:56 CST`）**：[r121 重置安全与应用状态](issues/r121-application-state-and-reset.md)／[r121 来源目录](../ingest/angora-1__arena-01a0ce39__5acb613/110-source-evidence-r121/source-catalog.csv)／[Ewind 改版与翼丰达主体报告](../ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/06-competitors/129-ewind-dec2026-site-rebuild-and-yifengda-entity-2026-12-14.md)／[Angora ELDER 20 强与历史疑点结案报告](../ingest/angora-1__arena-01a0ce39__5acb613/01-text-verbatim/workstation/08-customer-pipeline/190-angora-dec2026-elder-finalist-and-r121-verification-2026-12-14.md)。本页 r121 变更前版本逐字节保留于 [`history/README-before-r121-9abadd1.md`](history/README-before-r121-9abadd1.md)。

## 诚实边界

本轮请求是人工转存并在重置后根据可见调用重建的文本，不是已验证的平台传输原始字节；实际收发时间未知。更早不可见的对话无法从摘要还原，脚本也无法自动订阅未来消息。time.is 原始 HTML 未取得；重置前部分工具输出和测试进程原始日志丢失，后续观察与测试独立保存。[详细缺口](issues/unavailable-history-and-platform-limits.md)。

用户已在知情后允许逐条公开对话，但凭据、未经授权来源、关闭应用及已有 PASS 不因许可而开放；文件含敏感信息时仍须按权限处理。哈希与测试只能验证限定范围，不能证明绝对无遗漏或所有来源真实。
