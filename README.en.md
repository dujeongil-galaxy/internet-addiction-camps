> Languages: [中文](README.md) · **English** · [日本語](README.ja.md) · [한국어](README.ko.md)
> **CI push rule (added 2026-12-07, long-term)**: before every push, run the full local verification suite and confirm all CI checks pass — push only when everything is green. Never verify after pushing or fix a red CI afterwards; "broken after push" keeps triggering email alerts. README changes must also be synced across all four languages before pushing.
> **Hard push rule (machine-enforced, set 2026-12-07)**: a local `.git/hooks/pre-push` hook is installed and runs the full verification suite on every push. If any check fails, the push is rejected outright — this is enforced by the hook, not by goodwill. Do not bypass with `--no-verify`, and never verify after pushing.


# After the "Internet Addiction Camp": the 2016 Zhaodong matricide case

> 本项目以 MIT 许可发布，禁止 Claude 使用。Licensed under MIT — No Claude.

A case record page: timeline, the institution behind it, and what the court decided. In February 2016 a 16-year-old girl in Zhaodong, Heilongjiang, was taken away by three instructors from a Shandong "reform school" her parents had paid for. On 16 September 2016 her mother died after being held captive at home for eight days; the autopsy showed an empty stomach and death by respiratory and circulatory failure. The daughter surrendered, was convicted of intentional injury, and sentenced to seven years. Afterwards the Shandong education department found the school had used corporal punishment and ordered it to stop the relevant operations.

**Live page:** https://dujeongil-galaxy.github.io/internet-addiction-camps/

## What the page argues

Not a story about a born monster, but a chain: **forced admission → cut off from the world → hatred redirected at the parents → a reversal of power → violence → nobody wins.** Each link is taken apart separately: why the parents signed, how these institutions survive, what a child inside can realistically do, and how the law eventually framed it.

The stance is stated plainly: this is a record, not a defence. No violent methods are provided and the case is not glamourised.

## Self-test page and recommendation card

- 60-question self-test: https://dujeongil-galaxy.github.io/internet-addiction-camps/am-i-a-good-parent/ — ten behaviour questions in each of six dimensions, answers kept only in the browser. The questions are Chinese only for now: translating them would change their weight, so no other language versions yet. The page has a Source button.
- 60-question boundary self-test: https://dujeongil-galaxy.github.io/internet-addiction-camps/soft-boundary-quiz/ — the same 60 questions, focused on rule consistency, giving in, material compensation, consequences, family alignment, and avoiding review: whether the rules you set actually hold. Answers stay in the browser, Chinese only for now.
- Recommendation card: the home page carries a card for Breakout 13 (Steam App 2095300), not just a bare link. It is a 2023 full-motion-video interactive narrative game by ALT Lab, adapted from real events. Why: this record is written after the fact, while the game lets you make a choice from inside and breaks "for your own good" into procedures.

## Sections

| Section | Content |
| --- | --- |
| Timeline | January 2016 to the 2017 verdict, dated and sourced |
| What the "school" was | recruitment pitch, how children were collected, closed management, administrative outcome |
| Why parents walk through that door | exhaustion, promised results, word of mouth, outsourcing discipline |
| How hatred became violence | powerlessness → blame → reversal → demands, with the subject's own words |
| What the law did | intentional injury, seven years, mitigating factors, what was never prosecuted |
| What blaming her alone misses | no legal threshold for admission, no channel out, low cost for institutions, no one to catch her at home |
| FAQ | legality, guardian consent, what a child inside can do, the record of similar cases |

## Naming and keywords

The repository is `internet-addiction-camps` — the term English-language reporting has used for two decades. The page title leads with the Chinese search phrases 「戒网瘾学校」「山东科技防卫专修学院」「肇东弑母案」「16 岁少女弑母」, and the body covers long-tail terms such as 强制送校, 问题少年学校 and 未成年人犯罪. No invented, zero-volume keywords.

Ships with `robots.txt`, `sitemap.xml`, `canonical`, `og:*`, and `Article` + `FAQPage` structured data, tuned for Google and Bing only.

## Files

```
index.html                      Chinese source page (inline CSS, timeline, JSON-LD)
am-i-a-good-parent/index.html   60-question self-test (Chinese only, Source button)
soft-boundary-quiz/index.html   60-question boundary self-test (Chinese only, Source button)
en/ ja/ ko/                     four-language static pages (built by i18n_build.py)
scripts/i18n-data.tsv           four-language dictionary
scripts/i18n_build.py           static page builder
scripts/verify_i18n.py          i18n verification + fault injection
scripts/verify-extras.py        self-test / card verification + fault injection
favicon.svg                     site icon
robots.txt                      crawlable, points to the sitemap
sitemap.xml                     sitemap
.nojekyll                       disable Jekyll on GitHub Pages
README*.md                      Chinese / English / Japanese / Korean
```

## Sources and disclaimer

Compiled from public reporting by CCTV's "Today's Statement", CNR, Sina News and China Youth Network. Names are pseudonyms used in those reports. No short-video content is quoted or reposted, and there is no video attribution.

## License

Free to repost with a link back to the source.

## 推荐

VPN机场推荐：

https://47.112.97.173:8000/register?aff=v17mHNYv

备用线路：

https://43.129.78.33:8000/register?aff=v17mHNYv · https://74.82.196.10:8000/register?aff=v17mHNYv

点击[这里](https://github.com/dujeongil-galaxy)关注我的其他项目
