"""Rakit website Prodi Arsitektur UII, tahap 1.
Keluaran satu berkas html + folder foto. Tanpa pustaka luar.
"""
import json, pathlib, html

ROOT = pathlib.Path(__file__).parent
HERE = pathlib.Path(__file__).resolve().parent
CSS = (HERE / "css_v3.css").read_text(encoding="utf-8")
LECT = json.loads((HERE / "lect.json").read_text(encoding="utf-8"))
OUT = ROOT / "index.html"

E = html.escape

# ---------------------------------------------------------------- konten
CAPTIONS = [
 ("Rancang ruang yang dipakai orang setiap hari.",
  "Design the spaces people use every day."),
 ("Belajar arsitektur dari sketsa pertama sampai karya.",
  "Learn architecture from the first sketch to the built work."),
 ("Baca kota, lalu ubah jadi rancangan.",
  "Read the city, then turn it into a design."),
 ("Studio, laboratorium, dan dosen praktisi menanti Anda.",
  "Studios, laboratories, and practising lecturers await you."),
 ("Mulai dari sarjana, lanjutkan sampai profesi arsitek.",
  "Start with the bachelor program, continue to the architect profession."),
 ("Kerjakan proyek nyata sejak semester awal.",
  "Work on real projects from the first semesters."),
 ("Tiga jalur studi, satu tujuan profesi.",
  "Three study programs, one professional destination."),
 ("Karya mahasiswa lahir dari masalah nyata di lapangan.",
  "Student work begins with real problems in the field."),
 ("Kunjungi studio kami dan lihat cara kerja mahasiswa.",
  "Visit our studio and see how students work."),
 ("Pendaftaran dibuka. Ambil langkah pertama di sini.",
  "Admission is open. Take the first step here."),
]

OFFICIALS = [
 ("Arif Budi Sholihah, S.T., M.Sc., Ph.D.", "Ketua Program Studi Arsitektur Program Sarjana", "Head of the Bachelor Program in Architecture",
  "arif.sholihah@uii.ac.id",
  "Universitas Gadjah Mada (S.T.) · Universiti Teknologi Malaysia (M.Sc.) · University of Nottingham, Inggris (Ph.D.)",
  "Universitas Gadjah Mada (B.Arch.) · Universiti Teknologi Malaysia (M.Sc.) · University of Nottingham, UK (Ph.D.)"),
 ("Johanita Anggia Rini, S.T., M.T., Ph.D.", "Sekretaris Program Studi Arsitektur Program Sarjana", "Secretary of the Bachelor Program in Architecture",
  "johanita@uii.ac.id",
  "Universitas Gadjah Mada (S.T.) · Institut Teknologi Bandung (M.T.) · Fatih Sultan Mehmet Vakıf University, Turki (Ph.D., 2021)",
  "Universitas Gadjah Mada (B.Arch.) · Institut Teknologi Bandung (M.T.) · Fatih Sultan Mehmet Vakıf University, Turkey (Ph.D., 2021)"),
 ("Dr. Ar. Yulianto Purwono Prihatmaji, S.T., M.T., IPM., IAI.", "Ketua Program Studi Profesi Arsitek", "Head of the Architect Professional Program",
  "prihatmaji@uii.ac.id",
  "Universitas Islam Indonesia (S.T.) · Institut Teknologi Bandung (M.T.) · Kyoto University, Jepang (Dr., Sustainable Humanosphere)",
  "Universitas Islam Indonesia (B.Arch.) · Institut Teknologi Bandung (M.T.) · Kyoto University, Japan (Dr., Sustainable Humanosphere)"),
 ("Dr. Ir. Revianto Budi Santosa, M.Arch.", "Ketua Program Studi Arsitektur Program Magister", "Head of the Master Program in Architecture",
  "revianto@uii.ac.id",
  "Universitas Gadjah Mada (S1, 1991) · McGill University, Kanada (M.Arch., 1997) · Institut Teknologi Sepuluh Nopember (Doktor Arsitektur, 2017)",
  "Universitas Gadjah Mada (B.Arch., 1991) · McGill University, Canada (M.Arch., 1997) · Institut Teknologi Sepuluh Nopember (Doctor of Architecture, 2017)"),
 ("Stefy Prasasti Anggraini, S.T., M.Arch.", "Kepala Laboratorium Reka Rupa dan Ruang", "Head of the Laboratory of Form and Place Making",
  "stefy.prasasti.anggraini@uii.ac.id",
  "Universitas Islam Indonesia (S.T. dan Profesi Arsitek) · Universitas Gadjah Mada (Magister)",
  "Universitas Islam Indonesia (B.Arch. and Architect Professional) · Universitas Gadjah Mada (Master)"),
 ("Faiz Hamdi Suprahman, S.T., M.A.", "Kepala Laboratorium Pemodelan Arsitektur dan Perkotaan", "Head of the Laboratory of Architectural Modeling and Urbanism",
  "faizsuprahman@uii.ac.id",
  "Universitas Sebelas Maret (S.T., 2011) · China Academy of Art, Tiongkok (M.A. Architecture, 2020)",
  "Universitas Sebelas Maret (B.Arch., 2011) · China Academy of Art, China (M.A. Architecture, 2020)"),
 ("Syarifah Ismailiyah Al Athas, S.T., M.T., Ph.D.", "Kepala Laboratorium Komunikasi Arsitektur dan Bisnis", "Head of the Laboratory of Architectural Communication and Business",
  "syarifah.alathas@uii.ac.id",
  "Institut Teknologi Bandung (S.T., M.T.) · University of Florida, Amerika Serikat (Ph.D. Computational Architecture)",
  "Institut Teknologi Bandung (B.Arch., M.T.) · University of Florida, USA (Ph.D. Computational Architecture)"),
 ("Prof. Dr. Ar. Noor Cholis Idham, IAI", "Kepala Laboratorium Teknologi dan Kinerja Bangunan", "Head of the Laboratory of Building Performance and Technology",
  "idham@uii.ac.id",
  "Universitas Islam Indonesia (S.T., 1995) · Eastern Mediterranean University, Turki (M.Arch., 2006) · Eastern Mediterranean University, Turki (Ph.D., 2011)",
  "Universitas Islam Indonesia (B.Arch., 1995) · Eastern Mediterranean University, Turkey (M.Arch., 2006) · Eastern Mediterranean University, Turkey (Ph.D., 2011)"),
]

