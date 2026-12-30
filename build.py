# -*- coding: utf-8 -*-
"""Сборка статической витрины «Кешбэк-гид» из cards.json + links.json."""
import html, json, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
cards = json.load(open(os.path.join(BASE, "cards.json"), encoding="utf-8"))
links_path = os.path.join(BASE, "..", "links.json")
links = json.load(open(links_path, encoding="utf-8")) if os.path.exists(links_path) else {}

existing_html_path = os.path.join(BASE, "index.html")
existing_hrefs = {}
if os.path.exists(existing_html_path):
    existing_html = open(existing_html_path, encoding="utf-8").read()
    for m in re.finditer(r'data-oid="(\d+)"[^>]*href="([^"]+)"|href="([^"]+)"[^>]*data-oid="(\d+)"', existing_html):
        oid = m.group(1) or m.group(4)
        href = html.unescape(m.group(2) or m.group(3))
        if oid and href:
            existing_hrefs[oid] = href

TAGS = [
    ("all", "Все"),
    ("кешбэк", "Кэшбэк"),
    ("семья", "Семье"),
    ("молодёжь", "Молодым"),
    ("путешествия", "Путешествия"),
    ("премиум", "Премиум"),
    ("вклады", "Вклады"),
]

def slugify(text: str) -> str:
    table = {
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh", "з": "z",
        "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r",
        "с": "s", "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "c", "ч": "ch", "ш": "sh", "щ": "sch",
        "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    }
    out = "".join(table.get(ch, ch) for ch in text.lower())
    out = re.sub(r"[^a-z0-9]+", "-", out).strip("-")
    return out or "bank"


def build_url(card_id: str) -> str:
    link = links.get(card_id, "")
    if link:
        sep = "&" if "?" in link else "?"
        return f"{link}{sep}sub1=keksbek-gid&sub2={card_id}&sub3=card&sub4=seo&sub5=index"
    return existing_hrefs.get(card_id, "#")

def card_html(c: dict) -> str:
    cid = str(c["id"])
    url = build_url(cid)
    benefits = c.get("benefits") or c.get("bullets") or []
    condition = c.get("condition") or c.get("cond") or ""
    caveat = c.get("caveat")

    benefits_li = "".join(f"<li>{html.escape(b)}</li>" for b in benefits)
    tags_attr = f'data-tag="{html.escape(" ".join(c["tags"]))}" data-bank="{slugify(c["bank"])}"'
    initial = html.escape(c["bank"][:1])

    caveat_html = ""
    if caveat:
        caveat_html = (
            f'\n  <div class="caveat"><b>Важно знать:</b> {html.escape(caveat)}</div>'
        )

    return (
        f'<article class="card" id="card-{cid}" data-id="{cid}" {tags_attr}>\n'
        f'  <div class="card-top"><span class="logo">{initial}</span><span class="bank">{html.escape(c["bank"])}</span></div>\n'
        f'  <h3>{html.escape(c["name"])}</h3>\n'
        f'  <div class="block-label">Что вы получаете</div>\n'
        f'  <ul class="benefits">{benefits_li}</ul>\n'
        f'  <div class="cond"><b>Что нужно сделать:</b> {html.escape(condition)}</div>'
        f'{caveat_html}\n'
        f'  <a class="cta" href="{html.escape(url)}" target="_blank" rel="nofollow noopener sponsored" data-oid="{cid}">Оформить <span>→</span></a>\n'
        f'</article>'
    )

cards_html = "\n".join(card_html(c) for c in cards["cards"])

from collections import Counter
_bank_counts = Counter(c["bank"] for c in cards["cards"])
_bank_names = sorted(_bank_counts, key=lambda b: (-_bank_counts[b], b))
banks_html = '<option value="all">Все банки</option>' + "".join(
    '<option value="%s">%s</option>' % (slugify(b), html.escape(b)) for b in _bank_names
)
filters_html = "".join(
    '<button class="chip%s" role="tab" aria-selected="%s" data-filter="%s">%s</button>'
    % (" active" if k == "all" else "", "true" if k == "all" else "false", k, t)
    for k, t in TAGS
)
updated = html.escape(cards.get("updated", "29.12.2026"))

page = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Дебетовые карты и вклады: сравнение условий на {updated}</title>
<meta name="description" content="Сравнение дебетовых карт и вкладов банков РФ: что вы получаете, какое условие нужно выполнить и какие есть ограничения. Данные на {updated}.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="/">Кешбэк<span>‑гид</span></a>
  <nav><a href="#start">С чего начать</a><a href="#cards">Предложения</a><a href="#faq">Вопросы</a></nav>
</header>

<main>
<section class="hero">
  <p class="eyebrow">Данные банков на {updated} · __COUNT__ предложений</p>
  <h1>Дебетовые карты и вклады:<br>сравнение условий на {updated}</h1>
  <p class="lead">Спокойное сравнение карт и вкладов РФ по фактам из карточек: что вы получаете, какое условие нужно выполнить и есть ли ограничения у банка.</p>
</section>

<section id="start" class="start">
  <h2>С чего начать</h2>
  <ol class="steps">
    <li><strong>Выберите категорию</strong> — отфильтруйте карты или вклады под свои траты и срок.</li>
    <li><strong>Проверьте условие и ограничение</strong> — посмотрите «Что нужно сделать» и блок «Важно знать» (если он есть).</li>
    <li><strong>Перейдите в банк</strong> — нажмите «Оформить» и сверьте актуальный тариф перед заявкой.</li>
  </ol>
</section>

<section id="cards">
  <div class="filterbar">
    <div class="chips" role="tablist" aria-label="Категории предложений">__FILTERS__</div>
    <div class="bankwrap">
      <label class="sr-only" for="bankFilter">Банк</label>
      <select id="bankFilter" aria-label="Банк">__BANKS__</select>
    </div>
  </div>
  <p class="results" id="results" aria-live="polite">Показано: __COUNT__ из __COUNT__</p>
  <div class="grid" id="grid">
__CARDS__
  </div>
</section>

<section id="how" class="how">
  <h2>Как выбрать без лишних потерь</h2>
  <div class="how-grid">
    <div><h4>1. Смотрите на свои траты</h4><p>Кешбэк работает, когда категории совпадают с регулярными покупками, а не с разовыми акциями.</p></div>
    <div><h4>2. Проверяйте обслуживание</h4><p>Учитывайте стоимость карты и подписок после первого периода пользования.</p></div>
    <div><h4>3. Учитывайте «Что нужно сделать»</h4><p>Банки засчитывают бонус только после целевого действия — например, покупки, а не перевода.</p></div>
    <div><h4>4. Сверяйте статус клиента</h4><p>Многие приветственные условия действуют только для новых клиентов или при отсутствии продуктов банка.</p></div>
  </div>
  <p class="more">Подробнее в статьях: <a href="guides/debetovye-karty-kak-vybrat.html">как выбрать дебетовую карту</a> и <a href="guides/vklady-nakopitelnye-scheta-chto-vybrat.html">вклады или накопительный счёт</a>.</p>
</section>

<section id="faq" class="faq">
  <h2>Вопросы</h2>
  <details><summary>Вы берёте деньги за размещение?</summary><p>Нет. Мы получаем комиссию за оформление по нашим ссылкам — это не меняет для вас условия банка и цену продукта.</p></details>
  <details><summary>Почему у карты указано «Что нужно сделать»?</summary><p>Это условие банка для начисления бонуса или кешбэка. Если его не выполнить, предложение могут не засчитать.</p></details>
  <details><summary>Это индивидуальная финансовая рекомендация?</summary><p>Нет. Материал не является индивидуальной финансовой рекомендацией или офертой. Перед оформлением проверяйте тарифы на сайте банка.</p></details>
  <details><summary>Почему вкладов меньше, чем всех банков на рынке?</summary><p>В витрине представлены предложения, доступные в партнёрских программах на дату обновления {updated}.</p></details>
</section>
</main>

<footer>
  <p>© 2026 Кешбэк-гид · Данные обновлены {updated} · Материал не является индивидуальной финансовой рекомендацией или публичной офертой.</p>
  <p>Мы получаем комиссию за оформление по нашим ссылкам, это не меняет для вас условия банка.</p>
</footer>

<button class="to-top" type="button" aria-label="Наверх" title="Наверх"><svg class="to-top-icon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M12 19V5M12 5l-6 6M12 5l6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>

<script src="app.js"></script>
</body>
</html>
'''

page = (
    page.replace("__CARDS__", cards_html)
    .replace("__FILTERS__", filters_html)
    .replace("__COUNT__", str(len(cards["cards"])))
    .replace("__BANKS__", banks_html)
)
open(existing_html_path, "w", encoding="utf-8").write(page)
print(
    "built index.html:",
    len(cards["cards"]),
    "cards; links.json matches:",
    sum(1 for c in cards["cards"] if str(c["id"]) in links),
)