"""site/ の仕上げ：プライバシーポリシーと404ページを作り、全ページのタイトル・説明文・言語切替・フッターをそろえる。
順番: package.py → finish.py → seo.py"""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent / "site"
SITE = {"ja": "手続きナビ", "id": "Tetsuzuki Navi"}
OTHER = {"ja": "id", "id": "ja"}
FOOT = {
 "ja": [("/ja/about", "運営者と方針"), ("/ja/privacy", "プライバシーポリシー"), ("/ja/contact", "お問い合わせ・間違いの報告")],
 "id": [("/id/about", "Pengelola dan Kebijakan"), ("/id/privacy", "Kebijakan Privasi"), ("/id/contact", "Kontak dan laporan kesalahan")],
}
TITLES = {  # 自動の見出しが合わないページだけ
 ("ja", "index"): "手続きナビ｜日本で働く前に知っておきたい公式情報",
 ("id", "index"): "Tetsuzuki Navi | Informasi resmi sebelum bekerja di Jepang",
 ("ja", "contact"): "お問い合わせ・間違いの報告", ("id", "contact"): "Kontak dan Laporan Kesalahan",
 ("ja", "thanks"): "送信しました", ("id", "thanks"): "Pesan terkirim",
}

SEO = {  # 検索結果に出るタイトルと説明文（h1/lead と別にしたいページだけ）。2026-11-23 Search Console の表示回数上位を改善
 ("id", "mynumber"): ("My Number untuk Orang Asing: Berapa Lama Kartu Jadi dan Cara Membuatnya | Tetsuzuki Navi",
   "Surat pemberitahuan My Number datang sekitar 2–3 minggu setelah lapor alamat. My Number Card jadi sekitar 1 bulan setelah pengajuan, dan kartu pertama saat ini gratis. Cara mengajukan dan jika kartu hilang."),
 ("id", "visa"): ("Perbedaan Ginou Jisshu, Ikusei Shuro, dan Tokutei Ginou (SSW) | Tetsuzuki Navi",
   "Apa beda magang (Ginou Jisshu) dan Ikusei Shuro? Apa beda Ikusei Shuro dan SSW? Tujuan, lama kerja, bahasa Jepang, dan pindah perusahaan. Ikusei Shuro mulai April 2027."),
 ("id", "hak"): ("Upah Lembur, Cuti, dan Hari Libur di Jepang: Hak Pekerja Asing | Tetsuzuki Navi",
   "Upah lembur minimal 25% lebih tinggi. Setelah 6 bulan kerja, dapat 10 hari cuti berbayar. Sama untuk SSW dan magang. Juga aturan gaji, PHK, tempat konsultasi."),
 ("id", "epa"): ("Program G to G (EPA) Perawat dan Kaigo ke Jepang: Syarat dan Alur | Tetsuzuki Navi",
   "EPA (G to G): direkrut dan diseleksi pemerintah Indonesia, bekerja sambil belajar di Jepang agar lulus ujian nasional perawat/kaigo. Syarat, alur, lama tinggal."),
 ("id", "kesehatan"): ("Biaya Berobat di Jepang: Bayar 30% dengan Asuransi Kesehatan | Tetsuzuki Navi",
   "Dengan asuransi, Anda bayar 30% biaya berobat (usia 6–69). Untuk rawat inap atau biaya mahal, ada batas per bulan (kogaku ryoyohi). Asuransi apa yang diikuti?"),
 ("id", "pindah"): ("Pindah Kerja dengan SSW (Tokutei Ginou): Syarat dan Lapor 14 Hari | Tetsuzuki Navi",
   "SSW boleh pindah perusahaan jika memenuhi syarat. Perlu permohonan perubahan status izin tinggal dan lapor dalam 14 hari. Alur dan hal penting saat belum kerja."),
 ("ja", "test"): ("JLPTとJFT-Basicの違いと受け方｜インドネシアでの日程・申し込み | 手続きナビ",
   "特定技能1号に必要な日本語はA2くらい。JFT-Basic（ほぼ毎月・結果はすぐ）とJLPT（インドネシアは7月と12月）の違い、申し込み方、点数をまとめました。"),
 # 2026-12-02 実際に日本からYahoo!・Bing検索で人が来ている日本語ページを、検索語に合わせて改善
 ("ja", "hak"): ("有給休暇の日の給料はいくら？残業代25%・有給10日など働く人の権利 | 手続きナビ",
   "有給休暇の日の給料は、平均賃金・通常の賃金・標準報酬月額の30分の1のどれか（就業規則で決める）。残業代は25%以上、6か月働くと有給10日。外国人にも同じ法律が適用されます。"),
 ("ja", "zairyu"): ("在留カードをなくしたら？再交付の手続き・持ち歩く義務・受け取り方 | 手続きナビ",
   "在留カードをなくしたら、警察に届けて14日以内に地方入管で再交付（無料）。16歳以上は常に持ち歩く義務があり、持っていないと20万円以下の罰金。空港での受け取りもまとめました。"),
 ("ja", "pindah"): ("特定技能の転職手続き：在留資格の変更許可と14日以内の届出 | 手続きナビ",
   "特定技能1号の転職には、在留資格の変更許可申請と、契約終了・新しい契約の届出（それぞれ14日以内）が必要です。3か月以上働かないと在留資格が取り消されることがある点も。"),
 ("ja", "upah"): ("特定技能・技能実習の平均給料は？2025年の政府統計（月22.1万円・19.0万円） | 手続きナビ",
   "令和7年賃金構造基本統計調査では、残業代などを除いた月給の平均は特定技能221,400円、技能実習190,300円、外国人労働者全体254,300円。厚生労働省の2つの統計で比べます。"),
 ("ja", "kerja"): ("インドネシア人が日本で働くには：特定技能・技能実習の条件と来日までの流れ | 手続きナビ",
   "インドネシアから日本で働く主な方法と、試験・COE・SISKOP2MI・ビザ・出発までの順番を1ページにまとめました。それぞれの手続きは、くわしいページにつながっています。"),
}
PRIVACY = {
"ja": ("プライバシーポリシー", "このサイトが集める情報と、その使い方です。", [
 ("集める情報", "<p>このサイトは会員登録がなく、名前や住所を入力する場所はありません。集めるのは、お問い合わせフォームに書かれた内容と、任意で書かれた返信用のメールアドレスだけです。</p>"),
 ("情報の使い方", "<p>お問い合わせの内容は、返信と、ページの間違いを直すためだけに使います。法律で求められた場合を除き、ほかの人や会社に渡しません。</p>"),
 ("広告について", "<p>このサイトは、Google AdSense などの広告で運営費をまかないます（準備中を含みます）。Google などの広告配信事業者は、Cookie を使って、このサイトやほかのサイトへの過去のアクセスにもとづいた広告を表示することがあります。</p><p>あなたに合わせた広告（パーソナライズ広告）は、<a href='https://adssettings.google.com/'>Google の広告設定</a>で止められます。Google による Cookie の使い方は<a href='https://policies.google.com/technologies/ads?hl=ja'>Google のポリシーと規約</a>で確認できます。</p><p>LPK・仲介業者・借金（ローン）の広告は表示しないように設定します。</p>"),
 ("アクセスの記録", "<p>サイトは Cloudflare で配信しています。安全に配信するため、Cloudflare が IP アドレスなどの技術的な記録を扱います。訪問数や読まれたページを知るために、Cloudflare Web Analytics と、このサイト独自の簡単なカウンターを使っています。</p><p>カウンターが記録するのは、開いたページ、国、どのサイトから来たか、スマートフォンかパソコンか、だけです。IP アドレスはそのまま保存しません。同じ人を二重に数えないように、その日だけ使う、元に戻せない番号に変えて記録します。</p><p>どちらも Cookie を使わず、あなた個人を特定できる情報は集めません。</p>"),
 ("このページの変更", "<p>内容を変えたときは、このページを更新し、下の変更履歴に書きます。</p>"),
], "2026年11月6日　公開</li><li>2026年11月11日　訪問者カウンターについて追記"),
"id": ("Kebijakan Privasi", "Informasi apa yang dikumpulkan situs ini dan bagaimana digunakan.", [
 ("Informasi yang dikumpulkan", "<p>Situs ini tidak punya pendaftaran anggota dan tidak meminta nama atau alamat. Yang dikumpulkan hanya isi formulir kontak dan alamat email untuk balasan jika Anda menuliskannya.</p>"),
 ("Cara penggunaan", "<p>Isi pesan hanya dipakai untuk membalas dan memperbaiki kesalahan di halaman. Kami tidak memberikannya kepada orang atau perusahaan lain, kecuali jika diwajibkan oleh hukum.</p>"),
 ("Tentang iklan", "<p>Biaya operasional situs ini ditutup dari iklan seperti Google AdSense (sebagian masih dalam persiapan). Penyedia iklan seperti Google dapat memakai cookie untuk menampilkan iklan berdasarkan kunjungan Anda sebelumnya ke situs ini atau situs lain.</p><p>Iklan yang disesuaikan untuk Anda (iklan yang dipersonalisasi) bisa dimatikan di <a href='https://adssettings.google.com/'>Setelan Iklan Google</a>. Cara Google memakai cookie bisa dibaca di <a href='https://policies.google.com/technologies/ads?hl=id'>Kebijakan dan Persyaratan Google</a>.</p><p>Iklan LPK, agen, dan pinjaman diatur agar tidak tampil.</p>"),
 ("Catatan akses", "<p>Situs ini ditayangkan melalui Cloudflare. Agar aman, Cloudflare memproses catatan teknis seperti alamat IP. Untuk melihat jumlah kunjungan dan halaman yang dibaca, kami memakai Cloudflare Web Analytics dan penghitung sederhana milik situs ini.</p><p>Penghitung ini hanya mencatat halaman yang dibuka, negara, situs asal kunjungan, dan jenis perangkat (ponsel atau komputer). Alamat IP tidak disimpan dalam bentuk aslinya. Agar satu orang tidak terhitung dua kali, alamat IP diubah menjadi kode yang hanya dipakai pada hari itu dan tidak bisa diubah kembali menjadi alamat IP.</p><p>Keduanya tidak memakai cookie dan tidak mengumpulkan data yang bisa mengenali Anda secara pribadi.</p>"),
 ("Perubahan halaman ini", "<p>Jika isinya berubah, halaman ini diperbarui dan dicatat di riwayat perubahan di bawah.</p>"),
], "6 November 2026  Diterbitkan</li><li>11 November 2026  Ditambahkan penjelasan tentang penghitung pengunjung"),
}
LOG_H = {"ja": "変更履歴", "id": "Riwayat perubahan"}

