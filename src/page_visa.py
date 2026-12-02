SLUG = "visa"
S1 = ("基本方針の概要（出入国在留管理庁・厚生労働省、特定技能・育成就労の有識者会議 資料3-1）", "https://www.moj.go.jp/isa/content/001432243.pdf")
S2 = ("育成就労制度について（鹿児島県、2026年3月23日更新）", "https://www.pref.kagoshima.jp/af21/gaikokujinzai-ikuseisyuro.html")
S3 = ("特定技能制度（出入国在留管理庁）", "https://www.moj.go.jp/isa/applications/ssw/index.html")
S4 = ("在留資格「特定技能」について（出入国在留管理庁）", "https://www.np.emb-japan.go.jp/files/100057542.pdf")
S5 = ("特定技能外国人を受け入れる際の注意点（出入国在留管理庁）", "https://www.moj.go.jp/isa/policies/ssw/chuui.html")
PAGE = {
 "sources": [S1, S2, S3, S4, S5],
 "ja": {
  "title": "特定技能・技能実習・育成就労の違い", "crumb_last": "在留資格",
  "h1": "特定技能・技能実習・育成就労の違い",
  "lead": "日本で働くための3つの制度について、期間、家族、日本語、転職、お金の違いを公式の資料からまとめました。",
  "notice": ("いちばん大事なこと", "技能実習は、<b>2027年4月から「育成就労」という新しい制度に変わる予定</b>です。<sup><a href=\"#src\">[2]</a></sup>これから申し込む人は、どちらの制度で行くのかを必ず確認してください。"),
  "sections": [
   {"h": "3つの制度の比較", "blocks": [
     ("table", ["特定技能1号", "特定技能2号", "育成就労（2027年4月から）"], [
       ["働ける期間", "通算5年まで", "更新の回数に上限なし", "原則3年"],
       ["家族", "原則つれて来られない", "つれて来られる", "原則つれて来られない"],
       ["必要な日本語", "A2くらい", "B1くらい", "働き始める前にA1くらい、終わるまでにA2くらい"],
       ["必要な技能", "試験などで確認", "より高い試験などで確認", "終わるまでに特定技能1号の水準"],
       ["会社を変えること", "同じ分野の中で変えられる（手続きが必要）", "同じ分野の中で変えられる（手続きが必要）", "1〜2年働いた後、試験に合格するなど条件を満たせば変えられる"],
     ], "出典：[1] 基本方針の概要、[2] 鹿児島県の説明。日本語のA1・A2・B1は、ヨーロッパの言語の基準（CEFR）のレベルです。"),
   ]},
   {"h": "それぞれの制度", "blocks": [
     ("fact", "特定技能1号", "人手が足りない分野で、すぐに働ける人のための制度です。日本語と技能の試験に合格して行くのが基本です。期間は通算5年までで、家族は原則つれて来られません。", 1),
     ("fact", "特定技能2号", "より熟練した人のための制度です。期間の更新に上限がなく、家族もつれて来られます。", 1),
     ("fact", "技能実習（現在の制度）", "日本で技能を学ぶための制度です。会社を変えることは原則できません。2027年4月から育成就労に変わる予定です。", 2),
     ("fact", "育成就労（2027年4月から）", "3年間で特定技能1号の水準まで育てる制度です。同じ会社で1〜2年（分野ごとに決まる）働いた後、技能や日本語の試験に合格するなどの条件を満たせば、自分の希望で会社を変えられます。", 2),
   ]},
   {"h": "お金について知っておくこと", "blocks": [
     ("fact", "特定技能では保証金・違約金は認められていません", "日本の受入れ機関は、保証金を取ったり違約金の契約を結んだりしていないことが条件です。生活の支援にかかる費用を、働く本人に払わせてもいけません。", 5),
     ("fact", "技能実習2号を良好に終えた人は試験が免除されます", "技能実習2号を良好に修了した人は、特定技能1号へ移るときに技能と日本語の試験が免除されます。", 4),
     ("p", "どの制度でも、日本の最低賃金は外国人にも適用されます。毎月いくら残るかは手取り計算機で確かめてください。"),
   ]},
   {"h": 'よくある質問', "blocks": [("details", [('技能実習と育成就労の違いは？', '目的が違います。技能実習は「国際貢献」を目的とした制度でしたが、育成就労は人手が足りない分野で「人材の確保」と「人材の育成」を目的とした制度です。<sup><a href="#src">[2]</a></sup>会社を変えることも違います。技能実習は原則として会社を変えられませんが、育成就労は同じ会社で1〜2年（分野ごとに決まる）働いた後、技能の試験と日本語の試験に合格するなどの条件を満たせば、本人の希望で変えられます。<sup><a href="#src">[1]</a></sup><sup><a href="#src">[2]</a></sup>'), ('育成就労と特定技能（SSW）の違いは？', '育成就労は、3年間で特定技能1号の水準まで育てる制度です。日本語は、働き始める前にA1くらい、終わるまでにA2くらいが必要です。特定技能1号は、その水準の技能と日本語（A2くらい）をすでに持っている人のための在留資格です。育成就労は、終えたら特定技能1号に進めるように作られています。<sup><a href="#src">[1]</a></sup>働ける期間は、育成就労が原則3年、特定技能1号が通算5年までです。'), ('育成就労はいつから始まりますか？', '2027年4月からです。今の技能実習制度は、育成就労に置きかわります。<sup><a href="#src">[2]</a></sup>すでに技能実習で働いている人の移行の扱いは、出入国在留管理庁の発表を確認してください。')])]},
   {"h": "関連するページ", "blocks": [("related", [("gaji", "日本で本当に手元に残るお金（手取り計算）"), ("lpk", "LPK・仲介業者を選ぶ前に、公式情報で確認できること"), ("test", "JLPTとJFT-Basicの受け方")])]},
  ]},
 "id": {
  "title": "Perbedaan Tokutei Ginou, Magang, dan Ikusei Shuro", "crumb_last": "Jenis visa",
  "h1": "Perbedaan Tokutei Ginou (SSW), Magang (Ginou Jisshu), dan Ikusei Shuro",
  "lead": "Ringkasan perbedaan tiga program kerja di Jepang dari dokumen resmi: lama tinggal, keluarga, bahasa Jepang, pindah kerja, dan uang.",
  "notice": ("Hal paling penting", "Program magang (Ginou Jisshu) <b>direncanakan berganti menjadi sistem baru \"Ikusei Shuro\" mulai April 2027</b>.<sup><a href=\"#src\">[2]</a></sup> Jika Anda akan mendaftar, pastikan Anda berangkat lewat program yang mana."),
  "sections": [
   {"h": "Perbandingan tiga program", "blocks": [
     ("table", ["SSW 1 (Tokutei Ginou 1)", "SSW 2 (Tokutei Ginou 2)", "Ikusei Shuro (mulai April 2027)"], [
       ["Lama bekerja", "Total maksimal 5 tahun", "Bisa diperpanjang tanpa batas jumlah", "Pada dasarnya 3 tahun"],
       ["Keluarga", "Pada dasarnya tidak bisa dibawa", "Bisa dibawa", "Pada dasarnya tidak bisa dibawa"],
       ["Bahasa Jepang", "Sekitar A2", "Sekitar B1", "Sekitar A1 sebelum mulai kerja, sekitar A2 di akhir program"],
       ["Keterampilan", "Dicek dengan ujian, dll.", "Dicek dengan ujian tingkat lebih tinggi, dll.", "Mencapai level SSW 1 di akhir program"],
       ["Pindah perusahaan", "Bisa dalam bidang yang sama (perlu prosedur)", "Bisa dalam bidang yang sama (perlu prosedur)", "Bisa setelah bekerja 1–2 tahun dan memenuhi syarat seperti lulus ujian"],
     ], "Sumber: [1] Ringkasan kebijakan dasar, [2] penjelasan Prefektur Kagoshima. A1, A2, B1 adalah level bahasa menurut standar Eropa (CEFR)."),
   ]},
   {"h": "Penjelasan tiap program", "blocks": [
     ("fact", "Tokutei Ginou 1 (SSW 1)", "Program untuk orang yang bisa langsung bekerja di bidang yang kekurangan tenaga kerja. Pada dasarnya berangkat setelah lulus ujian bahasa Jepang dan keterampilan. Total maksimal 5 tahun, dan keluarga pada dasarnya tidak bisa dibawa.", 1),
     ("fact", "Tokutei Ginou 2 (SSW 2)", "Program untuk orang yang lebih ahli. Masa tinggal bisa diperpanjang tanpa batas jumlah, dan keluarga bisa dibawa.", 1),
     ("fact", "Magang / Ginou Jisshu (program saat ini)", "Program untuk belajar keterampilan di Jepang. Pada dasarnya tidak bisa pindah perusahaan. Direncanakan berganti menjadi Ikusei Shuro mulai April 2027.", 2),
     ("fact", "Ikusei Shuro (mulai April 2027)", "Program 3 tahun untuk melatih pekerja sampai level SSW 1. Setelah bekerja 1–2 tahun di perusahaan yang sama (ditentukan per bidang) dan memenuhi syarat seperti lulus ujian keterampilan atau bahasa Jepang, Anda bisa pindah perusahaan atas keinginan sendiri.", 2),
   ]},
   {"h": "Yang perlu diketahui soal uang", "blocks": [
     ("fact", "Untuk SSW, uang jaminan dan denda tidak diperbolehkan", "Syaratnya, perusahaan penerima di Jepang tidak memungut uang jaminan dan tidak membuat perjanjian denda (penalti). Biaya dukungan hidup juga tidak boleh dibebankan kepada pekerja.", 5),
     ("fact", "Yang menyelesaikan magang 2 dengan baik dibebaskan dari ujian", "Orang yang menyelesaikan magang 2 (Ginou Jisshu 2-go) dengan baik dibebaskan dari ujian keterampilan dan bahasa Jepang saat pindah ke SSW 1.", 4),
     ("p", "Di program mana pun, upah minimum Jepang juga berlaku untuk pekerja asing. Cek berapa yang tersisa tiap bulan dengan kalkulator gaji bersih."),
   ]},
   {"h": 'Pertanyaan umum', "blocks": [("details", [('Apa perbedaan Ginou Jisshusei (magang) dan Ikusei Shuro?', 'Tujuannya berbeda. Magang (Ginou Jisshu) adalah program dengan tujuan "kontribusi internasional", sedangkan Ikusei Shuro bertujuan untuk "memenuhi kebutuhan tenaga kerja" dan "mengembangkan sumber daya manusia" di bidang yang kekurangan tenaga kerja.<sup><a href="#src">[2]</a></sup> Aturan pindah perusahaan juga berbeda. Peserta magang (jisshusei) pada dasarnya tidak bisa pindah perusahaan. Dalam Ikusei Shuro, setelah bekerja 1–2 tahun (berbeda menurut bidang) di perusahaan yang sama, Anda bisa pindah perusahaan atas keinginan sendiri jika memenuhi syarat, seperti lulus ujian keterampilan dasar dan ujian bahasa Jepang.<sup><a href="#src">[1]</a></sup><sup><a href="#src">[2]</a></sup>'), ('Apa perbedaan Ikusei Shuro dan Tokutei Ginou (SSW)?', 'Ikusei Shuro adalah program 3 tahun untuk mengembangkan pekerja sampai level keterampilan Tokutei Ginou 1 (SSW 1). Bahasa Jepang sekitar A1 sebelum mulai bekerja dan sekitar A2 di akhir program. SSW 1 adalah status izin tinggal untuk orang yang sudah memiliki keterampilan level itu dan bahasa Jepang sekitar A2. Ikusei Shuro dirancang agar pekerja bisa lanjut ke SSW 1 setelah menyelesaikannya.<sup><a href="#src">[1]</a></sup> Lama bekerja: Ikusei Shuro pada dasarnya 3 tahun, SSW 1 total maksimal 5 tahun.'), ('Kapan Ikusei Shuro dimulai?', 'Mulai April 2027. Program magang (Ginou Jisshu) yang sekarang akan digantikan oleh Ikusei Shuro.<sup><a href="#src">[2]</a></sup> Untuk aturan peralihan bagi peserta magang yang sudah bekerja di Jepang, silakan cek pengumuman resmi Badan Imigrasi Jepang (ISA).')])]},
   {"h": "Halaman terkait", "blocks": [("related", [("gaji", "Berapa uang yang benar-benar tersisa di Jepang (kalkulator gaji bersih)"), ("lpk", "Sebelum memilih LPK atau agen: yang bisa dicek dari sumber resmi"), ("test", "Cara ikut JLPT dan JFT-Basic")])]},
  ]},
}