LABS = [
 ("Laboratorium Reka Rupa dan Ruang", "Laboratory of Form and Place Making", "LRRR",
  "Mengkaji sejarah, budaya, perilaku manusia, estetika, dan bentuk dalam arsitektur. Menyediakan studio 24 jam, peralatan dokumentasi karya, repositori, drone untuk pemetaan, dan pemotong laser. Menopang Studio Desain 1, Studio Desain Arsitektur 1, dan Adicita Rancang Ruang.",
  "Studies history, culture, human behaviour, aesthetics, and form in architecture. Provides a 24-hour studio, work documentation equipment, a student repository, mapping drones, and a laser cutter. Supports Design Studio 1, Architectural Design Studio 1, and the theory of spatial design."),
 ("Laboratorium Teknologi dan Kinerja Bangunan", "Laboratory of Building Performance and Technology", "LTKB",
  "Meneliti kinerja bangunan, meliputi energi, kenyamanan, kesehatan, dan keselamatan. Bekerja dengan pengujian desain, simulasi komputer, jaringan sensor, dan pengukuran lapangan, pada skala bangunan maupun kawasan.",
  "Researches building performance across energy, comfort, health, and safety. Works with design testing, computer simulation, sensor networks, and field measurement, at building and neighbourhood scale."),
 ("Laboratorium Pemodelan Arsitektur dan Perkotaan", "Laboratory of Architectural Modeling and Urbanism", "LPAP",
  "Mendukung pembelajaran CAAD dan BIM, simulasi kinerja, serta literasi data. Peralatannya mencakup pemotong laser, CNC milling, pencetak dan pemindai 3D, dan kamera drone. Menopang mata kuliah BIM, Studio Desain 3, dan Integrated Project Delivery.",
  "Supports CAAD and BIM learning, performance simulation, and data literacy. Equipment includes a laser cutter, CNC milling, 3D printers and scanners, and a drone camera. Supports BIM courses, Design Studio 3, and Integrated Project Delivery."),
 ("Laboratorium Komunikasi Arsitektur dan Bisnis", "Laboratory of Architectural Communication and Business", "LKBA",
  "Mengembangkan kemampuan komunikasi rancangan dan pemahaman bisnis praktik arsitektur, dari presentasi karya sampai penyiapan praktik profesional.",
  "Develops design communication and business understanding for architectural practice, from portfolio presentation to professional practice preparation."),
]

STUDIO = [
 ("Studio tetap", "Fixed studio",
  "Setiap mahasiswa memperoleh ruang kerja tetap sejak semester tiga, dari studio pra-tetap sampai studio tugas akhir, termasuk studio program profesi.",
  "Every student receives a fixed workspace from the third semester, from pre-fixed studio to the final project studio, including the professional program."),
 ("Studio 24 jam", "24-hour studio",
  "Ruang studio dapat dipakai di luar jam kuliah, termasuk untuk tugas mata kuliah lain.",
  "Studio space is available outside class hours, including for coursework in other subjects."),
 ("Stasiun kerja", "Workshop station",
  "Peralatan untuk membuat model skala kecil sampai nyata, uji bahan, dan penelitian teknologi bangunan.",
  "Equipment for scale models, material testing, and building technology research."),
 ("Konsultasi desain", "Design consultation",
  "Layanan konsultasi rancangan bagi masyarakat, dikerjakan bersama dosen dan mahasiswa.",
  "Design consultation for the public, carried out with lecturers and students."),
]

NEWS = [
 ("2026-11-28", "FTDI UII Raih Gold dalam Gerakan GENTING", "FTDI UII receives Gold for its role in the GENTING stunting prevention program.",
  "Penghargaan predikat Gold sebagai mitra perguruan tinggi dalam Gerakan Orang Tua Asuh Cegah Stunting.",
  "Gold recognition as a university partner in the national stunting prevention program.",
  "https://ftdi.uii.ac.id/blog/ftdi-uii-raih-gold-gerakan-genting/", "FTDI UII"),
 ("2026-11-22", "Inbound Student Mobility 2026 bersama Universitas Rotterdam", "Inbound Student Mobility 2026 with Rotterdam University",
  "Mahasiswa Rotterdam mempelajari infrastruktur, arsitektur, dan budaya Yogyakarta bersama mahasiswa dan dosen arsitektur.",
  "Rotterdam students studied Yogyakarta's infrastructure, architecture, and culture with our students and lecturers.",
  "https://ftdi.uii.ac.id/blog/inbound-student-mobility-ftdi-uii-rotterdam-2026/", "FTDI UII"),
 ("2026-11-14", "Sekar Berpuisi 2026 di Ledok Sambi", "Sekar Berpuisi 2026 at Ledok Sambi",
  "Mahasiswa arsitektur menggelar puisi dan eksplorasi seni di alam Ledok Sambi, Sleman.",
  "Architecture students staged poetry and art exploration in the Ledok Sambi landscape, Sleman.",
  "https://ftdi.uii.ac.id/blog/sekar-berpuisi-2026-arsitektur-ftdi-uii/", "FTDI UII"),
 ("2026-11-04", "Kuliah umum desain regeneratif, Magister Arsitektur", "Public lecture on regenerative design, Master of Architecture",
  "Magister Arsitektur menghadirkan pakar Universitas Brawijaya untuk membahas arsitektur tropis dan kearifan lokal Nusantara.",
  "The Master of Architecture hosted a Universitas Brawijaya expert on tropical architecture and Nusantara local knowledge.",
  "https://ftdi.uii.ac.id/blog/kuliah-umum-desain-regeneratif-ftdi-uii/", "FTDI UII"),
 ("2026-10-31", "Juara 3 Archiweek 4.0, Universitas Multimedia Nusantara", "Third place at Archiweek 4.0, Multimedia Nusantara University",
  "Tim mahasiswa arsitektur merancang ruang komunitas inovatif dan meraih juara tiga pada kompetisi nasional.",
  "An architecture student team designed an innovative community space and took third place in the national competition.",
  "https://ftdi.uii.ac.id/blog/arsitektur-ftdi-uii-juara-3-archiweek-4-0/", "FTDI UII"),
 ("2026-09-28", "ABRA XVI, 34 karya terbaik mahasiswa arsitektur", "ABRA XVI, 34 best works by architecture students",
  "Architectural Blue Ribbon Award XVI digelar di Pusat Desain Industri Nasional, pameran terbuka sampai 6 Oktober 2026.",
  "The 16th Architectural Blue Ribbon Award was held at the National Industrial Design Centre, open to the public until 6 October 2026.",
  "https://www.uii.ac.id/uii-gelar-architectural-blue-ribbon-award-xvi-apresiasi-34-karya-terbaik-mahasiswa-arsitektur/", "UII"),
 ("2026-09-19", "CEPT, 92 mahasiswa arsitektur ikuti asesmen bahasa Inggris", "CEPT, 92 architecture students take the English assessment",
  "Asesmen bahasa Inggris bagi mahasiswa reguler dan kelas internasional, sekaligus penjaringan kelas International Program.",
  "An English assessment for regular and international class students, also used to select the International Program.",
  "https://cilacs.uii.ac.id/category/berita-kegiatan/", "CILACS UII"),
 ("2026-09-19", "SAKAPARI ke-18, tantangan bisnis arsitektur masa depan", "The 18th SAKAPARI on the future business of architecture",
  "Seminar dan pameran tahunan bersama perguruan tinggi mitra, mengangkat tema The Challenge of Future Architecture Business. 66 makalah diterima dan 23 karya dipamerkan.",
  "The annual seminar and exhibition with partner universities took the theme The Challenge of Future Architecture Business. 66 papers were accepted and 23 works exhibited.",
  "https://rri.co.id/yogyakarta/iptek/2741774/sakapari-ke-18-soroti-bisnis-arsitektur-masa-depan-era-value-based-approach", "RRI Yogyakarta"),
 ("2026-09-18", "Transformasi FTSP menjadi FTDI", "The transformation of FTSP into FTDI",
  "Fakultas Teknik Sipil dan Perencanaan resmi berganti nama menjadi Fakultas Teknik Desain Inovasi.",
  "The Faculty of Civil Engineering and Planning formally became the Faculty of Engineering, Design, and Innovation.",
  "https://beritabernas.com/arsitek-perlu-beradaptasi-dengan-transformasi-teknologi-eksponensial/", "Berita Bernas"),
 ("2026-09-02", "102 mahasiswa baru arsitektur, bagian dari 535 mahasiswa FTDI", "102 new architecture students, part of 535 at FTDI",
  "Penerimaan mahasiswa baru tahun akademik 2026/2027, terdiri atas 95 mahasiswa reguler dan tujuh mahasiswa kelas internasional.",
  "Admission for the 2026/2027 academic year, comprising 95 regular students and seven international class students.",
  "https://ftdi.uii.ac.id/blog/ftdi-uii-sambut-535-mahasiswa-baru-teguhkan-komitmen-membangun-masa-depan-berkelanjutan/", "FTDI UII"),
]

