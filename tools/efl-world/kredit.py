import json,html
R=json.load(open('lpc_resolved.json'))
rows=[c for k,c in sorted(R['credits'].items())]
def link(u): return '<a href="%s" rel="noopener">%s</a>'%(html.escape(u),html.escape(u.replace('https://','')))
def li(c):
    return '<tr><td><code>%s</code></td><td>%s</td><td>%s</td><td>%s</td></tr>'%(html.escape(c['file']),html.escape(', '.join(c.get('authors',[]))),html.escape(', '.join(c.get('licenses',[]))),'<br>'.join(link(u) for u in c.get('urls',[])))
tiles=[("LPC City Outside","Reemax; Lanea Zimmerman (Sharm), Tuomo Untinen, Hyptosis, Guido Bos, Johann C, Johannes Sjölund, Xenodora, William Thompson, daneeklu, wulax","CC-BY-SA 3.0 / GPL 3.0 / GPL 2.0","https://opengameart.org/content/lpc-city-outside","Dinding, atap, jendela, pintu, lantai batu, kolam, lampu jalan, patung, bendera, perahu, pot tanaman"),
("Liberated Pixel Cup (LPC) Base Assets","Lanea Zimmerman (Sharm), Stephen Challener (Redshrike), dkk.","CC-BY-SA 3.0 / GPL 3.0","https://opengameart.org/content/liberated-pixel-cup-lpc-base-assets-sprites-map-tiles","Rumput, bunga, kanopi pohon"),
("LPC Modern Streets","Faufilage","CC0","https://opengameart.org/content/lpc-modern-streets","Trotoar, aspal, retakan jalan"),
("LPC Modern Car Additions","Blue Moon Bear; berdasar karya Skorpio dan Baŝto","CC-BY-SA 3.0 / GPL 3.0","https://opengameart.org/content/lpc-modern-car-additions","Mobil (diperkecil, warna diolah ulang oleh proyek Cuarentena)"),
("Pixel Asset Workshop — Frontier Outpost","daetz-coder","CC0","https://github.com/daetz-coder/pixel-asset-workshop","Efek debu saat dipukul"),
("LPC Revised: The Office","Eliza Wyatt, Lanea Zimmerman (Sharm)","CC-BY-SA 3.0 / OGA-BY 3.0","https://opengameart.org/content/lpc-revised-the-office","Tempat sampah, meja, laptop, TV, dispenser, papan tulis"),
("LPC interior: rumah sakit & perabot (OGA node 96827)","Para kontributor LPC (lihat halaman sumber)","CC-BY-SA 3.0","https://opengameart.org/node/96827","Rak buku, lemari, kursi, kulkas, tanaman, kardus"),
("Beds","bleutailfly, Jordan Irwin (AntumDeluge)","CC-BY-SA 3.0","https://opengameart.org/content/beds","Kasur kayu. Furnitur diambil lewat repo Cuarentena (CamiloR0912), warna diolah ulang"),
("Furnitur 3 segmen & Monumen EFL WORLD","Tim EFL Portal","Gambar prosedural milik proyek","https://eflportal.cloud","Sebagian besar dari 76 furnitur (ranjang emas, piano, biliar, akuarium, dll.) dan monumen di alun-alun digambar ulang dengan kode")]
trows=''.join('<tr><td><b>%s</b><div class="m">%s</div></td><td>%s</td><td>%s</td><td>%s</td></tr>'%(html.escape(a),html.escape(e),html.escape(b),html.escape(c),link(d)) for a,b,c,d,e in tiles)
page=open('kredit_tpl.html').read().replace('{TROWS}',trows).replace('{ROWS}',''.join(li(c) for c in rows))
open('/home/claude/eflportal/kredit.html','w').write(page); print(len(rows))
