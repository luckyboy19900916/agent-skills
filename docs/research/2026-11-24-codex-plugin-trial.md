# Codex 插件实测与原帖核验 · 2026-11-24

用当前会话的 GitHub 插件读取公开市场清单、具体插件的发布者和技能正文，再用它读取我们游戏仓的真实设计与状态文件。下列结论只涵盖逐项注明的范围。

## 原帖哪些说法成立

| 说法 | 查到的事实 |
| --- | --- |
| 刚发布 110 个官方插件 | OpenAI 的发布公告日期为 2026-06-02。公告中的组合是 6 个角色插件、62 个应用、110 个技能。插件可以包含多个技能和应用。 |
| 每个都由对应厂商亲自维护 | 抽样读取插件清单：Figma、Remotion、NVIDIA、Stripe、Shopify、Adobe 的条目标注各自品牌；GitHub 插件的作者标为 OpenAI。作者字段只能证明清单署名，不能证明维护承诺。 |
| 全部免费，可直接替代一支固定成本的团队 | 能读取目录或方法，并不能证明账号用量、外部服务、硬件与人工验收成本。Shopify 的套餐和 Stripe 按交易计费就是不同的成本来源。帖子里的团队金额没有配套工时、基线和任务质量对照。 |
| Altman 预测的估值由这些插件实现 | 访谈谈到的是单人十亿美元估值公司这个概念。它并未给这套插件作业绩或估值担保。 |

来源：[原帖](https://x.com/HeLi8866/status/2124743313156952570) · [OpenAI 公告](https://openai.com/index/codex-for-every-role-tool-workflow/) · [旧 skills 目录的迁移说明](https://github.com/openai/skills) · [采访报道](https://fortune.com/2024/02/04/sam-altman-one-person-unicorn-silicon-valley-founder-myth/) · [Shopify 价格](https://www.shopify.com/pricing) · [Stripe 价格](https://stripe.com/pricing)

## 今天实际读到了什么

| 读取对象 | 结果 |
| --- | --- |
| `openai/plugins` 固定版本的默认市场清单 | 65 个不同名称；来源类型为 62 个 `local`、2 个 `url`、1 个 `git-subdir`。这是该文件中的插件条目。 |
| 同一版本的完整 Git 树 | `plugins/<插件>/skills/<技能>/SKILL.md` 共 507 个路径，递归响应完整。这个计数覆盖仓库整棵树，不推断当前账号可启用的数量。 |
| `product-design` | 10 份技能说明，包括 `audit`、`get-context`、`ideate`、`design-qa`。`design-qa` 要求有源设计与渲染后的实现；泛化的体验审查应选 `audit`。清单声明 Proprietary，本仓链接上游并记录观察。 |
| 重点技能的输入要求 | `game-playtest` 从启动、输入、转场和 HUD 找问题；`sprite-pipeline` 要批准的首帧和统一锚点；`android-emulator-qa` 需要 adb 和模拟器；`metric-diagnostics` 要有待解释的指标变化；`evaluate-skill` 面向本地技能目录。 |
| 私有项目上的只读试跑 | 从 `ai-minigames/workspace/registry.json` 提取 7 个正式项目。GitHub 插件成功读取 7 份设计和 7 份状态，另读到实验 Boogie Switch 的设计。6 款已做过仓内发布前盲测，1 款冻结。这里验证了连接、项目发现和交接入口；另在独立副本做了下面的浏览器实测。 |

[上游快照](https://github.com/openai/plugins/tree/981b02c0c44058b595f3b4180002c3ae3c806d40) · [默认市场清单](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/.agents/plugins/marketplace.json) · [Product Design](https://github.com/openai/plugins/tree/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/product-design) · [GitHub 插件署名](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/github/.codex-plugin/plugin.json)


## 在实际游戏构建上跑一次

在 Linux 工作机复制了翼下救援现成的发布构建、登记表和仓内浏览器检查脚本，在临时目录启动本地 Chrome。游戏仓检出版本为 `435ca0438666`，入口 `dist/index.html` 的 SHA-256 为 `92bc6227edfda6c5e029584aa21334f15da0417f1415fb6a6c2b50c45ffa9ac5`。这个现成构建与上面盘点的远端主分支单独标识。

| 操作 | 本次结果 |
| --- | --- |
| 点击启航进入 1-1、按住并松开钩索、暂停 | 仓内脚本记为 `passed`，无页面异常，无 HTTP 400 及以上响应 |
| 如何复查 | 在同版本、有构建及 Chrome 的游戏仓运行 `node tools/browser-check.mjs rooftop-rescue`，返回的 `actions`、`errors` 和 `bad` 可逐项比对 |
| 证据边界 | 这是实际浏览器输入的一次冒烟检查。新玩家能否在 10 秒学会、实体手机手感、平台广告回调和独立盲测都要另外验收 |

## 两台设备的实际接手结果

共享入口初版 `c80f312` 分别在 iMac 和 Linux 读取：同一提交、同一文件 SHA-256、六条方法链接均可解析。两台均已在 `~/.local/share/agent-skills` 建立持久检出，后续从该路径读取或快进更新；仓库验证和 52 项自动测试通过。

| 入口 | 实测结果 |
| --- | --- |
| Codex Work 的 GitHub 连接 | 从提交打开入口，按「检查已有画面和转场」读取到对应的 `skills/screen-motion-qa/SKILL.md` |
| iMac Codex CLI | 默认模型在当前登录方式下被服务拒绝。仅本次指定 `gpt-6.1-sol`，只读会话正确返回 `DESIGN.md` 和 `skills/screen-motion-qa/SKILL.md` |
| Linux Codex CLI、Claude Code | 两者各自返回 401，Claude 报登录授权失效。两台设备均通过 Claude 读取 `AGENTS.md` 的静态导入测试；Claude 模型实际调用仍待有效登录 |

## 如何复算公开目录

以下命令只读，需要 GitHub CLI 和 jq。完整性检查失败时，应先重新取得完整目录再统计。

```sh
ref=981b02c0c44058b595f3b4180002c3ae3c806d40
gh api "repos/openai/plugins/contents/.agents/plugins/marketplace.json?ref=$ref" -H 'Accept: application/vnd.github.raw+json' |
  jq '{unique_names: ([.plugins[].name] | unique | length), sources: ([.plugins[].source.source] | group_by(.) | map({type: .[0], count: length}))}'

gh api "repos/openai/plugins/git/trees/$ref?recursive=1" |
  jq 'if .truncated then error("incomplete tree") else [.tree[].path | select(test("^plugins/[^/]+/skills/[^/]+/SKILL[.]md$"))] | length end'
```

[各项目取舍和试点](2026-11-24-project-skill-fit.md) · [仓内已有的对照实验](2026-11-17-official-workflow-trials.md) · [跨设备设计入口](../../DESIGN.md)