NAV = [
 ("beranda","Beranda","Home",[]),
 ("pimpinan","Pimpinan","Leadership",[]),
 ("dosen","Dosen","Faculty",[]),
 ("laboratorium","Laboratorium","Laboratories",[
   ("fasilitas","Fasilitas","Facilities"),
   ("riset","Riset dan publikasi","Research and publications"),
   ("kerjasama","Kerja sama","Partnerships")]),
 ("akademik","Akademik","Academic",[
   ("layanan-studio","Layanan Studio","Studio services"),
   ("kurikulum","Kurikulum dan SKS","Curriculum and credits"),
   ("layanan-mahasiswa","Layanan mahasiswa","Student services"),
   ("beasiswa","Beasiswa","Scholarships")]),
 ("tentang","Tentang","About",[
   ("akreditasi","Akreditasi","Accreditation"),
   ("alumni","Alumni","Alumni")]),
 ("kabar","Kabar","News",[]),
 ("kontak","Kontak","Contact",[]),
]
SOON = [(s,i,e) for _,_,_,kids in NAV for s,i,e in kids]


def header():
    def link(slug, idn, en):
        return (f'<a href="#{slug}" data-go="{slug}">'
                f'<span class="t-id">{idn}</span><span class="t-en">{en}</span></a>')
    parts = []
    for slug, idn, en, kids in NAV:
        if kids:
            sub = "".join(link(s, i, e) for s, i, e in kids)
            parts.append(f'<div class="mi">{link(slug, idn, en)}<div class="sub">{sub}</div></div>')
        else:
            parts.append(link(slug, idn, en))
    nav = "".join(parts)
    return f"""<header><div class="wrap">
  <a class="logo" href="#beranda" data-go="beranda"><i>A</i><b>ARSITEKTUR UII</b></a>
  <nav>{nav}</nav>
  <div class="langsw" role="group" aria-label="Bahasa / Language">
    <button data-l="id" aria-pressed="true">ID</button><button data-l="en" aria-pressed="false">EN</button>
  </div>
  <a class="btn" href="https://pmb.uii.ac.id" target="_blank" rel="noopener"><span class="t-id">Daftar</span><span class="t-en">Enroll</span></a>
</div></header>
"""


def beranda(lang):
    caps = "".join(
        f'<span class="rl{" on" if i==0 else ""}">{P(a,b,lang)}</span>' for i,(a,b) in enumerate(CAPTIONS))
    dots = "".join(f'<span class="{"on" if i==0 else ""}"></span>' for i in range(len(CAPTIONS)))
    t = dict(
      kicker=("Program Studi Arsitektur, Fakultas Teknik Desain Inovasi","Department of Architecture, Faculty of Engineering, Design, and Innovation"),
      cta=("Daftar sekarang","Enroll now"),
      cta2=("Kenali prodi","Explore the department"),
      doors=("Tiga pintu masuk","Three ways in"),
      d1=("Calon mahasiswa","Prospective students"), d1s=("Jalur, jadwal, dan syarat masuk","Entry routes, schedule, and requirements"),
      d2=("Pimpinan dan dosen","Leadership and faculty"), d2s=("Siapa yang mengajar dan membimbing","Who teaches and supervises"),
      d3=("Studio dan laboratorium","Studios and laboratories"), d3s=("Tempat kerja mahasiswa sehari-hari","Where students work every day"),
      act=("Aktivitas studi","Studio life"),
      actp=("Yang terjadi di studio, di lapangan, dan di panggung.","What happens in the studio, in the field, and on stage."),
      news=("Kabar terbaru","Latest news"),
    )
    def T(k): return t[k][1] if lang=="en" else t[k][0]
    promo = "".join(f"""<a class="card" href="{n[5]}" target="_blank" rel="noopener">
      <div class="ph"><i></i></div><div class="body"><span class="mono">{n[0]}</span><h3>{P(n[1],n[2],lang)}</h3>
      <p>{P(n[3],n[4],lang)}</p></div></a>""" for n in NEWS[:3])
    return f"""<main class="page on" data-p="beranda">
<section class="hero"><div class="wrap">
  <div>
    <div class="mono">{T('kicker')}</div>
    <h1 class="disp" style="font-size:clamp(34px,5.6vw,68px);line-height:1.02;letter-spacing:-.03em;margin:14px 0 10px">
      <span class="rot">{caps}</span></h1>
    <p style="max-width:52ch;margin:18px 0 24px;font-size:15.5px;line-height:1.65;color:#e2e9ff">
      {P("Program studi arsitektur dengan pendidikan sarjana, profesi, dan magister, di kampus Kaliurang, Sleman.","An architecture department offering bachelor, professional, and master programs, on the Kaliurang campus, Sleman.",lang)}</p>
    <a class="btn" href="https://pmb.uii.ac.id" target="_blank" rel="noopener">{T('cta')}</a>
    <a class="btn ghost" href="#tentang" data-go="tentang" style="margin-left:8px">{T('cta2')}</a>
    <div class="rotctl"><div class="dots">{dots}</div></div>
  </div>
  <div class="frame"><div class="g2"></div><div class="g1"></div>
    <div class="idx">STUDIO 01 / 2026</div><div class="tag">{P("Slot foto · karya studio", "Photo slot · studio work", lang)}</div></div>
</div></section>

<section><div class="wrap">
  <div class="shead"><span class="mono">{T('doors')}</span><h2>{P("Mulai dari mana", "Where to begin", lang)}</h2></div>
  <div class="tiles">
    <a class="t big" href="https://pmb.uii.ac.id" target="_blank" rel="noopener"><div><h3>{T('d1')}</h3><p>{T('d1s')}</p></div><div class="go">{P("Buka portal penerimaan", "Open the admission portal", lang)} →</div></a>
    <a class="t" href="#pimpinan" data-go="pimpinan"><div><h3>{T('d2')}</h3><p>{T('d2s')}</p></div><div class="go">{P("Lihat", "View", lang)} →</div></a>
    <a class="t gold" href="#laboratorium" data-go="laboratorium"><div><h3>{T('d3')}</h3><p>{T('d3s')}</p></div><div class="go">{P("Lihat", "View", lang)} →</div></a>
  </div>
</div></section>

<section style="background:var(--paper)"><div class="wrap">
  <div class="shead"><span class="mono">{T('act')}</span><h2>{P("Kerja mahasiswa tidak berhenti di kelas", "Student work does not stop in class", lang)}</h2>
  <p>{T('actp')}</p></div>
  <div class="news">{promo}</div>
</div></section>

<section><div class="wrap">
  <div class="shead"><span class="mono">{T('news')}</span><h2>{P("Kabar program studi", "Department news", lang)}</h2>
  <a href="#kabar" data-go="kabar" style="margin-left:auto;font-size:13px;color:var(--navy)">{P("Semua kabar", "All news", lang)} →</a></div>
</div></section>
</main>"""


