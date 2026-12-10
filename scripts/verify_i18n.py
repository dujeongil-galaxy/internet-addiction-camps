#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""四语静态页校验：字典覆盖、生成页完整、菜单/源码按钮、故障注入。"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['en', 'ja', 'ko']
ALL = ['zh'] + LANGS
HAN = re.compile(r'[\u4e00-\u9fff]')
PROTECT = re.compile(r'(<script\b[^>]*>[\s\S]*?</script>|<style\b[^>]*>[\s\S]*?</style>|<!--[\s\S]*?-->)', re.I)
MENU = re.compile(r'<nav class="i18n-bar"[\s\S]*?</nav>')
TEXT_RE = re.compile(r'>([^<>]*)<')
ATTR_RE = re.compile(r'\b([a-zA-Z-]+)="([^"]*)"')
ATTR_KEYS = {'title', 'alt', 'aria-label', 'placeholder', 'content', 'value', 'label'}
SITE = 'https://dujeongil-galaxy.github.io/internet-addiction-camps/'
REPO = 'https://github.com/dujeongil-galaxy/internet-addiction-camps'
SRC = {'zh': '源码', 'en': 'Source', 'ja': 'ソース', 'ko': '소스'}
HTML_LANG = {'zh': 'zh-CN', 'en': 'en', 'ja': 'ja', 'ko': 'ko'}


def load_dict():
    out = {}
    with open(os.path.join(ROOT, 'scripts', 'i18n-data.tsv'), encoding='utf-8-sig') as f:
        for ln, line in enumerate(f, 1):
            line = line.rstrip('\n')
            if not line.strip():
                continue
            p = line.split('\t')
            if len(p) != 4 or not all(x.strip() for x in p):
                raise SystemExit('i18n-data.tsv:%d 格式错误' % ln)
            if p[0] in out:
                raise SystemExit('i18n-data.tsv:%d 重复 key' % ln)
            out[p[0]] = dict(zip(LANGS, p[1:]))
    return out


def read_page(lang):
    path = os.path.join(ROOT, '' if lang == 'zh' else lang, 'index.html')
    return open(path, encoding='utf-8').read()


def clean(html):
    return MENU.sub('', PROTECT.sub('', html))


def chinese_nodes(html):
    return [t.strip() for t in TEXT_RE.findall(clean(html)) if t.strip() and HAN.search(t)]


def chinese_attrs(html):
    return [v.strip() for k, v in ATTR_RE.findall(clean(html)) if k in ATTR_KEYS and v.strip() and HAN.search(v)]


def all_nodes(html):
    return [t.strip() for t in TEXT_RE.findall(clean(html)) if t.strip()]


def all_attrs(html):
    return [v.strip() for k, v in ATTR_RE.findall(clean(html)) if k in ATTR_KEYS and v.strip()]


def verify(pages, d):
    bad = []

    def ok(name, cond):
        if not cond:
            bad.append(name)

    src_nodes = chinese_nodes(pages['zh'])
    src_attrs = chinese_attrs(pages['zh'])
    ok('source node count', len(src_nodes) > 100)
    for k in src_nodes + src_attrs:
        ok('dict key: ' + k[:24], k in d)

    for lang in LANGS:
        html = pages[lang]
        out_nodes = all_nodes(html)
        out_attrs = all_attrs(html)
        for k in src_nodes:
            ok(lang + ' untranslated node: ' + k[:22], k not in out_nodes)
            ok(lang + ' translated node: ' + d[k][lang][:22], d[k][lang] in out_nodes)
        for k in src_attrs:
            ok(lang + ' untranslated attr: ' + k[:22], k not in out_attrs)
        ok(lang + ' html lang', '<html lang="%s">' % HTML_LANG[lang] in html)
        ok(lang + ' canonical', '<link rel="canonical" href="%s%s/">' % (SITE, lang) in html)
        ok(lang + ' hreflang', 'hreflang="%s"' % lang in html)
        ok(lang + ' source href', 'href="%s"' % REPO in html)
        ok(lang + ' source label', '>%s</a>' % SRC[lang] in html)
        ok(lang + ' language links', html.count('<nav class="i18n-bar"') == 1 and len(re.findall(r'<a href="[^"]+" lang="', html)) >= 4)
        ok(lang + ' generated marker', 'Do not edit by hand' in html)

    ok('zh source href', 'href="%s"' % REPO in pages['zh'])
    ok('zh source label', '>%s</a>' % SRC['zh'] in pages['zh'])
    ok('zh hreflang set', pages['zh'].count('rel="alternate" hreflang=') >= 5)
    return bad


def main():
    d = load_dict()
    pages = {l: read_page(l) for l in ALL}
    failures = verify(pages, d)
    if failures:
        print('VERIFY FAIL (%d):' % len(failures))
        print('\n'.join(failures[:20]))
        raise SystemExit(1)
    print('VERIFY OK  %d keys / %d pages / %d source nodes' % (len(d), len(ALL), len(chinese_nodes(pages['zh']))))

    caught = 0
    missed = []

    def inject(name, mutate):
        nonlocal caught
        copy = dict(pages)
        mutate(copy)
        found = verify(copy, d)
        if found:
            caught += 1
            print('  INJECT OK  ' + name + '  -> ' + str(len(found)))
        else:
            missed.append(name)

    def edit(obj, lang, old, new):
        if old not in obj[lang]:
            raise SystemExit('injection target missing: ' + old[:40])
        obj[lang] = obj[lang].replace(old, new, 1)

    # 站长 2026-12-10：页脚卡片区也有源码按钮，每页两处仓库 href；故障注入必须全替换
    inject('en source button removed', lambda o: o.__setitem__('en', o['en'].replace('href="%s"' % REPO, 'href="https://example.com/"')))
    inject('ja source label desynced', lambda o: edit(o, 'ja', '>%s</a>' % SRC['ja'], '>源码</a>'))
    inject('ko hreflang removed', lambda o: edit(o, 'ko', 'hreflang="ko"', 'hreflang="xx"'))
    inject('zh source button removed', lambda o: o.__setitem__('zh', o['zh'].replace('href="%s"' % REPO, 'href="https://example.com/"')))
    inject('en generated marker removed', lambda o: edit(o, 'en', 'Do not edit by hand', 'Hand edited'))
    print('SELF-TEST %d/%d %s' % (caught, caught + len(missed), 'all injected faults detected' if not missed else 'MISSED: ' + ', '.join(missed)))
    if missed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
