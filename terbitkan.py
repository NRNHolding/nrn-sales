# -*- coding: utf-8 -*-
"""Cap versi + versi.txt + catatan.txt sekaligus.

Jalankan SEBELUM commit tiap kali index.html berubah:

    python -I terbitkan.py

Ketiganya harus selalu sama. Kalau versi.txt dinaikkan sendiri tanpa
mengganti cap di index.html, tiap orang akan melihat ajakan update yang
tidak pernah hilang walau sudah ditekan -- karena versi yang terpasang
tidak pernah menyusul versi.txt.

Tambahkan catatan perubahan di CATATAN-VERSI.json, entri paling atas,
dengan "v" dikosongkan. Skrip ini yang mengisinya dengan cap barunya.
"""
import io, json, re, sys, datetime

cap = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')

f = io.open('index.html', encoding='utf-8', newline=''); s = f.read(); f.close()
nl = '\r\n' if '\r\n' in s else '\n'
t = s.replace('\r\n', '\n')
pola = r'const VERSI = "[^"]*";'
if len(re.findall(pola, t)) != 1:
    sys.exit('index.html: cap versi tidak ketemu persis satu kali')
t = re.sub(pola, 'const VERSI = "%s";' % cap, t)
io.open('index.html', 'w', encoding='utf-8', newline='').write(t.replace('\n', nl))

io.open('versi.txt', 'w', encoding='utf-8', newline='\n').write(cap + '\n')

D = json.load(io.open('CATATAN-VERSI.json', encoding='utf-8'))
if not isinstance(D, list) or not D:
    sys.exit('CATATAN-VERSI.json harus daftar dan tidak boleh kosong')
if not D[0].get('v'):
    D[0]['v'] = cap
D.sort(key=lambda x: x.get('v', ''), reverse=True)
io.open('CATATAN-VERSI.json', 'w', encoding='utf-8', newline='\n').write(
    json.dumps(D, ensure_ascii=False, indent=2) + '\n')
# catatan.txt, bukan .json: repo situs ini menolak berkas .json.
io.open('catatan.txt', 'w', encoding='utf-8', newline='\n').write(
    json.dumps(D, ensure_ascii=False) + '\n')

print('terbit %s  ->  index.html, versi.txt, catatan.txt' % cap)
