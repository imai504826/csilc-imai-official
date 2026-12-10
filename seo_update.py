import sys, re
sys.stdout.reconfigure(encoding='utf-8')

BASE = 'https://sr-imai-office.com'
SITE = '今井久一郎 社会保険労務士事務所'
IMG  = BASE + '/images/CSI%26LC%20IMAI%E3%81%AE%E3%83%AD%E3%82%B4%EF%BC%92.png'

pages = [
    ('index.html',
     BASE + '/',
     '今井久一郎 社会保険労務士事務所 DX支援・勤怠システム導入支援',
     '千葉市美浜区の今井久一郎 社会保険労務士事務所。労働保険・社会保険手続き、IT・DXを活用した勤怠管理・業務効率化をサポートします。',
     'website', False, 'top'),
    ('services.html',
     BASE + '/services.html',
     '3つの柱 | 今井久一郎 社会保険労務士事務所',
     '当事務所が掲げる3つの柱。①労務の適正化・助成金、②システムによる効率化、③労働・社会保険手続き代行について詳しくご説明します。千葉市美浜区。',
     'website', False, 'service'),
    ('serviceAbaut.html',
     BASE + '/serviceAbaut.html',
     'サービス内容 | 今井久一郎 社会保険労務士事務所',
     'システム導入コンサル、労働保険・雇用保険・社会保険手続き、就業規則・給与計算など対応業務の一覧。千葉市美浜区の社会保険労務士事務所。',
     'website', False, 'service'),
    ('price.html',
     BASE + '/price.html',
     '料金案内 | 今井久一郎 社会保険労務士事務所',
     '今井久一郎 社会保険労務士事務所の料金案内。顧問契約（労務顧問・事務代行・給与計算）の月額費用と、スポット業務の報酬一覧をご確認いただけます。',
     'website', False, 'service'),
    ('kintaiservice.html',
     BASE + '/kintaiservice.html',
     '勤怠システム導入支援 | 今井久一郎 社会保険労務士事務所',
     '勤怠管理システム導入支援の専門社労士。クラウド勤怠・給与システムの選定から導入・運用まで20年以上の経験でサポート。千葉県千葉市美浜区。',
     'website', False, 'service'),
    ('about.html',
     BASE + '/about.html',
     '事務所紹介 | 今井久一郎 社会保険労務士事務所',
     '千葉市美浜区の今井久一郎 社会保険労務士事務所。特定社会保険労務士・勤怠システム開発20年以上の代表が運営するSRPⅡ認証事務所。',
     'website', False, 'local'),
    ('contact.html',
     BASE + '/contact.html',
     'お問い合わせ | 今井久一郎 社会保険労務士事務所',
     '今井久一郎 社会保険労務士事務所へのお問い合わせ。労務相談・社会保険手続き・勤怠システム導入支援のご相談を承ります。初回相談無料。',
     'website', False, 'none'),
    ('privacy.html',
     BASE + '/privacy.html',
     '個人情報保護方針 | 今井久一郎 社会保険労務士事務所',
     '今井久一郎 社会保険労務士事務所の個人情報保護方針。SRPⅡ認証に基づく個人情報の適正管理についてご説明します。',
     'website', True, 'none'),
    ('blog/index.html',
     BASE + '/blog/',
     'コラム一覧 | 今井久一郎 社会保険労務士事務所',
     '社会保険労務士・元SEの今井久一郎が、労務管理・勤怠システム・助成金・法改正情報をわかりやすく解説するコラム一覧。',
     'website', False, 'none'),
]

blog_articles = [
    ('blog/36kyotei-guide.html',           '2026-06-15'),
    ('blog/kinmu-system-guide.html',        '2026-06-10'),
    ('blog/josekin-2026.html',              '2026-06-01'),
    ('blog/shakaihoken-2026.html',          '2026-05-20'),
    ('blog/shugyo-kisoku-guide.html',       '2026-05-10'),
    ('blog/fukugyo-roudoujikan.html',       '2026-06-20'),
    ('blog/hokenryo-chosei.html',           '2026-06-25'),
    ('blog/romu-dx-roadmap.html',           '2026-07-02'),
    ('blog/santei-kiso-todoke-2026.html',   '2026-07-07'),
    ('blog/career-up-josekin-r8.html',      '2026-07-14'),
    ('blog/doitsu-chingin-2026.html',       '2026-07-30'),
    ('blog/37-egov-gbizid-guide.html',      '2026-08-12'),
    ('blog/saitei-chingin-2026.html',       '2026-09-08'),
    ('blog/gyomu-bunseki-dankai_2.html',    '2026-10-13'),
    ('blog/kintai-youkyu-seiri.html',       '2026-11-11'),
]

def local_biz_jsonld():
    return (
        '    <script type="application/ld+json">\n'
        '    {\n'
        '      "@context": "https://schema.org",\n'
        '      "@type": "ProfessionalService",\n'
        '      "name": "今井久一郎 社会保険労務士事務所",\n'
        '      "alternateName": "CSI&LC IMAI",\n'
        '      "url": "https://sr-imai-office.com",\n'
        f'      "logo": "{IMG}",\n'
        '      "description": "千葉市美浜区の社会保険労務士事務所。労務管理・勤怠システム導入支援を専門とする特定社会保険労務士事務所。SRPⅡ認証。",\n'
        '      "address": {\n'
        '        "@type": "PostalAddress",\n'
        '        "addressLocality": "千葉市美浜区",\n'
        '        "addressRegion": "千葉県",\n'
        '        "addressCountry": "JP"\n'
        '      },\n'
        '      "areaServed": {"@type": "State", "name": "千葉県"},\n'
        '      "priceRange": "\\u00a5\\u00a5",\n'
        '      "openingHoursSpecification": {\n'
        '        "@type": "OpeningHoursSpecification",\n'
        '        "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],\n'
        '        "opens": "09:00",\n'
        '        "closes": "18:00"\n'
        '      }\n'
        '    }\n'
        '    </script>\n'
    )

