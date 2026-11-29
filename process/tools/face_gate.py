# Reference code. Paths and thresholds are ours; `olc.py` and `mila.json` are the measurement module and the character record.
#!/usr/bin/env python3
"""Mila kapısı: bir görüntü Mila kaydına (mila.json) uyuyor mu? Uymayan kare hiçbir işte kullanılmaz.

  python3 kapi.py <görüntü...>            sahne kipi: kimlik kesin, renk ve doku uyarı (ışık rengi değiştirir)
  python3 kapi.py --atlas <görüntü...>    atlas kipi: nötr ışıklı başvuru karesi; renk, oran ve doku da kesin
  python3 kapi.py --yuzsuz <görüntü...>   arkadan çekim: yüz aranmaz (bu bayrak yoksa yüzsüz kare KALIR)
  python3 kapi.py --sacsiz <görüntü...>   saç toplu: saç rengi ölçülmez
  python3 kapi.py --json sonuc.json ...   sonuçları dosyaya da yazar

Her görüntü için kontrol/<ad>.jpg üretir: aday yüz kilit yüzün yanında (dövme, halka, çil gözle bakılır).
Çıkış kodu: hepsi GEÇTİ ise 0, biri KALDI ise 1.
"""
import sys, os, json
K = os.path.dirname(os.path.abspath(__file__)) + '/'
import cv2, numpy as np
import olc

KAYIT = json.load(open(K + 'mila.json'))
E = KAYIT['kapi']
_kilit = None
_kucuk = {}


def kilit_doku(px):
    """Kilit yüzün dokusu, adayla aynı yüz boyuna küçültülerek (küçük yüz doğal olarak daha az ayrıntı taşır; haksız kıyas olmasın)."""
    k = kilit(); o = min(1.0, px / k['yuz_px']); a = round(o, 1)
    if a not in _kucuk:
        im = cv2.imread(K + '../' + KAYIT['kaynak']['yuz'])
        _kucuk[a] = olc.yuz(cv2.resize(im, None, fx=a, fy=a, interpolation=cv2.INTER_AREA))['doku'] if a < 1 else k['doku']
    return _kucuk[a]


def kilit():
    global _kilit
    if _kilit is None: _kilit = olc.yuz(cv2.imread(K + '../' + KAYIT['kaynak']['yuz']))
    return _kilit


