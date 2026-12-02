SLUG = "upah"
S1 = ("令和7（2025）年賃金構造基本統計調査の概況 (9) 在留資格区分別にみた賃金（厚生労働省）", "https://www.mhlw.go.jp/toukei/itiran/roudou/chingin/kouzou/z2025/dl/09.pdf")
S2 = ("「令和7年外国人雇用実態調査」の結果（厚生労働省）", "https://www.mhlw.go.jp/content/11655000/001742821.pdf")
S3 = ('特定技能制度に関するＱ＆Ａ（出入国在留管理庁）', 'https://www.moj.go.jp/isa/policies/ssw/faq.html')
S4 = ('外国人労働者の雇用管理の改善等に関して事業主が適切に対処するための指針（厚生労働省）', 'https://www.mhlw.go.jp/content/001707232.pdf')
S5 = ('最低賃金制度（厚生労働省）', 'https://saiteichingin.mhlw.go.jp/')
PAGE = {
 "date": "2026-11-06",
 "sources": [S1, S2, S3, S4, S5],
 "ja": {
  "title": "特定技能・技能実習の給料はいくら？公式の統計", "crumb_last": "在留資格別の給料",
  "h1": "特定技能・技能実習の給料：日本政府の統計でみる平均",
  "lead": "「日本で働くと給料はいくら？」に、厚生労働省の2つの統計で答えます。広告や求人の数字ではなく、実際に働いている外国人の平均です。",
  "notice": ("まず知っておくこと", "2025年の統計では、残業代などを除いた毎月の給料の平均は、<b>特定技能で22万1,400円</b>、<b>技能実習で19万300円</b>でした。<sup><a href=\"#src\">[1]</a></sup>ここから税金や保険料が引かれます。"),
  "sections": [
   {"h": "在留資格ごとの平均の給料", "blocks": [
     ("table", ["毎月の給料", "平均年齢"], [
       ["外国人労働者 全体", "254,300円", "32.5歳"],
       ["特定技能", "221,400円", "29.5歳"],
       ["技能実習", "190,300円", "26.2歳"],
       ["専門的・技術的分野（特定技能を除く）", "313,200円", "32.4歳"],
     ], "出典：[1] 令和7年賃金構造基本統計調査。2025年6月分の、残業代などを除いた給料（所定内給与額）の平均。特定技能は前の年より4.8%、技能実習は4.2%上がりました。"),
     ("p", "別の調査（外国人雇用実態調査）では、毎月決まって払われる給料の平均は、特定技能で25万4,100円、技能実習で21万3,500円でした。<sup><a href=\"#src\">[2]</a></sup>調査の方法や数え方がちがうので、数字は同じになりません。"),
   ]},
   {"h": "手元にいくら残るか", "blocks": [
     ("p", "上の金額は、税金や社会保険料が引かれる前の額です。寮費などがあれば、さらに減ります。求人の給料を入れて、毎月いくら残るかを計算してみてください。"),
     ("related", [("gaji", "手取り計算機")]),
   ]},
   {"h": "日本に来るまでにかかった費用", "blocks": [
     ("table", ["割合"], [["20万円未満", "17.6%"], ["20万円以上40万円未満", "21.1%"], ["40万円以上60万円未満", "18.7%"]], "出典：[2] 令和7年外国人雇用実態調査。日本に入国するまでにかかった費用の総額。60万円以上の割合などは元の資料を見てください。"),
     ("warn", "仕事でトラブルがあった人のうち<b>22.2%</b>が「紹介会社（送出し機関を含む）の費用が高かった」と答えています。<sup><a href=\"#src\">[2]</a></sup>払う前に、費用の内訳を必ず書面でもらってください。"),
     ("related", [("lpk", "LPK・仲介業者を選ぶ前に")]),
   ]},
   {"h": 'よくある質問', "blocks": [("details", [('特定技能の給料は、日本人より低くてもいいのですか？', 'いいえ。特定技能で働く人の給料は、同じ仕事をする日本人の給料と同じかそれ以上であることが求められます。<sup><a href="#src">[3]</a></sup>'), ('外国人にも最低賃金は適用されますか？', 'はい。最低賃金法などの法律は、国籍にかかわらず適用されます。会社は、外国人で働く人にも最低賃金額以上の給料を払わなければなりません。<sup><a href="#src">[4]</a></sup>最低賃金は、雇用形態にも関係なく、すべての働く人に適用されます。<sup><a href="#src">[5]</a></sup>'), ('特定技能と技能実習では、どちらの給料が高いですか？', '2025年の統計では、残業代などを除いた毎月の給料の平均は、特定技能が221,400円、技能実習が190,300円でした。<sup><a href="#src">[1]</a></sup>出入国在留管理庁も、特定技能1号は技能実習2号の給料の水準を上回ることが想定されるとしています。<sup><a href="#src">[3]</a></sup>')])]},
   {"h": "関連するページ", "blocks": [("related", [("kerja", "日本で働くには：条件と流れ"), ("hak", "働く人の権利"), ("visa", "特定技能・技能実習・育成就労の違い")])]},
  ]},
 "id": {
  "title": "Gaji Tokutei Ginou dan Magang di Jepang: Data Resmi", "crumb_last": "Gaji per jenis visa",
  "h1": "Gaji Tokutei Ginou (SSW) dan Magang di Jepang: Rata-rata Menurut Data Pemerintah",
  "lead": "Berapa gaji bekerja di Jepang? Kami menjawabnya dengan dua statistik Kementerian Kesehatan, Tenaga Kerja, dan Kesejahteraan Jepang (MHLW). Ini bukan angka iklan atau lowongan, tetapi rata-rata gaji orang asing yang benar-benar bekerja di Jepang.",
  "notice": ("Yang perlu diketahui dulu", "Menurut statistik 2025, rata-rata gaji bulanan tanpa lembur adalah <b>221.400 yen untuk Tokutei Ginou</b> dan <b>190.300 yen untuk magang</b>.<sup><a href=\"#src\">[1]</a></sup> Dari jumlah ini masih dipotong pajak dan iuran asuransi."),
  "sections": [
   {"h": "Rata-rata gaji per jenis status izin tinggal", "blocks": [
     ("table", ["Gaji per bulan", "Usia rata-rata"], [
       ["Semua pekerja asing", "254.300 yen", "32,5 tahun"],
       ["Tokutei Ginou (SSW)", "221.400 yen", "29,5 tahun"],
       ["Magang (Ginou Jisshu)", "190.300 yen", "26,2 tahun"],
       ["Bidang profesional/teknis (selain SSW)", "313.200 yen", "32,4 tahun"],
     ], "Sumber: [1] Survei Struktur Upah 2025. Rata-rata gaji bulan Juni 2025 tanpa lembur dan sejenisnya (shoteinai kyuyo). Dibanding tahun sebelumnya, SSW naik 4,8% dan magang naik 4,2%."),
     ("p", "Menurut survei lain (survei kondisi kerja orang asing), rata-rata gaji tetap yang dibayar setiap bulan adalah 254.100 yen untuk SSW dan 213.500 yen untuk magang.<sup><a href=\"#src\">[2]</a></sup> Cara survei dan cara menghitungnya berbeda, jadi angkanya tidak sama."),
   ]},
   {"h": "Berapa yang tersisa di tangan", "blocks": [
     ("p", "Angka di atas adalah sebelum dipotong pajak dan iuran asuransi sosial. Jika ada biaya asrama, sisanya lebih kecil lagi. Masukkan gaji dari lowongan untuk menghitung sisa uang setiap bulan."),
     ("related", [("gaji", "Kalkulator gaji bersih")]),
   ]},
   {"h": "Biaya sampai tiba di Jepang", "blocks": [
     ("table", ["Persentase"], [["Kurang dari 200.000 yen", "17,6%"], ["200.000–400.000 yen", "21,1%"], ["400.000–600.000 yen", "18,7%"]], "Sumber: [2] Survei kondisi kerja orang asing 2025. Total biaya sampai masuk ke Jepang. Untuk persentase 600.000 yen ke atas dan lainnya, lihat dokumen aslinya."),
     ("warn", "Di antara pekerja yang mengalami masalah, <b>22,2%</b> menjawab \"biaya agen penyalur (termasuk lembaga pengirim) mahal\".<sup><a href=\"#src\">[2]</a></sup> Sebelum membayar, selalu minta rincian biaya secara tertulis."),
     ("related", [("lpk", "Sebelum memilih LPK atau agen")]),
   ]},
   {"h": "Halaman terkait", "blocks": [("related", [("kerja", "Cara bekerja di Jepang: syarat dan langkah"), ("hak", "Hak pekerja: lembur, cuti, libur"), ("visa", "Perbedaan SSW, magang, dan Ikusei Shuro")])]},
  ]},
}
