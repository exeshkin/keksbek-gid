# -*- coding: utf-8 -*-
"""Сборка статической витрины «Кешбэк-гид» из cards.json + links.json."""
import json, os, html

BASE = os.path.dirname(os.path.abspath(__file__))
cards = json.load(open(os.path.join(BASE, "cards.json"), encoding="utf-8"))
links = json.load(open(os.path.join(BASE, "..", "links.json"), encoding="utf-8")) if os.path.exists(os.path.join(BASE, "..", "links.json")) else {}

TAGS = [("all", "Все"), ("кешбэк", "Кэшбэк"), ("семья", "Семье"), ("молодёжь", "Молодым"), ("путешествия", "Путешествия"), ("премиум", "Премиум"), ("вклады", "Вклады")]

def card_html(c):
    link = links.get(c["id"], "")
    url = link + ("&" if "?" in link else "?") + "sub1=keksbek-gid&sub2=%s&sub3=card&sub4=seo&sub5=index" % c["id"]
    bullets = "".join("<li>%s</li>" % html.escape(b) for b in c["bullets"])
    tags = " ".join('data-tag="%s"' % t for t in c["tags"])
    initial = html.escape(c["bank"][:1])
    return f'''<article class="card" id="card-{c["id"]}" data-id="{c["id"]}" {tags}>
  <div class="card-top"><span class="logo">{initial}</span><span class="bank">{html.escape(c["bank"])}</span></div>
  <h3>{html.escape(c["name"])}</h3>
  <ul>{bullets}</ul>
  <div class="cond"><b>Что сделать:</b> {html.escape(c["cond"])}</div>
  <a class="cta" href="{html.escape(url)}" target="_blank" rel="nofollow noopener sponsored" data-oid="{c["id"]}">Оформить <span>→</span></a>
</article>'''

cards_html = "\n".join(card_html(c) for c in cards["cards"])
filters_html = "".join('<button class="chip%s" data-filter="%s">%s</button>' % (" active" if k == "all" else "", k, t) for k, t in TAGS)

page = '''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Дебетовые карты и вклады 2026: кешбэк, условия, что выбрать</title>
<meta name="description" content="Сравнение дебетовых карт и вкладов банков РФ: кешбэк, обслуживание и что нужно сделать, чтобы получить бонус. Актуально на 29.12.2026.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="/">Кешбэк<span>‑гид</span></a>
  <nav><a href="#cards">Карты и вклады</a><a href="#how">Как выбрать</a><a href="#faq">Вопросы</a></nav>
</header>

<main>
<section class="hero">
  <p class="eyebrow">Данные банков на 29.12.2026 · __COUNT__ предложений</p>
  <h1>Дебетовые карты и вклады:<br>что выбрать под свою задачу</h1>
  <p class="lead">Собрали в одном месте условия, кешбэк и требования банков — без рекламных обещаний «до 100%». Для каждой карты пишем, что именно нужно сделать, чтобы бонус начислили.</p>
</section>

<section id="cards">
  <div class="chips" role="tablist">__FILTERS__</div>
  <div class="grid" id="grid">
__CARDS__
  </div>
</section>

<section id="how" class="how">
  <h2>Как выбрать</h2>
  <div class="how-grid">
    <div><h4>1. Смотрите на свои траты</h4><p>Кешбэк выгоден, когда категории совпадают с тем, куда вы и так тратите каждый месяц. Иначе карта превращается в закрытый счёт.</p></div>
    <div><h4>2. Проверяйте цену обслуживания</h4><p>Часть карт бесплатна всегда, часть — только с подпиской или при выполнении условий банка. Читайте, что будет после первого года.</p></div>
    <div><h4>3. Учитывайте «условие бонуса»</h4><p>У каждой карты в блоке «Что сделать» написано, какая покупка нужна банку. Это не наша прихоть — от этой операции зависит, засчитают ли предложение вообще.</p></div>
    <div><h4>4. Не открывайте всё сразу</h4><p>Банки смотрят, сколько продуктов у вас уже есть. Одна карта, которой вы реально пользуетесь, полезнее пяти оформленных «на всякий случай».</p></div>
  </div>
  <p class="more">Подробнее в статьях: <a href="guides/debetovye-karty-kak-vybrat.html">как выбрать дебетовую карту</a> и <a href="guides/vklady-nakopitelnye-scheta-chto-vybrat.html">вклады или накопительный счёт</a>.</p>
</section>

<section id="faq" class="faq">
  <h2>Вопросы</h2>
  <details><summary>Вы берёте деньги за размещение?</summary><p>Нет. Мы получаем комиссию от банка за оформление по нашей ссылке — при этом условия для вас не меняются, а цена для клиента та же, что и на сайте банка.</p></details>
  <details><summary>Почему у карты указано «Что сделать»?</summary><p>Это условие банка для начисления бонуса клиенту. Если его не выполнить, банк может не начислить кешбэк или бонус — например, требуется покупка, а не перевод.</p></details>
  <details><summary>Это финансовая рекомендация?</summary><p>Нет. Мы сравниваем публичные условия и не учитываем вашу ситуацию. Перед оформлением сверяйтесь с тарифами на сайте банка: условия могут меняться.</p></details>
  <details><summary>Почему карт по «вкладам» меньше, чем у банков?</summary><p>Мы показываем только те вклады, которые есть в партнёрских программах на дату обновления. Список обновляется по мере появления новых предложений.</p></details>
</section>
</main>

<footer>
  <p>© 2026 Кешбэк-гид · Данные обновлены 29.12.2026 · Материал не является публичной офертой или инвестиционной рекомендацией. Условия банков проверяйте перед оформлением.</p>
  <p>Сайт работает на партнёрских ссылках. Мы можем получать вознаграждение за оформление карт и вкладов, это не влияет на цену для вас.</p>
</footer>

<script src="app.js"></script>
</body>
</html>
'''
page = page.replace("__CARDS__", cards_html).replace("__FILTERS__", filters_html).replace("__COUNT__", str(len(cards["cards"])))
open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(page)
print("built index.html:", len(cards["cards"]), "cards; links found:", sum(1 for c in cards["cards"] if c["id"] in links))