def shell(lang):  # thanks.html を外枠として使う
    return (ROOT / lang / "thanks.html").read_text(encoding="utf-8")

def put_main(s, main): return re.sub(r"<main.*?</main>", main, s, count=1, flags=re.S)

# 1) privacy pages
for lang, (h1, lead, secs, log) in PRIVACY.items():
    body = "".join(f"<section><h2>{h}</h2>{b}</section>" for h, b in secs)
    main = (f'<main class="wrap"><nav class="crumb" aria-label="breadcrumb"><ol><li><a href="/{lang}/">{SITE[lang]}</a></li><li>{h1}</li></ol></nav>'
            f'<h1>{h1}</h1><p class="lead">{lead}</p>{body}<aside class="trust"><h3>{LOG_H[lang]}</h3><ul><li>{log}</li></ul></aside></main>')
    (ROOT / lang / "privacy.html").write_text(put_main(shell(lang), main), encoding="utf-8")

# 1b) 住民税ページ（古い断片）をサイトの外枠に入れる
jp = ROOT / "ja" / "shinjuku-juminzei.html"
js = jp.read_text(encoding="utf-8")
if "</head>" not in js:
    body = js.split("</style>", 1)[1]
    main = body[body.index("<main"):body.index("</main>") + 7].replace("<main>", '<main class="wrap">', 1)
    main = main.replace("<ol><li>手続きナビ</li>", '<ol><li><a href="/ja/">手続きナビ</a></li>', 1)
    script = body[body.index("</main>") + 7:]
    out = put_main(shell("ja"), main)
    out = out.replace("</body>", script.strip() + "\n</body>", 1)
    out = re.sub(r'<meta name="robots"[^>]*>\n?', "", out)
    jp.write_text(out, encoding="utf-8")