DROP = {"prof","dr","ir","ar","assoc","iai","s","t","m","sc","ph","d","ing","b","arch","st","mt","msc","phd"}


def _core(nama):
    return {x.lower().strip(".,") for x in nama.replace(",", " ").split()
            if x.lower().strip(".,") not in DROP}


EDU_EN = [
    ("Program Doktor Arsitektur", "Doctoral program in Architecture"),
    ("Doktor Arsitektur", "Doctorate in Architecture"),
    ("Sarjana Arsitektur", "Bachelor of Architecture"),
    ("Magister Teknik Arsitektur", "Master of Architecture"),
    ("Arsitektur & Perencanaan Pariwisata", "Architecture and Tourism Planning"),
    ("Perencanaan Wilayah & Kota", "Urban and Regional Planning"),
    ("Perencanaan Kota & Desa", "Urban and Rural Planning"),
    ("Teori Arsitektur & Perkotaan", "Architectural and Urban Theory"),
    ("Arsitektur Digital", "Digital Architecture"),
    ("Ilmu Lingkungan", "Environmental Science"),
    ("Desain Kota", "Urban Design"),
    ("Profesi Arsitek", "Architect Professional"),
    ("Magister", "Master's"),
    ("Sarjana", "Bachelor"),
    ("Doktor", "Doctorate"),
    ("Arsitektur", "Architecture"),
    ("konsentrasi", "concentration"),
    ("bidang komputasi", "computational focus"),
    ("sejak", "since"),
    ("tesis:", "thesis:"),
    ("kajian struktural konstruksi atap empyak rumah tradisional Yogyakarta",
     "structural study of the empyak roof construction of traditional Yogyakarta houses"),
    ("lulusan terbaik magister FT UGM 2020", "best graduate of the UGM engineering master's program in 2020"),
    ("Inggris", "UK"), ("Jerman", "Germany"), ("Jepang", "Japan"), ("Kanada", "Canada"),
    ("Belanda", "Netherlands"), ("Turki", "Turkey"), ("Amerika Serikat", "United States"),
    ("Tiongkok", "China"),
]


def edu_en(s):
    for a, b in EDU_EN:
        s = s.replace(a, b)
    return s


def foto_of(nama):
    """Cocokkan nama jabatan ke daftar dosen; hanya pakai foto bila mirip kuat."""
    c = _core(nama); best, skor = None, 0.0
    for d in LECT:
        if not d.get("foto"):
            continue
        dc = _core(d["name"])
        s = len(c & dc) / max(1, len(c | dc))
        if s > skor:
            best, skor = d["foto"], s
    return best if skor >= 0.6 else ""


def pimpinan(lang):
    rows = []
    def kartu(o):
        nama, jid, jen, email, eid, een = o
        photo = foto_of(nama)
        img = f'<img src="{photo}" alt="{E(nama)}">' if photo else f'<div class="nofoto" style="width:96px;height:124px">{P("FOTO","PHOTO",lang)}</div>'
        return f"""<article class="pcard">{img}<div>
          <div class="role">{P(jid,jen,lang)}</div><h3>{E(nama)}</h3>
          <a href="mailto:{email}">{email}</a>
          <p><b>{P("Riwayat akademik", "Academic background", lang)}</b><br>{P(eid,een,lang)}</p></div></article>"""

    kelompok = [[OFFICIALS[0], OFFICIALS[1]], [OFFICIALS[2]], [OFFICIALS[3]],
                [OFFICIALS[4], OFFICIALS[5], OFFICIALS[6], OFFICIALS[7]]]
    blok = '<hr class="pdiv">'.join(
        f'<div class="pgrid">{"".join(kartu(o) for o in grup)}</div>' for grup in kelompok)
    return f"""<main class="page" data-p="pimpinan"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Pimpinan", "Leadership", lang)}</div>
  <h1 class="disp">{P("Pimpinan program studi", "Program leadership", lang)}</h1>
  <p>{P("Delapan jabatan periode 2026–2030, terdiri dari empat pimpinan program studi dan empat kepala laboratorium. Susunan mengikuti laman Pimpinan Fakultas 2026 dan halaman Pimpinan serta Manajemen UII.", "Eight positions for the 2026–2030 term, four program leaders and four laboratory heads, following the faculty leadership page of 2026 and the UII leadership and management page.", lang)}</p>
</div></div>
<section><div class="wrap">
  {blok}
</div></section></main>"""


def dosen(lang):
    cards = []
    for l in LECT:
        img = (f'<img src="{l["foto"]}" alt="{E(l["name"])}">' if l["foto"]
               else f'<div class="nofoto" style="height:230px">{P("FOTO MENYUSUL","PHOTO TO FOLLOW",lang)}</div>')
        em = (f'<a class="em" href="mailto:{l["email"]}">{l["email"]}</a>' if l["email"]
              else f'<span class="em">{P("email menyusul", "email to follow", lang)}</span>')
        cards.append(f"""<article class="dcard">{img}<div class="in">
          <h3>{E(l["name"])}</h3>{em}
          <div class="ed">{E(l.get("edu_en") or edu_en(l["edu"]) if lang=="en" else l["edu"])}</div>
          <p>{P(l["nar"], l["en"], lang)}</p></div></article>""")
    return f"""<main class="page" data-p="dosen"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Dosen", "Faculty", lang)}</div>
  <h1 class="disp">{P("Dosen program studi", "Faculty members", lang)}</h1>
  <p>{P("Tiga puluh tujuh dosen, dengan bidang kajian dan riwayat pendidikan masing-masing. Belum dikelompokkan menurut topik studi.", "Thirty-seven lecturers, with their fields of study and academic backgrounds. Not yet grouped by research topic.", lang)}</p>
</div></div>
<section><div class="wrap"><div class="dgrid">{''.join(cards)}</div></div></section></main>"""


def laboratorium(lang):
    blocks = "".join(f"""<article class="lab"><span class="mono">{abbr}</span><h3>{P(nid,nen,lang)}</h3><p>{P(pid,pen,lang)}</p></article>"""
                     for (nid,nen,abbr,pid,pen) in LABS)
    return f"""<main class="page" data-p="laboratorium"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Laboratorium", "Laboratories", lang)}</div>
  <h1 class="disp">{P("Laboratorium", "Laboratories", lang)}</h1>
  <p>{P("Empat laboratorium menopang studio, tugas akhir, dan penelitian dosen. Isi diambil dari situs arsitektur yang berjalan.", "Four laboratories support studios, final projects, and faculty research. Content is taken from the current architecture site.", lang)}</p>
</div></div>
<section><div class="wrap"><div class="labs">{blocks}</div>
  <p class="yearnote" style="margin-top:20px">{P("Foto kegiatan laboratorium masih menunggu pasokan dari pengelola lab, sementara diganti bidang kosong.", "Photographs of laboratory activities await material from the lab managers and are temporarily left blank.", lang)}</p>
</div></section></main>"""


