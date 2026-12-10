"""Kontrak editorial RC2; kandungan naratif sebenar dinilai pengarang."""
from kontrak_v16 import wajib

ALIRAN = ("Sambungkan perenggan melalui persepsi, tafsiran dan pilihan watak. "
          "Jika tiga ayat berturut-turut sekadar menyenaraikan gerak, gabungkan gerak dengan sebab atau akibatnya. "
          "Simpan ayat pendek tersendiri untuk hentakan yang mengubah makna. Kekalkan dialog yang bersahaja.")
KAMERA = ('id_detik','pov','pasangan','kehendak_pov','ruang_dan_posisi','perubahan_tubuh',
          'bunyi','visual','deria_utama','isyarat_pasangan','peralihan','akibat_hubungan',
          'tafsiran_emosi','pilihan','perubahan_makna_sauh')
ARKA = ('watak','kepercayaan_awal','pilihan_dalam_adegan','kesan_selepas','bukti_adegan_susulan')

def semak_kad(isi, peserta):
    fokus=set()
    ids=set()
    for d in isi['kamera_detik']:
        wajib(isinstance(d,dict) and all(isinstance(d.get(k),str) and d[k].strip() for k in KAMERA),'KAMERA_MEDAN','detik')
        wajib(d['pov']!=d['pasangan'] and d['id_detik'] not in ids,'KAMERA_IDENTITI',d['id_detik'])
        wajib({d['pov'],d['pasangan']}<=peserta,'KAMERA_PESERTA',d['pov'])
        ids.add(d['id_detik'])
        fokus.add(d['pov'])
    wajib(len(peserta)>=2 and fokus==peserta,'KAMERA_DUA_FOKUS',str(fokus))
    arka=isi['arka_watak']
    wajib(all(isinstance(a,dict) and all(isinstance(a.get(k),str) and a[k].strip() for k in ARKA) for a in arka),'ARKA_MEDAN','arka_watak')
    wajib(len(arka)==len(peserta) and {a['watak'] for a in arka}==peserta,'ARKA_PESERTA','arka_watak')

def irama_perenggan(teks):
    from pelaksana_audit_mutu import ayat_naratif
    from re import findall, split
    hasil=[]
    for i,p in enumerate(split(r'\n\s*\n',teks),1):
        ayat=ayat_naratif(p)
        panjang=[len(findall(r"[^\W_]+(?:-[^\W_]+)*",a)) for a in ayat]
        if len(panjang)>=6 and sum(0<n<=6 for n in panjang)/len(panjang)>=0.6:
            hasil.append(f'Perenggan {i}: sekurang-kurangnya 60% ayat mempunyai enam perkataan atau kurang.')
        larian=0
        for j,n in enumerate(panjang,1):
            larian=larian+1 if 0<n<=6 else 0
            if larian==3:
                hasil.append(f'Perenggan {i}, ayat {j-2}–{j}: {panjang[j-3:j]} perkataan')
    return hasil