def denetle(yol, atlas=False, yuzsuz=False, sacsiz=False):
    img = cv2.imread(yol); ad = os.path.splitext(os.path.basename(yol))[0]
    s = {'ad': ad, 'kaldi': [], 'uyari': [], 'olcu': {}}
    if img is None: s['kaldi'].append('dosya okunamadı'); return s
    o = olc.yuz(img); k = kilit()
    if o is None: (s['uyari'] if yuzsuz else s['kaldi']).append('yüz bulunamadı' + (' (arkadan çekim): gözle bak' if yuzsuz else ': arkadan çekimse --yuzsuz ile çalıştır'))
    else:
        b = float(o['gomu'] @ k['gomu']); s['olcu'].update(benzerlik=round(b, 2), yuz_px=o['yuz_px'])
        if 'oran' in o:
            s['olcu'].update(donus=o['donus'], agiz=o['agiz_acik'], goz=o['goz_acik'])
            profil = abs(o['donus']) > 45; ifade = o['agiz_acik'] > 0.30 or o['goz_acik'] < 0.27; onden = abs(o['donus']) <= 35
            tur = 'profil' if profil else 'ifade' if ifade else 'sakin_kucuk' if o['yuz_px'] < 200 else 'sakin'
            esik = E['benzerlik'][tur]; s['olcu']['tur'] = tur
            if b < esik: s['kaldi'].append('yüz benzerliği %.2f < %.2f (%s)' % (b, esik, tur))
            def renk(alan, ad2):
                if alan not in o or not onden or (alan == 'iris' and (not atlas or o['goz_acik'] < 0.27)): return   # göz rengi yalnız atlas karesinde: kapalı göz güvenilir ayırt edilemiyor
                d = olc.de(o[alan], KAYIT['renk'][alan]['lab']); s['olcu'][alan + '_dE'] = d; s['olcu'][alan + '_hex'] = o[alan + '_hex']
                if d > E['renk_dE'][alan]: (s['kaldi'] if atlas else s['uyari']).append('%s rengi kilitten uzak (dE %.1f > %s)' % (ad2, d, E['renk_dE'][alan]))
            renk('ten', 'ten'); renk('iris', 'göz')
            if not sacsiz: renk('sac', 'saç')   # toplu saçta yama duvara düşer: --sacsiz
            if 'doku' in o and o['yuz_px'] >= 250 and onden:
                oran = o['doku'] / kilit_doku(o['yuz_px']); s['olcu']['doku'] = round(oran, 2)
                if oran < E['doku_en_az']: (s['kaldi'] if atlas else s['uyari']).append('cilt pürüzsüz: doku kilidin %%%d\'i' % round(oran * 100))
            if 'doku' in o and o['yuz_px'] >= 450 and onden:
                s['olcu']['doku_mutlak'] = o['doku']
                if o['doku'] < KAYIT['doku'].get('ham_en_az', 0): s['uyari'].append('cilt düz (doku %.1f < %s): parlak, pürüzsüz görünüm riski, gözle bak' % (o['doku'], KAYIT['doku']['ham_en_az']))
            if tur == 'sakin' and abs(o['donus']) <= 20:
                sap = {a: round((o['oran'][a] / v - 1) * 100) for a, v in KAYIT['yuz_oran'].items()}
                kotu = {a: v for a, v in sap.items() if abs(v) > E['oran_sapma_yuzde']}; s['olcu']['oran_en_cok'] = max(abs(v) for v in sap.values())
                if kotu: (s['kaldi'] if atlas else s['uyari']).append('yüz oranı sapması: ' + ', '.join('%s %%%+d' % kv for kv in kotu.items()))
        os.makedirs(K + 'kontrol', exist_ok=True)
        a = cv2.resize(o['kesit'], (640, 640)); c = cv2.resize(k['kesit'], (640, 640))
        cv2.imwrite(K + 'kontrol/%s.jpg' % ad, np.hstack([c, np.full((640, 8, 3), 255, np.uint8), a]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    g = olc.govde(img)
    if g:
        for a in (KAYIT['govde_oran'] if not g['kol_degdi'] else ('bel/boy', 'ic_bacak/boy')):
            if a not in KAYIT['govde_oran'] or KAYIT['govde_oran'][a] is None: continue
            sap = round((g['oran'][a] / KAYIT['govde_oran'][a] - 1) * 100); s['olcu'][a] = g['oran'][a]
            if abs(sap) > E['govde_sapma_yuzde']: s['kaldi'].append('gövde %s %%%+d' % (a, sap))
        if g['kol_degdi']: s['uyari'].append('kollar gövdeye değiyor: kalça ve uyluk ölçülemedi')
    s['gozle'] = KAYIT['gozle_bakilacak']
    s['sonuc'] = 'KALDI' if s['kaldi'] else 'GEÇTİ'
    return s


if __name__ == '__main__':
    a = sys.argv[1:]; atlas = '--atlas' in a; yuzsuz = '--yuzsuz' in a; sacsiz = '--sacsiz' in a; a = [x for x in a if x not in ('--atlas', '--yuzsuz', '--sacsiz')]; cikti = None
    if '--json' in a: i = a.index('--json'); cikti = a[i + 1]; del a[i:i + 2]
    hepsi = [denetle(y, atlas, yuzsuz, sacsiz) for y in a]
    for s in hepsi:
        print('%-6s %-22s %s' % (s['sonuc'], s['ad'][:22], ' '.join('%s=%s' % kv for kv in s['olcu'].items())))
        for m in s['kaldi']: print('         KALDI: ' + m)
        for m in s['uyari']: print('         uyarı: ' + m)
    if cikti: json.dump(hepsi, open(cikti, 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if any(s['kaldi'] for s in hepsi) else 0)
