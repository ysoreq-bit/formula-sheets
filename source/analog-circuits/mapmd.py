import json, re, sys
boxes = json.load(open("boxes.json"))
md = open('/home/claude/דפי-עזר-מעגלים-אנלוגיים.md', encoding='utf8').read().split('\n')
def words(t):
    t = re.sub(r'[()":;,–\-★/]', ' ', t)
    return set(w for w in t.split() if len(w) > 1)
titles = []
for pg in sorted(boxes, key=int):
    for i, b in enumerate(boxes[pg], 1):
        titles.append((f"{pg}.{i}", words(b["title"]), b["title"]))
titles = [t for t in titles]
manual = {"10.3": "מלכודות נפוצות"}
used = {}
for li, line in enumerate(md):
    if line.startswith('### '):
        h = line[4:]
        hw = words(h)
        best = max(titles, key=lambda t: len(hw & t[1]) / (len(hw | t[1]) or 1))
        score = len(hw & best[1]) / (len(hw | best[1]) or 1)
        for k, v in manual.items():
            if v in h: best = (k, None, v); score = 1
        print(f"{li:4d} {score:.2f} {best[0]:5s} | {h[:55]}")

# apply
out = []
for li, line in enumerate(md):
    if line.startswith('### '):
        h = line[4:]
        if 'עם ראי זרם כעומס' in h:
            line = f'### 6.4 (המשך) · {h}'
        else:
            hw = words(h)
            best = max(titles, key=lambda t: len(hw & t[1]) / (len(hw | t[1]) or 1))
            num = "10.3" if 'מלכודות נפוצות' in h else best[0]
            line = f'### {num} · {h}'
    out.append(line)
s = '\n'.join(out)
s = s.replace('ראו את התיבה "זרם דרך שני טרנזיסטורים בשרשרת".', 'ראו תיבה 4.6.')
s = s.replace('להסבר המלא ראו את התיבה "זרם דרך שני טרנזיסטורים בשרשרת".', 'להסבר המלא ראו תיבה 4.6.')
s = s.replace('> **נוסחאות:** כתובות ב-LaTeX בין סימני `$`.', '> **נוסחאות:** כתובות ב-LaTeX בין סימני `$`.\n> **מספור תיבות:** כל תיבה ממוספרת לפי `עמוד.מספר`, כמו ב-PDF: בכל עמוד סופרים מלמעלה למטה, ובכל גובה מימין לשמאל. הפניות בין תיבות נעשות לפי המספר הזה.')
open('/home/claude/דפי-עזר-מעגלים-אנלוגיים.md', 'w', encoding='utf8').write(s)