# 2) 404 (both languages on one page)
nf = put_main(shell("id"), '<main class="wrap"><h1>Halaman tidak ditemukan</h1><p>Halaman ini tidak ada atau sudah dipindahkan.</p>'
    '<p><a class="btn" href="/id/">Ke halaman utama (Bahasa Indonesia)</a></p><h2 lang="ja">ページが見つかりません</h2>'
    '<p lang="ja">このページはないか、移動しました。</p><p><a class="btn" href="/ja/">トップへ（日本語）</a></p></main>')
nf = re.sub(r"<title>[^<]*</title>", "<title>404 | Tetsuzuki Navi</title>", nf)
nf = re.sub(r'<link rel="(alternate|canonical)"[^>]*>\n?|<meta name="robots"[^>]*>\n?', "", nf)  # 外枠(thanks)の canonical を持ち込まない
(ROOT / "404.html").write_text(nf, encoding="utf-8")

# 2b) home page (src/home.py)
import home
for lang in ("ja", "id"):
    p = ROOT / lang / "index.html"; s = p.read_text(encoding="utf-8")
    s = put_main(s, home.main(lang))
    p.write_text(s, encoding="utf-8")

SHARE = {"ja": ("このページを共有する", "リンクをコピー", "コピーしました"), "id": ("Bagikan halaman ini", "Salin link", "Link disalin")}
CONTENT = {"gaji", "kontrak", "lpk", "visa", "test", "arrival", "nenkin", "shinjuku-juminzei"}
SHARE_CSS = "<style>.share{margin:var(--s3) 0}.share h2{font-size:16px;margin:0 0 var(--s1)}.share div{display:flex;flex-wrap:wrap;gap:var(--s1)}.share a,.share button{display:inline-flex;align-items:center;min-height:44px;padding:0 var(--s2);border:1px solid var(--line-strong);border-radius:8px;background:var(--bg);color:var(--fg);font-weight:700;text-decoration:none;font-size:14px;cursor:pointer}</style></head>"

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#18794e"/>'
        '<path d="M10 23v-5.5a3.5 3.5 0 0 1 3.5-3.5h5a3.5 3.5 0 0 0 3.5-3.5V9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>'
        '<circle cx="10" cy="23" r="2.6" fill="#fff"/><path d="M18.5 9.5 22 6l3.5 3.5" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CSS_V = "8"
