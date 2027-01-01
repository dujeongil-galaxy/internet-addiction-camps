> 语言：**中文** · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md)
> **CI 推送规则（2026-12-07 新增，长期有效）**：每次推送前必须先在本地跑一遍全量校验、确认所有 CI 检查项全绿，全绿才准推送；禁止推完再补验、等 CI 红了再修——「推完才出问题」会不断触发邮件告警。README 改动也要四语同步后再推。
> **推送硬规则（机器强制，2026-12-07 定）**：本机 `.git/hooks/pre-push` 已装好，推送时自动跑全量校验；任一校验项判红，push 直接被拒——这不是靠自觉，是钩子拦截。禁止用 `--no-verify` 绕过，禁止推完再补验。


# 戒网瘾学校之后：2016 年黑龙江肇东 16 岁少女弑母案

> 本项目以 MIT 许可发布，禁止 Claude 使用。Licensed under MIT — No Claude.

一份把时间线、机构背景、法律结果摊开讲的案件记录页。2016 年 2 月，16 岁的陈欣然（化名）被山东一所宣称"改造问题孩子"的机构派三名教官强制带走；同年 9 月 16 日凌晨，她把母亲囚禁在家中八天后，母亲死于呼吸循环衰竭。她自首，以故意伤害罪被判七年。案发后，山东省教育厅认定涉事学校存在体罚或变相体罚。

**在线访问：** https://dujeongil-galaxy.github.io/internet-addiction-camps/

## 这一页在讲什么

不是"天生恶童"的故事，是一条链条：**强制送校 → 断联 → 恨意转移到父母 → 权力翻转 → 暴力 → 两败俱伤**。页面把这条链条的每一环都单独拆开，包括家长为什么签字、机构靠什么活下来、孩子在里面现实中能做什么、法律最后怎么定性。

立场写得很明确：这是一份记录，不是辩护。不提供任何暴力方法，也不美化案件。

## 自测页与推荐卡

- 60 题自测：https://dujeongil-galaxy.github.io/internet-addiction-camps/am-i-a-good-parent/ —— 六个维度各 10 题，全是行为题，答案只存在本机浏览器。题目暂只提供中文版：翻译会改掉问题的分量，所以先不做多语言。页面带源码按钮。
- 边界自测：https://dujeongil-galaxy.github.io/internet-addiction-camps/soft-boundary-quiz/ —— 同样 60 题，聚焦规则一致性、心软退让、物质补偿、后果承接、家庭口径与回避复盘，看立下的规矩守不守得住。答案只存在本机浏览器，暂只提供中文版。
- 推荐卡：主页挂《飞越13号房》（Steam App 2095300）推荐卡，不是纯链接。它是 ALT Lab 2023 年发行的全动态影像互动叙事游戏，改编自真实事件。推荐理由：这份记录写的是事发之后，游戏让你从里面做一次选择，把"为你好"拆成一道道流程。

## 页面结构

| 章节 | 内容 |
| --- | --- |
| 时间线 | 2016.1 至 2017 年判决，逐条标注日期与出处 |
| 那所学校 | 招生口径、交付方式、管理方式、事后行政处理结果 |
| 家长为什么会走进那扇门 | 无奈、效果承诺、熟人介绍、把管教外包 |
| 恨怎么长成暴力 | 无力 → 归因 → 权力翻转 → 索取，附当事人自述 |
| 法律上发生了什么 | 故意伤害罪、七年、从宽情节、未追责的部分 |
| 只骂她会漏掉什么 | 送校零门槛、无对外通道、违规成本极低、回家无人接住 |
| 常见问题 | 合法性、监护人签字、里面能做什么、同类案件记录 |

## 关键词与命名

仓库名 `internet-addiction-camps` 用英文里长期被媒体使用的说法（internet addiction camps），对应中文搜索词**「戒网瘾学校」「山东科技防卫专修学院」「肇东弑母案」「16 岁少女弑母」**，页面标题把案件与机构名前置，正文覆盖「强制送校」「问题少年学校」「未成年人犯罪」等长尾。不追冷门词。

配套 `robots.txt`、`sitemap.xml`、`canonical`、`og:*`、`Article` + `FAQPage` 结构化数据，只按 Google / Bing 做，不针对百度做特殊处理。

## 文件结构

```
index.html                     中文源页（内联 CSS、时间线、JSON-LD）
am-i-a-good-parent/index.html  60 题自测页（仅中文，带源码按钮）
soft-boundary-quiz/index.html  边界自测页（仅中文，带源码按钮）
en/ ja/ ko/                    四语静态页（i18n_build.py 生成）
scripts/i18n-data.tsv          四语字典
scripts/i18n_build.py          静态页生成器
scripts/verify_i18n.py         四语校验 + 故障注入
scripts/verify-extras.py       自测页 / 推荐卡校验 + 故障注入
favicon.svg                    站点图标
robots.txt                     允许收录并指向 sitemap
sitemap.xml                    站点地图
.nojekyll                      关闭 GitHub Pages 的 Jekyll 处理
README*.md                     中 / 英 / 日 / 韩 四语说明
```