def layanan(lang):
    items = "".join(f"""<article class="lab"><h3>{P(nid,nen,lang)}</h3><p>{P(pid,pen,lang)}</p></article>"""
                    for (nid,nen,pid,pen) in STUDIO)
    return f"""<main class="page" data-p="layanan-studio"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Layanan Studio", "Studio services", lang)}</div>
  <h1 class="disp">{P("Layanan Studio", "Studio services", lang)}</h1>
  <p>{P("Fasilitas kerja mahasiswa arsitektur, dari studio tetap sampai konsultasi desain bagi masyarakat.", "Workspaces for architecture students, from fixed studios to design consultation for the public.", lang)}</p>
</div></div>
<section><div class="wrap"><div class="labs">{items}</div>
  <p class="yearnote" style="margin-top:20px">{P("Layanan program profesi dan magister menyusul pada tahap berikutnya.", "Services for the professional and master programs follow in the next stage.", lang)}</p>
</div></section></main>"""


def tentang(lang):
    return f"""<main class="page" data-p="tentang"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Tentang", "About", lang)}</div>
  <h1 class="disp">{P("Tentang program studi", "About the department", lang)}</h1>
  <p>{P("Profil singkat, jejak sejarah, dan rumusan visi misi yang masih menunggu pembaruan.", "A short profile, historical milestones, and a vision statement still awaiting revision.", lang)}</p>
</div></div>
<section><div class="wrap">
  <div class="labs">
    <article class="lab"><span class="mono">{P("Profil", "Profile", lang)}</span>
      <h3>{P("Berdiri sejak 1987", "Established in 1987", lang)}</h3>
      <p>{P("Program studi arsitektur dibuka pada 9 November 1987 dan sejak 1994 menempati Kampus Terpadu UII di Jalan Kaliurang KM 14,5, Sleman. Pendidikan berjalan pada tiga program, sarjana, profesi arsitek, dan magister, dengan akreditasi Unggul dari BAN-PT serta akreditasi internasional KAAB untuk program sarjana dan profesi. Sejak 2026 program studi berada di bawah Fakultas Teknik Desain Inovasi.", "The architecture program opened on 9 November 1987 and has occupied the integrated UII campus on Jalan Kaliurang KM 14.5, Sleman, since 1994. It runs three programs, bachelor, architect professional, and master, holds the Excellent grade from BAN-PT, and KAAB international accreditation for the bachelor and professional programs. Since 2026 it sits under the Faculty of Engineering, Design, and Innovation.", lang)}</p></article>
    <article class="lab"><span class="mono">{P("Sejarah", "History", lang)}</span>
      <h3>{P("Empat tonggak", "Four milestones", lang)}</h3>
      <p>{P("1987 program dibuka. 1994 pindah ke Kampus Terpadu. 2012 program profesi arsitek dimulai. 2020 akreditasi Unggul untuk sarjana dan profesi, serta akreditasi KAAB enam tahun.", "1987 the program opened. 1994 it moved to the integrated campus. 2012 the architect professional program began. 2020 Excellent accreditation for the bachelor and professional programs, plus six-year KAAB accreditation.", lang)}</p></article>
  </div>
  <div class="labs" style="margin-top:16px">
    <article class="lab"><span class="mono">{P("Visi", "Vision", lang)}</span><h3>{P("Menunggu rumusan resmi", "Awaiting the official statement", lang)}</h3>
      <p>{P("Rumusan visi yang berlaku belum tersedia dalam berkas program studi. Halaman ini akan diisi setelah teks resmi disetujui, bukan dikarang sekarang.", "The current vision statement is not yet available in the department files. This page will be filled once the official text is approved, rather than drafted here.", lang)}</p></article>
    <article class="lab"><span class="mono">{P("Misi", "Mission", lang)}</span><h3>{P("Menunggu rumusan resmi", "Awaiting the official statement", lang)}</h3>
      <p>{P("Butir misi disusun bersama rumusan visi. Sampai itu tersedia, halaman ini menampilkan status apa adanya.", "Mission points are drafted together with the vision. Until then, this page states the position plainly.", lang)}</p></article>
  </div>
</div></section></main>"""


