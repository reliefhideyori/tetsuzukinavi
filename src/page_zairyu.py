SLUG = "zairyu"
S1 = ("「在留カード」はどういうカード？（出入国在留管理庁）", "https://www.moj.go.jp/isa/applications/faq/newimmiact_4_point.html")
S2 = ("新しい在留管理制度 Q&A（Q1〜Q79、出入国在留管理庁）", "https://www.moj.go.jp/isa/publications/faq/newimmiact_4_q-and-a_page2.html")
S3 = ("特定在留カード交付申請について（出入国在留管理庁）", "https://www.moj.go.jp/isa/tokutei.html")
S4 = ("在留カードとは？（出入国在留管理庁）", "https://www.moj.go.jp/isa/applications/procedures/whatzairyu_00001.html")
S5 = ('住居地の変更届出（中長期在留者）（出入国在留管理庁）', 'https://www.moj.go.jp/isa/applications/procedures/nyuukokukanri10_00023.html')
S6 = ('住居地以外の在留カード記載事項の変更届出（出入国在留管理庁）', 'https://www.moj.go.jp/isa/applications/procedures/nyuukokukanri10_00009.html')
PAGE = {
 "date": "2026-11-06",
 "sources": [S1, S2, S3, S4, S5, S6],
 "ja": {
  "title": "在留カードとは：受け取り方・いつも持つ・なくしたとき", "crumb_last": "在留カード",
  "h1": "在留カード：受け取り方、いつも持つ義務、なくしたとき",
  "lead": "日本に3か月を超えて住む外国人がもらう在留カードについて、空港での受け取り、持ち歩く義務、有効期限、なくしたときの手続きを、出入国在留管理庁の情報からまとめました。",
  "notice": ("まず知っておくこと", "在留カードは<b>いつも持ち歩く</b>義務があります。パスポートを持っていても代わりになりません。<sup><a href=\"#src\">[2]</a></sup>なくしたら、<b>14日以内</b>に再交付を申請します。<sup><a href=\"#src\">[2]</a></sup>"),
  "sections": [
   {"h": "在留カードとは", "blocks": [
     ("p", "日本に中長期間住む外国人（中長期在留者）が、上陸許可や在留資格の変更・更新の許可を受けたときにもらうカードです。氏名、生年月日、国籍、住所、在留資格、働けるかどうかなどが書かれています。<sup><a href=\"#src\">[4]</a></sup>"),
   ]},
   {"h": "どこで受け取るか", "blocks": [
     ("dl", [
       ("大きな空港から入国した人", "成田・羽田・中部・関西・新千歳・仙台・神戸・広島・福岡・那覇の各空港では、入国のときにその場で受け取ります", "2"),
       ("ほかの空港・港から入国した人", "市区町村の役所で住所を届け出たあと、その住所に簡易書留で無料で送られてきます", "2"),
     ]),
   ]},
   {"h": "いつも持ち歩く義務", "blocks": [
     ("warn", "16歳以上の人は、在留カードをいつも持ち歩き、警察官などに求められたら見せなければなりません。持っていないと20万円以下の罰金、見せるのを断ると1年以下の拘禁刑または20万円以下の罰金になることがあります。<sup><a href=\"#src\">[2]</a></sup>"),
   ]},
   {"h": "有効期限", "blocks": [
     ("table", ["カードの有効期限"], [
       ["16歳以上（永住者などを除く）", "在留期間の満了日まで"],
       ["永住者・高度専門職2号（16歳以上）", "交付の日から7年間"],
     ], "出典：[1]。在留期間を更新すると、新しいカードがもらえます。"),
   ]},
   {"h": "なくしたとき・盗まれたとき", "blocks": [
     ("steps", [
       ("", "警察に届ける", "遺失届や盗難届を出し、その証明をもらいます。申請のときに必要です。", 2),
       ("14日以内", "地方出入国在留管理局で再交付を申請する", "手数料はかかりません。郵送ではできません。", 2),
     ]),
   ]},
   {"h": "帰国するとき", "blocks": [
     ("p", "再入国許可を使わずに日本を出るとき（もう日本に戻らないとき）は、在留カードを返します。<sup><a href=\"#src\">[1]</a></sup>"),
   ]},
   {"h": "マイナンバーカードと1枚にできる（特定在留カード）", "blocks": [
     ("p", "2026年6月14日から、在留カードとマイナンバーカードを1枚にした「特定在留カード」が始まりました。義務ではありません。在留期間の更新などの手続きと一緒に、地方出入国在留管理局か市区町村の窓口で申請します。受け取るまで最短でも2週間ほどかかります。<sup><a href=\"#src\">[3]</a></sup>"),
   ]},
   {"h": 'よくある質問', "blocks": [("details", [('引っ越したら、在留カードの手続きは必要ですか？', '必要です。新しい住所に移った日から14日以内に、新しい住所の市区町村の窓口で届け出ます。在留カードを見せる必要があります。手数料はかかりません。<sup><a href="#src">[5]</a></sup>'), ('結婚などで名前が変わったら、どうすればいいですか？', '氏名、生年月日、性別、国籍・地域が変わったら、14日以内に、住んでいる地域を担当する地方出入国在留管理官署で届け出ます。写真1枚（16歳未満はいりません）、変わったことがわかる書類、パスポート、在留カードが必要です。手数料はかからず、新しい在留カードは原則としてその日にもらえます。<sup><a href="#src">[6]</a></sup>'), ('在留カードをなくしたら、どうすればいいですか？', 'まず警察に届けて証明をもらい、14日以内に地方出入国在留管理局で再交付を申請します。手数料はかかりません。<sup><a href="#src">[2]</a></sup>')])]},
   {"h": "関連するページ", "blocks": [("related", [("arrival", "最初の2週間にすること"), ("mynumber", "マイナンバーとカード"), ("pindah", "特定技能で会社を変える")])]},
  ]},
 "id": {
  "title": "Zairyu Card (Kartu Izin Tinggal): Cara Terima, Wajib Dibawa, Jika Hilang", "crumb_last": "Zairyu card",
  "h1": "Zairyu Card: Cara Menerima, Wajib Dibawa, dan Jika Hilang",
  "lead": "Ringkasan tentang zairyu card (kartu izin tinggal) untuk orang asing yang tinggal di Jepang lebih dari 3 bulan: menerima di bandara, kewajiban membawa, masa berlaku, dan prosedur jika hilang, dari informasi resmi imigrasi Jepang (ISA).",
  "notice": ("Yang perlu diketahui dulu", "Zairyu card <b>wajib selalu dibawa</b>. Paspor tidak bisa menggantikannya.<sup><a href=\"#src\">[2]</a></sup> Jika hilang, ajukan penerbitan ulang <b>dalam 14 hari</b>.<sup><a href=\"#src\">[2]</a></sup>"),
  "sections": [
   {"h": "Apa itu zairyu card", "blocks": [
     ("p", "Kartu ini diberikan kepada orang asing yang tinggal jangka menengah atau panjang di Jepang. Kartu diterima saat mendapat izin masuk, atau izin perubahan atau perpanjangan status izin tinggal. Berisi nama, tanggal lahir, kewarganegaraan, alamat, status izin tinggal, boleh tidaknya bekerja, dan lainnya.<sup><a href=\"#src\">[4]</a></sup>"),
   ]},
   {"h": "Di mana menerimanya", "blocks": [
     ("dl", [
       ("Masuk lewat bandara besar", "Di bandara Narita, Haneda, Chubu, Kansai, Shin-Chitose, Sendai, Kobe, Hiroshima, Fukuoka, dan Naha, kartu langsung diterima saat masuk", "2"),
       ("Masuk lewat bandara/pelabuhan lain", "Setelah melapor alamat di kantor kota, kartu dikirim gratis lewat pos tercatat ke alamat itu", "2"),
     ]),
   ]},
   {"h": "Wajib selalu dibawa", "blocks": [
     ("warn", "Orang berusia 16 tahun ke atas wajib selalu membawa zairyu card dan menunjukkannya jika diminta polisi atau petugas. Tidak membawa bisa didenda sampai 200.000 yen. Menolak menunjukkan bisa dihukum penjara sampai 1 tahun atau denda sampai 200.000 yen.<sup><a href=\"#src\">[2]</a></sup>"),
   ]},
   {"h": "Masa berlaku", "blocks": [
     ("table", ["Masa berlaku kartu"], [
       ["16 tahun ke atas (selain penduduk tetap dan lainnya)", "Sampai tanggal berakhir izin tinggal"],
       ["Penduduk tetap (eijusha), Profesional Tingkat Tinggi 2 (Koudo Senmonshoku 2-go), 16 tahun ke atas", "7 tahun sejak diterbitkan"],
     ], "Sumber: [1]. Jika izin tinggal diperpanjang, Anda menerima kartu baru."),
   ]},
   {"h": "Jika hilang atau dicuri", "blocks": [
     ("steps", [
       ("", "Lapor ke polisi", "Buat laporan kehilangan atau pencurian dan minta buktinya. Bukti ini diperlukan saat pengajuan.", 2),
       ("Dalam 14 hari", "Ajukan penerbitan ulang di kantor imigrasi daerah", "Gratis. Tidak bisa lewat pos.", 2),
     ]),
   ]},
   {"h": "Saat pulang ke Indonesia", "blocks": [
     ("p", "Jika keluar dari Jepang tanpa izin masuk kembali (tidak akan kembali ke Jepang), zairyu card harus dikembalikan.<sup><a href=\"#src\">[1]</a></sup>"),
   ]},
   {"h": "Bisa digabung dengan My Number Card (tokutei zairyu card)", "blocks": [
     ("p", "Sejak 14 Juni 2026, zairyu card dan My Number Card bisa digabung menjadi satu kartu, \"tokutei zairyu card\". Ini tidak wajib. Ajukan bersamaan dengan prosedur lain seperti perpanjangan izin tinggal, di kantor imigrasi daerah atau kantor kota. Kartu baru diterima paling cepat sekitar 2 minggu kemudian.<sup><a href=\"#src\">[3]</a></sup>"),
   ]},
   {"h": "Halaman terkait", "blocks": [("related", [("arrival", "Dua minggu pertama di Jepang"), ("mynumber", "My Number dan My Number Card"), ("pindah", "Pindah perusahaan (SSW)")])]},
  ]},
}
