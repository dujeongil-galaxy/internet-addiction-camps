#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""60 题自测页与《飞越13号房》推荐卡校验（含故障注入）。"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/dujeongil-galaxy/internet-addiction-camps'
STEAM = 'https://store.steampowered.com/app/2095300/13/'
QUIZ_LINK = 'href="am-i-a-good-parent/"'
GAME = {
    'zh': '飞越13号房',
    'en': 'Breakout 13',
    'ja': 'ブレイクアウト13',
    'ko': '브레이크아웃 13',
}
WHY = {
    'zh': '为什么推荐：',
    'en': 'Why recommend it:',
    'ja': 'おすすめする理由：',
    'ko': '추천하는 이유:',
}
QUIZ_CTA = {
    'zh': '开始自测 →',
    'en': 'Start the self-test →',
    'ja': 'セルフテストを始める →',
    'ko': '자기 점검 시작 →',
}


def read(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return f.read()


def pages():
    out = {'quiz': read('am-i-a-good-parent/index.html')}
    out['zh'] = read('index.html')
    for lang in ('en', 'ja', 'ko'):
        out[lang] = read(os.path.join(lang, 'index.html'))
    return out


def verify(p):
    bad = []

    def ok(name, cond):
        if not cond:
            bad.append(name)

    q = p['quiz']
    ok('quiz 60 questions', len(re.findall(r'\{d:"', q)) == 60)
    ok('quiz source href', '<a class="src" href="%s"' % REPO in q)
    ok('quiz source label', '>源码</a>' in q)
    ok('quiz chinese-only notice', '题目暂只提供中文版' in q)
    ok('quiz back link', 'href="../"' in q)
    for lang in ('en', 'ja', 'ko'):
        ok('quiz has no translated page: ' + lang,
           not os.path.exists(os.path.join(ROOT, 'am-i-a-good-parent', lang, 'index.html')))

    for lang in ('zh', 'en', 'ja', 'ko'):
        html = p[lang]
        ok(lang + ' quiz link', QUIZ_LINK in html)
        ok(lang + ' steam link', STEAM in html)
        ok(lang + ' game title', GAME[lang] in html)
        ok(lang + ' why-recommend text', WHY[lang] in html)
        ok(lang + ' quiz cta', QUIZ_CTA[lang] in html)
    return bad


def main():
    p = pages()
    bad = verify(p)
    if bad:
        print('VERIFY FAIL (%d):' % len(bad))
        print('\n'.join(bad[:20]))
        raise SystemExit(1)
    print('VERIFY OK  quiz 60Q + source button / 4 language cards / Steam 2095300')

    caught = 0
    missed = []

    def inject(name, lang, old, new):
        nonlocal caught
        copy = dict(p)
        if old not in copy[lang]:
            raise SystemExit('injection target missing: ' + old[:50])
        copy[lang] = copy[lang].replace(old, new, 1)
        found = verify(copy)
        if found:
            caught += 1
            print('  INJECT OK  ' + name + '  -> ' + str(len(found)))
        else:
            missed.append(name)

    inject('quiz source button removed', 'quiz', '<a class="src" href="%s"' % REPO, '<a class="src" href="https://example.com/"')
    inject('quiz question removed', 'quiz', '{d:"emo"', '{d_:"emo"')
    inject('en steam link wrong', 'en', 'app/2095300', 'app/0000000')
    inject('ja game title desynced', 'ja', GAME['ja'], '飞越13号房')
    inject('ko quiz link removed', 'ko', QUIZ_LINK, 'href="#"')
    inject('zh why text removed', 'zh', WHY['zh'], '补充：')
    print('SELF-TEST %d/%d %s' % (caught, caught + len(missed),
                                  'all injected faults detected' if not missed else 'MISSED: ' + ', '.join(missed)))
    if missed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