def article_jsonld(title, desc, url, date):
    t = title.replace('"', "'")
    d = desc[:100].replace('"', "'")
    return (
        '    <script type="application/ld+json">\n'
        '    {\n'
        '      "@context": "https://schema.org",\n'
        '      "@type": "Article",\n'
        f'      "headline": "{t}",\n'
        f'      "description": "{d}",\n'
        f'      "url": "{url}",\n'
        f'      "mainEntityOfPage": "{url}",\n'
        f'      "datePublished": "{date}",\n'
        f'      "dateModified": "{date}",\n'
        '      "author": {\n'
        '        "@type": "Person",\n'
        '        "name": "今井 久一郎",\n'
        '        "jobTitle": "特定社会保険労務士"\n'
        '      },\n'
        '      "publisher": {\n'
        '        "@type": "Organization",\n'
        f'        "name": "{SITE}",\n'
        '        "logo": {\n'
        '          "@type": "ImageObject",\n'
        f'          "url": "{IMG}"\n'
        '        }\n'
        '      }\n'
        '    }\n'
        '    </script>\n'
    )

def process_page(filepath, url, title, desc, og_type, noindex, jsonld_type):
    with open(filepath, encoding='utf-8') as f:
        content = f.read()

    robots_val = 'noindex, follow' if noindex else 'index, follow'
    seo_lines = []

    if 'name="description"' not in content:
        seo_lines.append(f'    <meta name="description" content="{desc}">')

    if 'name="robots"' not in content:
        seo_lines.append(f'    <meta name="robots" content="{robots_val}">')

    if 'property="og:type"' not in content:
        seo_lines.append(f'    <meta property="og:type" content="{og_type}">')
        seo_lines.append(f'    <meta property="og:site_name" content="{SITE}">')
        seo_lines.append(f'    <meta property="og:url" content="{url}">')
        seo_lines.append(f'    <meta property="og:title" content="{title}">')
        seo_lines.append(f'    <meta property="og:description" content="{desc}">')
        seo_lines.append(f'    <meta property="og:image" content="{IMG}">')
        seo_lines.append(f'    <meta name="twitter:card" content="summary">')
        seo_lines.append(f'    <meta name="twitter:title" content="{title}">')
        seo_lines.append(f'    <meta name="twitter:description" content="{desc}">')

    jsonld_block = ''
    if jsonld_type in ('top', 'local') and 'ProfessionalService' not in content:
        jsonld_block = local_biz_jsonld()

    if not seo_lines and not jsonld_block:
        print(f'SKIP: {filepath}')
        return

    insert = ''
    if seo_lines:
        insert += '\n'.join(seo_lines) + '\n'
    if jsonld_block:
        insert += jsonld_block

    new_content = content.replace('</head>', insert + '</head>', 1)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f'OK: {filepath}')

def process_article(filepath, pub_date):
    with open(filepath, encoding='utf-8') as f:
        content = f.read()

    title_m = re.search(r'<title>(.*?)</title>', content)
    desc_m  = re.search(r'<meta name="description" content="(.*?)"', content)
    canon_m = re.search(r'<link rel="canonical" href="(.*?)"', content)

    title = title_m.group(1) if title_m else ''
    desc  = desc_m.group(1)  if desc_m  else ''
    url   = canon_m.group(1) if canon_m else ''

    seo_lines = []
    if 'name="robots"' not in content:
        seo_lines.append('    <meta name="robots" content="index, follow">')

    if 'property="og:type"' not in content:
        d150 = desc[:150]
        seo_lines.append(f'    <meta property="og:type" content="article">')
        seo_lines.append(f'    <meta property="og:site_name" content="{SITE}">')
        seo_lines.append(f'    <meta property="og:url" content="{url}">')
        seo_lines.append(f'    <meta property="og:title" content="{title}">')
        seo_lines.append(f'    <meta property="og:description" content="{d150}">')
        seo_lines.append(f'    <meta property="og:image" content="{IMG}">')
        seo_lines.append(f'    <meta name="twitter:card" content="summary">')
        seo_lines.append(f'    <meta name="twitter:title" content="{title}">')
        seo_lines.append(f'    <meta name="twitter:description" content="{d150}">')

    jsonld_block = ''
    if '"Article"' not in content and title and desc and url:
        jsonld_block = article_jsonld(title, desc, url, pub_date)

    if not seo_lines and not jsonld_block:
        print(f'SKIP: {filepath}')
        return

    insert = ''
    if seo_lines:
        insert += '\n'.join(seo_lines) + '\n'
    if jsonld_block:
        insert += jsonld_block

    new_content = content.replace('</head>', insert + '</head>', 1)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f'OK: {filepath}')

for args in pages:
    process_page(*args)

for filepath, pub_date in blog_articles:
    process_article(filepath, pub_date)

print('\nAll done.')