COUNT = '<script defer src="/assets/count.js?v=1"></script>'  # 人の訪問だけを数える（worker/index.js の /api/hit）
ADSENSE = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9784894740329526" crossorigin="anonymous"></script>'

# 3) every page: title, description, language toggle, footer
for p in [q for q in sorted(ROOT.glob("*/*.html")) if "</head>" in q.read_text(encoding="utf-8")]:
    lang, slug = p.parent.name, p.stem
    s = p.read_text(encoding="utf-8")
    h1 = re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", s, re.S).group(1)).strip()
    title = (SEO.get((lang, slug)) or (None,))[0] or TITLES.get((lang, slug)) or f"{h1} | {SITE[lang]}"
    s = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", s, count=1)
    m = re.search(r'<p class="lead">(.*?)</p>', s, re.S)
    s = re.sub(r'<meta name="description"[^>]*>\n?', "", s)
    if m:
        desc = (SEO[(lang, slug)][1] if (lang, slug) in SEO else re.sub(r"<[^>]+>", "", m.group(1))).replace('"', "&quot;").strip()
        s = s.replace("</title>", f'</title>\n<meta name="description" content="{desc}">', 1)
    s = re.sub(r'(<nav class="crumb".*?</nav>)', lambda m: re.sub(r'<li><a href="(#|[^"]*contact[^"]*)">([^<]*)</a></li>', r'<li>\2</li>', m.group(1)), s, count=1, flags=re.S)
    s = re.sub(r'href="(/(?:ja|id)/[a-z0-9-]+)\.html', r'href="\1', s)  # .html へのリンクはリダイレクトになるので拡張子なしに
    head, rest = s.split("</head>", 1)
    head = re.sub(r"<style>.*?</style>\n?", "", head, flags=re.S)
    head = re.sub(r'<link rel="stylesheet" href="/assets/site.css[^>]*>\n?', "", head)
    head = re.sub(r'<script async src="https://pagead2[^>]*></script>\n?', "", head)
    head = re.sub(r'<script defer src="/assets/count.js[^>]*></script>\n?', "", head)
    s = head + f'<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">\n{ADSENSE}\n{COUNT}\n</head>' + rest
    s = re.sub(r'(<a class="brand"[^>]*>)\s*<svg.*?</svg>', lambda mm: mm.group(1) + LOGO, s, count=1, flags=re.S)
    o = OTHER[lang]
    target = f"/{o}/" if slug == "index" else (f"/{o}/{slug}" if (ROOT / o / p.name).exists() else f"/{o}/")
    s = re.sub(r'(<a class="lang" href=")[^"]*"', rf'\g<1>{target}"', s, count=1)
    items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in FOOT[lang])
    s = re.sub(r"<footer>.*?</footer>", f'<footer><div class="wrap"><ul>{items}<li>© 2026 {SITE[lang]}</li></ul></div></footer>', s, count=1, flags=re.S)
    u = f"https://tetsuzukinavi.org/{lang}/" + ("" if slug == "index" else slug)
    s = re.sub(r'<link rel="icon"[^>]*>\n?|<meta property="og:[^>]*>\n?|<meta name="twitter:[^>]*>\n?', "", s)
    og = [f'<link rel="icon" href="/favicon.svg" type="image/svg+xml">', f'<meta property="og:type" content="website">',
          f'<meta property="og:site_name" content="{SITE[lang]}">', f'<meta property="og:title" content="{title}">',
          f'<meta property="og:url" content="{u}">', f'<meta property="og:image" content="https://tetsuzukinavi.org/img/og-{lang}.png">',
          f'<meta property="og:locale" content="{"ja_JP" if lang == "ja" else "id_ID"}">', '<meta name="twitter:card" content="summary_large_image">']
    if m: og.insert(4, f'<meta property="og:description" content="{desc}">')
    s = s.replace("</title>", "</title>\n" + "\n".join(og), 1)
    if slug in CONTENT and 'class="share"' not in s:
        from urllib.parse import quote
        h, c1, c2 = SHARE[lang]; q = quote(f"{title}\n{u}")
        box = (f'<div class="share"><h2>{h}</h2><div><a href="https://wa.me/?text={q}" rel="noopener" target="_blank">WhatsApp</a>'
               f'<a href="https://www.facebook.com/sharer/sharer.php?u={quote(u)}" rel="noopener" target="_blank">Facebook</a>'
               f'<button type="button" onclick="navigator.clipboard.writeText(\'{u}\').then(()=>{{this.textContent=\'{c2}\'}})">{c1}</button></div></div>')
        s = re.sub(r'(<aside class="trust")', lambda mm: box + mm.group(1), s, count=1)
    p.write_text(s, encoding="utf-8")
print("ok")