def tgl(iso):
    bln = ["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
    y, m, d = iso.split("-")[:3]
    return f"{int(d)} {bln[int(m)-1]} {y}"


def tgl_en(iso):
    bln = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    y, m, d = iso.split("-")[:3]
    return f"{int(d)} {bln[int(m)-1]} {y}"


def kabar(lang):
    rows = "".join(f"""<a class="nrow" href="{n[5]}" target="_blank" rel="noopener">
      <div class="d">{tgl_en(n[0]) if lang=="en" else tgl(n[0])}</div><div><h3>{P(n[1],n[2],lang)}</h3><p>{P(n[3],n[4],lang)}</p>
      <span class="src">{n[6]}</span></div></a>""" for n in NEWS)
    return f"""<main class="page" data-p="kabar"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Kabar", "News", lang)}</div>
  <h1 class="disp">{P("Kabar program studi", "Department news", lang)}</h1>
  <p>{P("Sepuluh catatan sejak September 2026, saat pergantian pimpinan fakultas. Sumbernya kanal resmi UII, FTDI, dan pemberitaan.", "Ten items since September 2026, when the faculty leadership changed. Sources are the official UII and FTDI channels and press coverage.", lang)}</p>
</div></div>
<section><div class="wrap"><div class="newslist">{rows}</div></div></section></main>"""


def kontak(lang):
    return f"""<main class="page" data-p="kontak"><div class="phead"><div class="wrap">
  <div class="cr"><a href="#beranda" data-go="beranda">{P("Beranda", "Home", lang)}</a> / {P("Kontak", "Contact", lang)}</div>
  <h1 class="disp">{P("Kontak dan lokasi", "Contact and location", lang)}</h1>
  <p>{P("Alamat, surel, dan kanal resmi program studi.", "Address, email, and official channels of the department.", lang)}</p>
</div></div>
<section><div class="wrap"><div class="labs">
  <article class="lab"><span class="mono">{P("Alamat", "Address", lang)}</span>
    <h3>{P("Gedung Mohammad Natsir, lantai 1", "Mohammad Natsir Building, first floor", lang)}</h3>
    <p>Program Studi Arsitektur<br>Fakultas Teknik Desain Inovasi, Universitas Islam Indonesia<br>Jalan Kaliurang KM 14,5, Sleman, Yogyakarta 55584</p>
    <p style="margin-top:10px">Telepon +62 274 896440 ext. 3238<br>Faksimile +62 274 895330<br><a href="mailto:architecture@uii.ac.id">architecture@uii.ac.id</a></p>
  </article>
  <article class="lab"><span class="mono">{P("Kanal resmi", "Official channels", lang)}</span>
    <h3>{P("Ikuti kegiatan studio", "Follow studio life", lang)}</h3>
    <p>Instagram <a href="https://www.instagram.com/architecture.uii/" target="_blank" rel="noopener">@architecture.uii</a><br>
       Facebook <a href="https://www.facebook.com/arsitekturuii/" target="_blank" rel="noopener">arsitekturuii</a><br>
       YouTube <a href="https://www.youtube.com/@uiiyogyakarta" target="_blank" rel="noopener">UII Yogyakarta</a></p>
    <p style="margin-top:10px"><a href="https://maps.google.com/?q=Universitas+Islam+Indonesia+Kaliurang" target="_blank" rel="noopener">{P("Buka peta kampus", "Open campus map", lang)}</a></p>
  </article>
</div>
<p class="yearnote" style="margin-top:20px">{P("Jam layanan dan kontak person menyusul dari sekretariat.", "Service hours and contact persons will follow from the secretariat.", lang)}</p>
</div></section></main>"""


def segera(lang):
    return f"""<main class="page" data-p="segera">
<div class="uc">
  <figure class="ucfig"><img src="foto/situs_studio_maket.jpg" alt="{P('Maket dan gambar kerja di studio tugas akhir', 'Models and working drawings in the final studio', lang)}">
    <figcaption>{P("Studio tugas akhir, tempat maket dan gambar kerja disusun.", "The final studio, where models and working drawings come together.", lang)}</figcaption></figure>
  <div class="ucbody">
    <h1>{P("Halaman ini sedang disiapkan", "This page is being prepared", lang)}</h1>
    <p>{P("Bagian ini belum dibuka. Isinya sedang disusun bersama program studi, jadi belum ada yang bisa dibaca di sini. Halaman yang sudah siap tetap bisa dibuka dari menu di atas.", "This section is not open yet. Its content is being prepared with the department, so there is nothing to read here yet. Pages that are ready can still be opened from the menu above.", lang)}</p>
    <a class="btn" href="https://pmb.uii.ac.id" target="_blank" rel="noopener">{P("Daftar sekarang", "Enroll now", lang)}</a>
  </div>
</div>
</main>"""


def body(lang):
    pages = "".join([beranda(lang), pimpinan(lang), dosen(lang), laboratorium(lang),
                     layanan(lang), tentang(lang), kabar(lang), kontak(lang), segera(lang)])
    return f'<div class="lang-wrap" id="lang-{lang}">{pages}{footer(lang)}{popup(lang)}</div>'


def popup(lang):
    return f"""<div class="pop" id="pop-{lang}" hidden>
  <div class="popbox" role="dialog" aria-modal="true" aria-labelledby="popt-{lang}">
    <button class="popx" aria-label="{P("Tutup", "Close", lang)}">&times;</button>
    <div class="mono">{P("Penerimaan 2026/2027", "Admission 2026/2027", lang)}</div>
    <h3 id="popt-{lang}">{P("Masih memilih? Mulai dari PMB.", "Still deciding? Start at the admissions office.", lang)}</h3>
    <p>{P("Pendaftaran, jadwal seleksi, dan biaya resmi diurus PMB UII. Situs prodi menjelaskan program dan kehidupan studio, tanpa menyalin angka biaya.", "Registration, selection dates, and official fees are handled by UII Admissions. This site explains the program and studio life, without repeating fee figures.", lang)}</p>
    <a class="btn" href="https://pmb.uii.ac.id" target="_blank" rel="noopener">{P("Daftar sekarang", "Enroll now", lang)} <span aria-hidden="true">&#8599;</span></a>
    <button class="later">{P("Nanti saja", "Maybe later", lang)}</button>
  </div>
</div>"""


def footer(lang):
    flat = [(slug, i, e) for slug, i, e, kids in NAV] + [(s, i, e) for _, _, _, kids in NAV for s, i, e in kids]
    links = "".join(f'<a href="#{slug}" data-go="{slug}">{P(i,e,lang)}</a>' for slug, i, e in flat)
    return f"""<footer><div class="wrap"><div class="cols">
  <div><b>{P("Program Studi Arsitektur", "Department of Architecture", lang)}</b>
    <p>{P("Fakultas Teknik Desain Inovasi", "Faculty of Engineering, Design, and Innovation", lang)}<br>Universitas Islam Indonesia<br>{P("Jalan Kaliurang KM 14,5, Sleman", "Jalan Kaliurang KM 14.5, Sleman", lang)}</p></div>
  <div><b>{P("Halaman", "Pages", lang)}</b><p>{links}</p></div>
</div>
<p class="cp">© 2026 {P("Program Studi Arsitektur", "Department of Architecture", lang)}, Universitas Islam Indonesia.</p>
</div></footer>"""


def P(idn, en, lang):
    return E(en if lang == "en" else idn)


EXTRA_CSS = """
html[lang="id"] .t-en{display:none!important}html[lang="en"] .t-id{display:none!important}
header nav a{white-space:nowrap!important}
@media (max-width:1079px){
  header .wrap{display:grid;height:auto;gap:8px 12px;padding:8px 20px 4px;
    grid-template-columns:1fr auto auto;
    grid-template-areas:"logo lang cta" "nav nav nav"}
  header .logo{grid-area:logo;min-width:0}
  header .logo b{font-size:13.5px}
  .langsw{grid-area:lang;margin:0}
  header .btn{grid-area:cta;padding:9px 14px;font-size:13px}
  header nav{grid-area:nav;width:100%;min-width:0;flex-wrap:nowrap;overflow-x:auto;
    gap:18px;scrollbar-width:none;padding-bottom:2px}
  header nav::-webkit-scrollbar{display:none}
  header nav a{white-space:nowrap;padding:9px 0;border-bottom-width:2px}
}

.pop{position:fixed;inset:0;background:#0b1120b8;display:grid;place-items:center;z-index:120;padding:20px}
.pop[hidden]{display:none}
.popbox{background:#fff;max-width:430px;padding:26px 26px 20px;position:relative;border-top:4px solid var(--gold);box-shadow:0 30px 80px #0006}
.popbox h3{font-size:23px;margin:8px 0 10px;letter-spacing:-.03em;line-height:1.15}
.popbox p{font-size:14px;color:#3a4260;line-height:1.6;margin-bottom:16px}
.popx{position:absolute;top:2px;right:4px;border:0;background:none;font-size:26px;line-height:1;cursor:pointer;color:#666;padding:10px 12px}
.popbox .later{display:block;margin-top:12px;background:none;border:0;color:#5a6480;font-size:12.5px;text-decoration:underline;cursor:pointer;padding:0}
.lang-wrap{display:none}.lang-wrap.on{display:block}
.dots{display:flex;gap:7px;align-items:center}
.dots span{display:block;width:16px;height:3px;background:#8c9ad2;opacity:.75;padding:0;border-radius:0}
.dots span.on{background:#FFD000;opacity:1;width:22px}
.btn.ghost{background:transparent;color:#fff;border:1.5px solid #7f8ec4}
.btn.ghost:hover{background:#fff;color:var(--deep);border-color:#fff}
.nofoto{display:grid;place-items:center;background:#e8ebf4;color:#8b93ab;font-family:var(--mono);font-size:10px;letter-spacing:.08em;flex:0 0 auto}
.rotctl{margin-top:18px}

.pcard img,.dcard img{filter:grayscale(1)}

body{padding-bottom:0!important}
html{background:#14245E}
footer{padding:24px 0 16px}
.cols{grid-template-columns:1.25fr .75fr 1.15fr;gap:18px 34px}
footer .cols p{line-height:1.45!important;margin-top:5px!important}
footer .cols p a{display:inline-block;line-height:1.5;padding:1px 0}
footer .cols > div:nth-child(2) p a,footer .cols > div:nth-child(3) p a{display:block}
footer .cols > div:nth-child(2) p,footer .cols > div:nth-child(3) p{columns:2;column-gap:26px}
footer .cols > div:nth-child(2) p br,footer .cols > div:nth-child(3) p br{display:none}
footer > .wrap > p{font-size:10.5px;margin-top:10px!important}
@media (max-width:700px){footer .cols{grid-template-columns:1fr 1fr;gap:16px 20px}footer .cols>div:first-child{grid-column:1/-1}footer .cols p{columns:1!important}footer{padding-bottom:22px}}
.ucbody{padding:clamp(22px,3vw,38px)}
.ucfig figcaption{padding:14px 18px;font-size:11.5px}
.pdiv{border:0;border-top:1px solid var(--line,#d8dce8);margin:24px 0}
.rot .rl{display:block;transition:opacity .3s ease,transform .3s ease,visibility 0s .3s}
.rot .rl.on{transition-delay:.15s,0s,0s}
/* ===== tahap 1: komponen baru ===== */
.stagebar{position:sticky;top:66px;z-index:45;background:var(--gold);color:#221c00;font-size:12px;text-align:center;padding:6px 12px;font-family:var(--mono);letter-spacing:.04em}
.langsw{display:flex;gap:2px;margin-left:auto;margin-right:14px;border:1px solid #ffffff40}
.langsw button{background:none;border:0;color:#c9d4f5;font:inherit;font-size:11.5px;letter-spacing:.06em;padding:5px 9px;cursor:pointer}
.langsw button[aria-pressed="true"]{background:#fff;color:var(--deep);font-weight:700}
.pgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:10px 0 26px}
.pcard{border:1px solid var(--line);background:#fff;padding:18px;display:flex;gap:16px;align-items:flex-start}
.pcard img{width:96px;height:124px;object-fit:cover;object-position:top center;border:1px solid var(--line);flex:0 0 auto}
.pcard .role{font-family:var(--mono);font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--navy);margin-bottom:6px}
.pcard h3{font-size:16px;line-height:1.25;letter-spacing:-.02em;margin-bottom:6px}
.pcard a{font-size:12.5px;color:var(--navy);text-decoration:none;border-bottom:1px solid #c3cdf0}
.pcard p{font-size:12px;color:var(--mut);line-height:1.5;margin-top:6px}
.yearnote{font-size:11.5px;color:var(--mut);font-style:italic;margin:-4px 0 18px}
.dgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:8px 0 30px}
.dcard{border:1px solid var(--line);background:#fff;display:flex;flex-direction:column}
.dcard img{width:100%;height:230px;background:#e8ebf4;object-fit:cover;object-position:top center}
.dcard .in{padding:14px 15px 18px}
.dcard h3{font-size:14.5px;line-height:1.3;letter-spacing:-.01em;margin-bottom:4px}
.dcard .em{font-size:11.5px;color:var(--navy);text-decoration:none;border-bottom:1px solid #d7ddf0;display:inline-block;margin-bottom:8px}
.dcard .ed{font-family:var(--mono);font-size:10.5px;color:#5a6480;line-height:1.5;margin-bottom:9px}
.dcard p{font-size:12px;color:#3a4260;line-height:1.55}
.labs{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.lab{border:1px solid var(--line);border-left:3px solid var(--navy);background:#fff;padding:20px}
.lab .mono{color:var(--navy)}
.lab h3{font-size:17px;letter-spacing:-.02em;margin:6px 0 8px}
.lab p{font-size:13px;color:#3a4260;line-height:1.6}
.newslist{display:grid;gap:0;border-top:1px solid var(--line)}
.nrow{display:grid;grid-template-columns:120px 1fr;gap:18px;padding:16px 0;border-bottom:1px solid var(--line);text-decoration:none;color:inherit}
.nrow:hover h3{color:var(--navy)}
.nrow .d{font-family:var(--mono);font-size:11px;color:var(--mut);padding-top:3px}
.nrow h3{font-size:16px;letter-spacing:-.02em;line-height:1.3;margin-bottom:5px}
.nrow p{font-size:12.5px;color:#3a4260;line-height:1.5}
.nrow .src{font-family:var(--mono);font-size:10px;color:#8b93a8;text-transform:uppercase;letter-spacing:.08em;margin-top:6px;display:block}
.maint{min-height:52vh;display:grid;place-items:center;text-align:center;padding:60px 20px}
.maint .box{max-width:520px}
.maint .mono{color:var(--navy)}
.maint h2{font-size:clamp(26px,4vw,40px);letter-spacing:-.03em;margin:10px 0 12px;line-height:1.05}
.maint p{color:var(--mut);font-size:14.5px;line-height:1.6;margin-bottom:18px}

.soonbar{background:#f4f6fb;border-bottom:1px solid var(--line);font-size:12px}
.soonbar .wrap{display:flex;align-items:center;gap:10px;overflow-x:auto;padding:8px 26px;scrollbar-width:none}
.soonbar::-webkit-scrollbar,.soonbar .wrap::-webkit-scrollbar{display:none}
.soonbar .sb-lab{color:#8a93ad;letter-spacing:.08em;text-transform:uppercase;font-size:10.5px;white-space:nowrap}
.soonbar a{color:#2a3146;text-decoration:none;white-space:nowrap;padding:5px 10px;border:1px solid #d8dce8;border-radius:999px}
.soonbar a:hover{border-color:var(--navy);background:#fff}
.uc{display:grid;grid-template-columns:1.1fr .9fr;background:#0e1a48;color:#fff}
.ucfig{margin:0;position:relative;min-height:320px}
.ucfig img{width:100%;height:100%;object-fit:cover;display:block}
.ucfig figcaption{position:absolute;left:0;right:0;bottom:0;padding:18px 20px;font-size:12.5px;line-height:1.5;color:#fff;text-shadow:0 1px 2px #0b1330;background:linear-gradient(transparent 0%,#08102acc 55%,#08102af2 100%)}
.ucbody{padding:clamp(26px,4vw,52px);display:flex;flex-direction:column;justify-content:center;gap:14px;align-items:flex-start}
.ucbody .mono{color:#FFD000;letter-spacing:.14em;font-size:11px;text-transform:uppercase}
.ucbody h1{font-size:clamp(26px,3.4vw,40px);line-height:1.05;letter-spacing:-.02em;margin:0}
.ucbody p{color:#c9d4f5;font-size:14.5px;line-height:1.65;margin:0;max-width:46ch}
.ucgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin-top:18px}
.ucgrid a{display:block;padding:14px 16px;border:1px solid var(--line);color:#2a3146;text-decoration:none;font-size:13.5px;background:#fff}
.ucgrid a:hover{border-color:var(--navy);background:#f7f9fd}
@media (max-width:900px){.uc{grid-template-columns:1fr}.ucfig{min-height:0}.ucfig img{height:auto;min-height:200px;aspect-ratio:16/9;object-fit:cover}}
.soonlist{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:8px}
.soonlist a{font-size:12px;border:1px solid var(--line);padding:6px 10px;text-decoration:none;color:#2a3146}
.soonlist a:hover{border-color:var(--navy)}
@media(max-width:900px){
 .pgrid,.labs,.dgrid{grid-template-columns:1fr}
 .dcard img{height:260px}
 .nrow{grid-template-columns:1fr;gap:4px}
 .langsw{margin-left:auto;margin-right:8px}
}

body{padding-bottom:0!important}
html{background:#14245E}
footer{padding:22px 0 16px}
footer .cols{grid-template-columns:230px minmax(0,1fr)!important;gap:8px 36px;align-items:start}
footer .cols>div{min-width:0}
footer .cols>div>b{font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:#8f9bc0}
footer .cols p{font-size:11.5px;line-height:1.65;margin-top:6px;color:#b9c3e2}
footer .cols>div:first-child p{line-height:1.6}
footer .cols>div:nth-child(2) p{line-height:2.05;columns:1!important;display:flex;flex-wrap:wrap;align-items:baseline}
footer .cols>div:nth-child(2) p a{display:inline;color:#cfd7ee;text-decoration:none;padding:0 0 0 0}
footer .cols>div:nth-child(2) p a:hover{color:#FFD000}
footer .cols>div:nth-child(2) p a{white-space:nowrap}
footer .cols>div:nth-child(2) p a:not(:last-child):after{content:"·";margin:0 .5em;color:#7d8ab8}
footer .cp{font-size:10.5px!important;margin-top:12px!important;color:#8f9bc0}
@media (max-width:700px){footer .cols{grid-template-columns:1fr;gap:14px}footer .cols>div:nth-child(2) p{line-height:1.95}}

@media (max-width:1079px){
  .mi{display:flex;align-items:center;gap:18px}
  .mi>a:after{display:none}
  .mi .sub{position:static;display:flex;gap:18px;min-width:0;background:none;border:0;box-shadow:none;padding:0}
  .mi .sub a{padding:9px 0;font-size:13px}
}

@media (min-width:901px){.uc{min-height:calc(100vh - 268px)}}

@media (min-width:1080px){
  .mi{position:relative}
  .mi>a{display:inline-flex;align-items:center;gap:5px}
  .mi>a:after{content:"";width:0;height:0;border-left:3.5px solid transparent;border-right:3.5px solid transparent;border-top:4px solid currentColor;opacity:.7}
  .mi .sub{position:absolute;left:0;top:calc(100% + 12px);min-width:216px;background:#fff;
    border:1px solid #d9deec;box-shadow:0 26px 54px #0b133048;padding:6px;display:none;z-index:80}
  .mi .sub a{display:block;padding:8px 10px;font-size:12.5px;color:#14245E;text-decoration:none;white-space:nowrap}
  .mi .sub a:hover{background:#f2f5fc;color:#0b1330}
  .mi:hover .sub,.mi:focus-within .sub{display:block}
}

@media (min-width:1080px){
  header nav{align-items:stretch}
  header .mi{display:flex;align-items:stretch}
  header .mi>a{display:flex;align-items:center;gap:5px;padding:22px 0;line-height:normal}
}
"""


def head(lang):
    t = "Arsitektur UII" if lang == "id" else "Architecture at UII"
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t} | Program Studi Arsitektur</title>
<link rel="icon" href="data:,">
<style>{CSS}{EXTRA_CSS}</style></head><body>"""

SCRIPT = """
<script>
const LS='prodi-lang';
let lang=new URLSearchParams(location.search).get('lang')||localStorage.getItem(LS)||'id';
function show(p){
  if(!document.querySelector('#lang-'+lang+' .page[data-p="'+p+'"]')) p='segera';
  document.querySelectorAll('.page').forEach(function(el){
    var own=el.closest('.lang-wrap').id==='lang-'+lang;
    el.classList.toggle('on', own && el.dataset.p===p);
  });
  document.querySelectorAll('[data-go]').forEach(function(a){
    if(a.dataset.go===p) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current');
  });
  history.replaceState(null,'','#'+p); window.scrollTo(0,0);
}
function setLang(l){
  lang=l; document.documentElement.lang=l;
  document.title = l==='en' ? 'Architecture UII | Department of Architecture' : 'Arsitektur UII | Program Studi Arsitektur';
  document.querySelectorAll('.lang-wrap').forEach(function(w){w.classList.toggle('on', w.id==='lang-'+l);});
  document.querySelectorAll('.langsw button').forEach(function(b){b.setAttribute('aria-pressed', String(b.dataset.l===l));});
  try{localStorage.setItem(LS,l);}catch(e){}
  show(location.hash.slice(1)||'beranda');
}
document.addEventListener('click',function(e){
  var b=e.target.closest('[data-l]'); if(b){setLang(b.dataset.l); return;}
  var a=e.target.closest('[data-go]'); if(a){e.preventDefault(); show(a.dataset.go);}
});
document.querySelectorAll('.rot').forEach(function(rot){
  var items=[].slice.call(rot.querySelectorAll('.rl'));
  var dots=[].slice.call(rot.closest('.page').querySelectorAll('.dots span'));
  var i=0, timer=null, stop=false;
  function go(n){
    items[i].classList.remove('on'); if(dots[i]) dots[i].classList.remove('on');
    i=(n+items.length)%items.length;
    items[i].classList.add('on'); if(dots[i]) dots[i].classList.add('on');
  }
  function tick(){if(!stop) go(i+1);}
  function start(){if(!stop && !timer) timer=setInterval(tick,6000);}
  function halt(){clearInterval(timer); timer=null;}
  rot.addEventListener('mouseenter',halt); rot.addEventListener('mouseleave',start);
  rot.addEventListener('touchstart',halt,{passive:true});
  document.addEventListener('visibilitychange',function(){document.hidden?halt():start();});
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){stop=true;} else {start();}
});
function popNow(){return document.querySelector('#lang-'+lang+' .pop');}
function shutPop(){
  document.querySelectorAll('.pop').forEach(function(p){p.hidden=true;});
  try{sessionStorage.setItem('pop','1');}catch(e){}
}
document.addEventListener('click',function(e){
  if(e.target.closest('.popx')||e.target.closest('.pop .later')||e.target.classList.contains('pop')){shutPop();}
});
document.addEventListener('keydown',function(e){if(e.key==='Escape')shutPop();});
try{
  if(!sessionStorage.getItem('pop')) setTimeout(function(){
    var p=popNow();
    if(p){p.hidden=false; var b=p.querySelector('.btn'); if(b)b.focus();}
  },14000);
}catch(e){}
setLang(lang);
window.addEventListener('load',function(){show(location.hash.slice(1)||'beranda');});
</script>"""


def main():
    out = head("id") + header() + body("id") + body("en") + SCRIPT + "</body></html>"
    OUT.write_text(out, encoding="utf-8")
    print("tulis", OUT.name, len(out.encode("utf-8")), "bytes")
    pages = out.count('class="page')
    print("blok halaman", pages, "| dosen", len(LECT), "| kabar", len(NEWS), "| caption", len(CAPTIONS))


if __name__ == "__main__":
    main()