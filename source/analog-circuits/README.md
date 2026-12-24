<div dir="rtl">

# מקור הדף: מעגלים אנלוגיים (361.1.3661)

התיקייה הזו היא המקור היחיד של `analog-circuits.pdf`. כל עדכון לדף עושים כאן.

## איך הדף בנוי

הדף **לא** נבנה מ-HTML מאפס. הבסיס הוא PDF של 10 עמודים שהכין חבר, ומעליו מוסיפים שכבות:

- **תיבות חדשות או מורחבות:** נכתבות ב-HTML עם נוסחאות ב-KaTeX, ומודפסות ל-PDF שקוף שמונח על העמוד.
- **הזזת תיבות קיימות:** מוחקים אזור בעמוד ומציבים אותו מחדש במיקום אחר. כך מפנים מקום לתוספות.
- **תגי מספור לכל תיבה:** בפורמט `עמוד.מספר`.

**ה-PDF הבסיסי לא נמצא בריפו.** הסקריפטים מצפים לו בנתיב `/home/claude/pdfwork/orig.pdf`. בלעדיו אי אפשר לבנות את הדף מחדש.

## תלויות

- Google Chrome במצב headless, להדפסת HTML ל-PDF
- Node.js, עם `katex` ו-`@fontsource/heebo` ב-`/home/claude/pdfwork/web/node_modules`
- Python 3, עם `pymupdf` ו-`pypdf`

## נתיבים קבועים בקבצים

הקבצים הועלו בדיוק כמו שהם, והנתיבים בהם שייכים לסביבת העבודה שבה נבנו:

| נתיב | מה יש שם |
|---|---|
| `/home/claude/pdfwork/orig.pdf` | ה-PDF הבסיסי (`merge.py`) |
| `/home/claude/pdfwork/web/node_modules` | KaTeX והגופן Heebo (`render.js`, `common.css`, קובצי `*.src.html`) |
| `/home/claude/build` | תיקיית העבודה. הסקריפטים מריצים ממנה, וחלקם כותבים אליה |

כדי לבנות במקום אחר, צריך לעדכן את הנתיבים האלה.

## הקבצים

| קובץ | תפקיד |
|---|---|
| `common.css` | סגנון משותף לכל השכבות: גופן, גדלים, מסגרות וצבעים כמו במקור |
| `render.js` | ממיר `$...$` ו-`$$...$$` ל-KaTeX: `node render.js in.src.html out.html` |
| `p1.src.html` | עמ' 1: ההמרה ל-dB בתיבה 1.4 |
| `p1b.src.html` | עמ' 1: תיבה 1.1 המאוחדת (אות קטן מול אות גדול, שקול dc ושקול ac) |
| `p3.src.html` | עמ' 3: תיבה 3.7 (נקודת עבודה), שמחליפה את המקורית |
| `p4.src.html` | עמ' 4: תיבה 4.6 (Darlington) והסימון "קירוב*" |
| `p44.src.html` | עמ' 4: ההפניה לתיבה 1.1 בתוך 4.4 |
| `p5.src.html` | עמ' 5: תיבה 5.7 (זיהוי תצורות MOSFET, עם ציורים) |
| `ext/snips.py` | הטקסט של התוספות שמאריכות תיבות קיימות (1.4, 1.5, 5.1, 5.6, 6.3, 6.4, 10.3) |
| `ext/measure.py` | מודד את הגובה של כל תוספת ומכין דף מדידה |
| `ext/h.json` | הגבהים שנמדדו, וההזזות שנגזרו מהם |
| `ext/build_ext.py` | בונה את שכבת ההארכות ואת כותרות הפרקים בלי מספרים |
| `relayout_p1.py` | עמ' 1: מוחק את הטור הימני הישן ומעלה את תיבת ה-dB |
| `shift.py` | מזיז אזורים בעמוד כלפי מטה (עמ' 5, 6, 10) |
| `refs.py` | מחליף הפניות לפרקים בהפניות לתיבות (עמ' 4, 10) |
| `boxes.py` | מזהה את התיבות בכל עמוד ושומר אותן ב-`boxes.json` |
| `boxes.json` | מיקומי התיבות לפי סדר המספור. בעמודים 1, 5, 6 ו-10 עודכנו ידנית |
| `badges.py` | בונה את תגי המספור מתוך `boxes.json` |
| `merge.py`, `merge2.py`, `merge3.py` | מניחים שכבות על עמודים |
| `mapmd.py` | חד-פעמי: הוסיף את מספרי התיבות לכותרות של גרסת הטקסט. לא חלק מבניית ה-PDF |

## סדר הבנייה

מריצים מתוך `/home/claude/build`. בכל מקום שכתוב בו "chrome", הכוונה לפקודה הזו:

```
google-chrome --headless=new --no-sandbox --disable-gpu --no-pdf-header-footer --allow-file-access-from-files --print-to-pdf=OUT.pdf "file:///home/claude/build/IN.html"
```

1. **שכבות התיבות:** לכל `X` מתוך `p1`, `p1b`, `p3`, `p4`, `p44`, `p5` מריצים `node render.js X.src.html X.html`, ואז chrome מ-`X.html` אל `X_overlay.pdf`.
2. **בסיס:** `python3 merge.py base.pdf 0=p1_overlay.pdf 2=p3_overlay.pdf 3=p4_overlay.pdf 4=p5_overlay.pdf`
3. **עמ' 1:** `python3 relayout_p1.py base.pdf base2.pdf 309.4`
4. `python3 merge3.py base2.pdf base3.pdf 0=p1b_overlay.pdf 3=p44_overlay.pdf`
5. **הזזות:** `python3 shift.py base3.pdf base4.pdf '[[4,301.5,580.0,328.6,738.0,51.62],[5,15.5,296.0,373.0,706.5,50.87],[9,15.5,296.0,541.6,689.8,50.87]]'`
6. **הארכות וכותרות:** `python3 ext/build_ext.py`, אחריו `node render.js ext/ext.src.html ext/ext.html`, ואז chrome אל `ext/ext.pdf`. בסוף `python3 merge2.py base4.pdf ext/ext.pdf base5.pdf`.
7. **הפניות:** `python3 refs.py`, ואז chrome מ-`refs.html` אל `refs.pdf`. בסוף `python3 merge2.py base5.pdf refs.pdf base6.pdf`.
8. **מספור:** `python3 badges.py`, ואז chrome מ-`badges.html` אל `badges.pdf`. בסוף `python3 merge2.py base6.pdf badges.pdf analog-circuits.pdf`.

## כשמשנים משהו

- **הארכה של תיבה קיימת:** משנים את הטקסט ב-`ext/snips.py` ומריצים מדידה מחדש (`ext/measure.py`, ואז render ו-chrome על `ext/m.src.html`). אחר כך מעדכנים את `ext/h.json`. אם הגובה השתנה, צריך לעדכן גם את ההזזה המתאימה בשלב 5 ואת המיקומים ב-`boxes.json`.
- **הגבול התחתון של עמוד:** התוכן צריך להסתיים לפני y ≈ 818pt. **הדף מוגבל ל-10 עמודים.**
- **מספור התיבות:** בכל עמוד סופרים מלמעלה למטה, ובכל גובה מימין לשמאל. אם מוסיפים או מזיזים תיבה, מעדכנים את `boxes.json` ובונים מחדש את התגים.

</div>