## 资料来源与免责

依据央视《今日说法》、央广网、新浪新闻、中国青年网等公开报道整理，文中当事人均为报道中的化名。页面不转载、不引用任何短视频内容，也不含视频来源标注。

## 授权

内容可自由转载，转载请注明来源链接。

## 友链

同一账号下的其他项目（有 GitHub Pages 的挂网页，没网页的挂仓库页），按建站时间从旧到新排列。

### 教程 · 工具 · 理财

- [投资理财五个公式笔记](https://github.com/dujeongil-galaxy/investment-formulas/blob/main/formulas.md)
- [Git 与 GitHub 中文教程](https://github.com/dujeongil-galaxy/git-github-tutorial)
- [Visa / Mastercard 多币种余额账本](https://dujeongil-galaxy.github.io/visa-mastercard-balance-ledger/)
- [Android 每日打卡提醒](https://github.com/dujeongil-galaxy/android-daily-checkin-reminder)
- [计算机网络入门教程](https://dujeongil-galaxy.github.io/computer-network-beginner-guide/)
- [Windows 安装原理](https://dujeongil-galaxy.github.io/windows-install-principle/)
- [hosts 文件科普](https://dujeongil-galaxy.github.io/hosts-file-explained/)

### 安全 · 维权 · 应急

- [隧道火灾怎么逃生](https://dujeongil-galaxy.github.io/tunnel-fire-escape/)
- [隧道 · 九十秒](https://dujeongil-galaxy.github.io/tunnel-fire-escape-sim/)
- [12321 投诉骚扰电话指南](https://dujeongil-galaxy.github.io/12321-complaint-guide/)
- [南京 2·23 高层火灾复盘](https://dujeongil-galaxy.github.io/nanjing-223-highrise-fire/)
- [车主年检维权指南](https://dujeongil-galaxy.github.io/baoli-nianjian-weiquan/)
- [手机被盗应急指南](https://dujeongil-galaxy.github.io/phone-stolen-emergency-guide/)
- [职业学校学生权益保护指南](https://dujeongil-galaxy.github.io/vocational-student-rights/)

### 社会事件 · 公共议题

- [莆田系医院名单查询](https://dujeongil-galaxy.github.io/putian-hospital-list/)
- [螃蟹有痛觉吗？](https://dujeongil-galaxy.github.io/crab-pain/)
- [两起恶性事件记录](https://dujeongil-galaxy.github.io/jp-attacks/)
- [师生冲突对比](https://dujeongil-galaxy.github.io/teacher-student-conflict-cases/)
- [家庭教育 · Switch 退货话题讨论](https://dujeongil-galaxy.github.io/parenting-switch-refund-debate/)
- [家庭教育 · 女儿勇敢自信话题](https://dujeongil-galaxy.github.io/daughter-brave-over-docile/)
- [吉首校园正当防卫案](https://dujeongil-galaxy.github.io/jishou-defense-case/)
- [医生该救谁](https://dujeongil-galaxy.github.io/doctor-and-the-accused/)
- [家庭教育 · 懂事孩子吃亏话题](https://dujeongil-galaxy.github.io/docile-kid-loses-out/)
- [深圳“网约车拒绝逆行”争议： 交警核查后的后续](https://dujeongil-galaxy.github.io/shenzhen-wrong-way-case/)
- [宗教治国与女性地位](https://dujeongil-galaxy.github.io/theocracy-and-women/)
- [HPV疫苗：家长签字拒绝后学校仍施压](https://dujeongil-galaxy.github.io/hpv-vaccine-school-pressure/)

### 数据 · 观察 · 随笔

- [车载 ETC 与 NOA 收费对比](https://dujeongil-galaxy.github.io/etc-fee-comparison/)
- [双休购 ShuangxiuGo](https://dujeongil-galaxy.github.io/shuangxiugou/)
- [婚恋数据溯源核查](https://dujeongil-galaxy.github.io/dating-data-factcheck/)
- [哈韩的一个理由](https://dujeongil-galaxy.github.io/why-i-like-korea/)
- [成都地铁 16 年](https://dujeongil-galaxy.github.io/chengdu-metro-16-years/)

### 站点入口

- [站点首页](https://dujeongil-galaxy.github.io/) —— 同一账号下所有项目的入口

## 推荐

VPN机场推荐：

https://47.112.97.173:8000/register?aff=v17mHNYv

备用线路：

https://43.129.78.33:8000/register?aff=v17mHNYv · https://74.82.196.10:8000/register?aff=v17mHNYv

点击[这里](https://github.com/dujeongil-galaxy)关注我的其他项目
