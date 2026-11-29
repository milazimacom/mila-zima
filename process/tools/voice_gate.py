# Reference code: speaker-identity similarity (ECAPA), median pitch and brightness of a vocal against a reference recording.
#!/usr/bin/env python3
"""Mila ses kapısı: bir kaydın vokalini referans sese (Porcelain) göre ölçer.

  python3 kapi.py referans <ses>  [--ad porcelain]      referansı kur
  python3 kapi.py olc <ses> [<ses> ...] [--vokal]       kayıtları ölç
  python3 kapi.py tablo                                 ölçülenlerin sıralı tablosu

Ölçülen üç şey:
  kimlik     konuşmacı-kimliği modeli (ECAPA) benzerliği, 0-1
  perde      medyan perde farkı, yarım ses (eksi = referanstan pes)
  parlaklık  tını ağırlık merkezi farkı, yüzde

Eşikler ÖNERİDİR (kullanıcı onayı olmadan kilitlenmez). Kapı kimlik KANITLAMAZ:
18 Kas 2026 ölçümünde yabancı bir Suno sesi Porcelain'e 0,87 verdi. Kapının işi
aynı şarkının kayıtlarını sıralamak ve uzak düşeni ayıklamaktır.
Hiçbir ses çalınmaz. İş parçacığı sınırı: SES_KAPISI_IS (varsayılan 8).
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile, time

IS = int(os.environ.get('SES_KAPISI_IS', '8'))
os.environ.setdefault('OMP_NUM_THREADS', str(IS))
os.environ.setdefault('MKL_NUM_THREADS', str(IS))

import numpy as np
import soundfile as sf
import librosa
import torch

torch.set_num_threads(IS)
KOK = os.path.dirname(os.path.abspath(__file__))
SR = 16000
ESIK = {  # ÖNERİ; kilitli değil
    'kimlik_yakin': 0.87, 'kimlik_uzak': 0.84,
    'perde_yakin': 2.0, 'perde_uzak': 4.0,          # yarım ses, mutlak
    'parlaklik_yakin': 8.0, 'parlaklik_uzak': 15.0,  # yüzde, mutlak
}


def ad_yap(yol):
    a = os.path.splitext(os.path.basename(yol))[0]
    return a.lower().replace(' ', '-')


def ozet_kimlik(yol):
    h = hashlib.sha1()
    st = os.stat(yol)
    h.update(f'{os.path.abspath(yol)}|{st.st_size}|{int(st.st_mtime)}'.encode())
    return h.hexdigest()[:12]


def vokal_ayir(yol, ad):
    """htdemucs ile vokal kanalı; sonucu vokal/<ad>.flac olarak saklar."""
    hedef = os.path.join(KOK, 'vokal', ad + '.flac')
    iz = hedef + '.kaynak'
    kim = ozet_kimlik(yol)
    if os.path.exists(hedef) and os.path.exists(iz) and open(iz).read().strip() == kim:
        return hedef
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    tmp = tempfile.mkdtemp(prefix='seskapi-')
    try:
        giris = os.path.join(tmp, 'g.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', yol, '-ac', '2', '-ar', '44100', giris], check=True)
        subprocess.run(['nice', '-n', '10', sys.executable, '-m', 'demucs', '-n', 'htdemucs', '--two-stems', 'vocals',
                        '-d', 'cpu', '-j', '1', '-o', tmp, giris], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        v = os.path.join(tmp, 'htdemucs', 'g', 'vocals.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, hedef], check=True)
        open(iz, 'w').write(kim)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return hedef


def yukle(p):
    y, sr = sf.read(p, always_2d=True)
    y = y.mean(axis=1).astype(np.float32)
    if sr != SR:
        y = librosa.resample(y, orig_sr=sr, target_sr=SR)
    return y


def dilimler(y, sn=4.0, adim=2.0):
    """Vokalin gerçekten olduğu 4 sn'lik dilimler ve başlangıç saniyeleri."""
    hop = 160
    rms = librosa.feature.rms(y=y, frame_length=400, hop_length=hop)[0]
    tepe = np.percentile(rms, 95) + 1e-9
    aktif = rms > tepe * 10 ** (-30 / 20)
    n = int(sn * SR)
    out, bas_sn = [], []
    for bas in range(0, len(y) - n, int(adim * SR)):
        f0, f1 = bas // hop, (bas + n) // hop
        if aktif[f0:f1].mean() >= 0.6:
            d = y[bas:bas + n]
            out.append(d / (np.abs(d).max() + 1e-9) * 0.9)
            bas_sn.append(bas / SR)
    return out, bas_sn


def akustik(y):
    f0, vf, _ = librosa.pyin(y, fmin=110, fmax=880, sr=SR, frame_length=1024, hop_length=320)
    f = f0[vf & ~np.isnan(f0)]
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=320)) ** 2
    fr = librosa.fft_frequencies(sr=SR, n_fft=1024)
    en = S.sum(axis=1)
    return {
        'f0_medyan': float(np.median(f)), 'f0_p10': float(np.percentile(f, 10)), 'f0_p90': float(np.percentile(f, 90)),
        'agirlik_merkezi': float((fr * en).sum() / en.sum()), 'ust_oran': float(en[fr > 3000].sum() / en.sum()),
    }


_ecapa = None


def gom(ds):
    global _ecapa
    if _ecapa is None:
        import warnings, logging
        warnings.filterwarnings('ignore'); logging.disable(logging.WARNING)
        from speechbrain.inference.speaker import EncoderClassifier
        _ecapa = EncoderClassifier.from_hparams(source='speechbrain/spkrec-ecapa-voxceleb',
                                                savedir=os.path.join(KOK, 'model'), run_opts={'device': 'cpu'})
    out = []
    with torch.no_grad():
        for i in range(0, len(ds), 32):
            out.append(_ecapa.encode_batch(torch.tensor(np.stack(ds[i:i + 32]))).squeeze(1).numpy())
    e = np.concatenate(out)
    return e / np.linalg.norm(e, axis=1, keepdims=True)


def birim(v):
    return v / np.linalg.norm(v)


def cikar(yol, ad, vokal):
    v = yol if vokal else vokal_ayir(yol, ad)
    y = yukle(v)
    ds, bas = dilimler(y)
    if len(ds) < 8:
        raise SystemExit(f'{ad}: vokalli dilim çok az ({len(ds)})')
    e = gom(ds)
    ak = akustik(np.concatenate(ds[:: max(1, len(ds) // 40)][:40]))
    return e, np.array(bas), ak


def ref_yukle(ad):
    p = os.path.join(KOK, 'referans', ad + '.npz')
    if not os.path.exists(p):
        raise SystemExit(f'referans yok: {p} (önce: kapi.py referans <ses>)')
    d = np.load(p, allow_pickle=True)
    return d['e'], json.loads(str(d['bilgi']))


def cmd_referans(a):
    ad = a.ad or ad_yap(a.ses)
    e, bas, ak = cikar(a.ses, ad, a.vokal)
    merkez = birim(e.mean(0))
    # referansın kendi dilimleri, kendisi çıkarılmış merkeze göre (kapının doğal tavanı)
    kendi = np.array([float(e[i] @ birim(np.delete(e, i, 0).mean(0))) for i in range(len(e))])
    h = len(e) // 2
    bilgi = {'ad': ad, 'kaynak': os.path.abspath(a.ses), 'tarih': time.strftime('%Y-%m-%d %H:%M'), 'dilim': len(e),
             'akustik': ak, 'kendi_dilim_medyan': float(np.median(kendi)), 'kendi_dilim_p10': float(np.percentile(kendi, 10)),
             'iki_yari': float(birim(e[:h].mean(0)) @ birim(e[h:].mean(0)))}
    os.makedirs(os.path.join(KOK, 'referans'), exist_ok=True)
    np.savez(os.path.join(KOK, 'referans', ad + '.npz'), e=e, bas=bas, bilgi=json.dumps(bilgi, ensure_ascii=False))
    print(json.dumps(bilgi, ensure_ascii=False, indent=1))


def derece(deger, yakin, uzak, buyuk_iyi=False):
    if buyuk_iyi:
        return 'yakın' if deger >= yakin else ('uzak' if deger < uzak else 'sınırda')
    return 'yakın' if abs(deger) <= yakin else ('uzak' if abs(deger) > uzak else 'sınırda')


def olc_bir(yol, ad, vokal, ref_e, ref_b):
    e, bas, ak = cikar(yol, ad, vokal)
    rm = birim(ref_e.mean(0))
    kimlik = float(birim(e.mean(0)) @ rm)
    dilim = e @ rm
    perde = 12 * np.log2(ak['f0_medyan'] / ref_b['akustik']['f0_medyan'])
    parl = (ak['agirlik_merkezi'] / ref_b['akustik']['agirlik_merkezi'] - 1) * 100
    dr = {'kimlik': derece(kimlik, ESIK['kimlik_yakin'], ESIK['kimlik_uzak'], True),
          'perde': derece(perde, ESIK['perde_yakin'], ESIK['perde_uzak']),
          'parlaklik': derece(parl, ESIK['parlaklik_yakin'], ESIK['parlaklik_uzak'])}
    hukum = 'UZAK' if 'uzak' in dr.values() else ('YAKIN' if set(dr.values()) == {'yakın'} else 'SINIRDA')
    sira = np.argsort(dilim)[: max(3, len(dilim) // 10)]
    r = {'ad': ad, 'kaynak': os.path.abspath(yol), 'referans': ref_b['ad'], 'tarih': time.strftime('%Y-%m-%d %H:%M'),
         'dilim': len(e), 'kimlik': round(kimlik, 3), 'dilim_medyan': round(float(np.median(dilim)), 3),
         'dilim_p10': round(float(np.percentile(dilim, 10)), 3),
         'perde_yarim_ses': round(float(perde), 2), 'f0_medyan': round(ak['f0_medyan'], 1),
         'f0_p10': round(ak['f0_p10'], 1), 'f0_p90': round(ak['f0_p90'], 1),
         'parlaklik_yuzde': round(float(parl), 1), 'agirlik_merkezi': round(ak['agirlik_merkezi'], 1),
         'derece': dr, 'hukum_oneri': hukum,
         'en_uzak_yerler_sn': sorted(round(float(bas[i]), 1) for i in sira),
         'zaman': [[round(float(b), 1), round(float(s), 3)] for b, s in zip(bas, dilim)]}
    os.makedirs(os.path.join(KOK, 'sonuc'), exist_ok=True)
    json.dump(r, open(os.path.join(KOK, 'sonuc', ad + '.json'), 'w'), ensure_ascii=False, indent=1)
    return r


def satir(r):
    return '%-30s kimlik %.2f (%-7s) | perde %+5.1f ys %3.0f Hz (%-7s) | parlaklık %+5.1f%% (%-7s) | %s' % (
        r['ad'][:30], r['kimlik'], r['derece']['kimlik'], r['perde_yarim_ses'], r['f0_medyan'], r['derece']['perde'],
        r['parlaklik_yuzde'], r['derece']['parlaklik'], r['hukum_oneri'])


def cmd_olc(a):
    ref_e, ref_b = ref_yukle(a.referans)
    for yol in a.ses:
        ad = a.ad if (a.ad and len(a.ses) == 1) else ad_yap(yol)
        r = olc_bir(yol, ad, a.vokal, ref_e, ref_b)
        print(satir(r), flush=True)
        if a.ayrinti:
            print('   en uzak yerler (sn):', r['en_uzak_yerler_sn'], '| dilim medyan %.2f, p10 %.2f' % (r['dilim_medyan'], r['dilim_p10']))


def cmd_tablo(a):
    import glob
    _, ref_b = ref_yukle(a.referans)
    rs = [json.load(open(p)) for p in glob.glob(os.path.join(KOK, 'sonuc', '*.json'))]
    rs = [r for r in rs if r['referans'] == ref_b['ad']]
    print('referans: %s | kendi iki yarısı %.2f | perde %.0f Hz | merkez %.0f Hz | eşikler ÖNERİ' % (
        ref_b['ad'], ref_b['iki_yari'], ref_b['akustik']['f0_medyan'], ref_b['akustik']['agirlik_merkezi']))
    for r in sorted(rs, key=lambda r: -r['kimlik']):
        print(satir(r))


def main():
    ap = argparse.ArgumentParser(description='Mila ses kapısı')
    alt = ap.add_subparsers(dest='komut', required=True)
    p = alt.add_parser('referans'); p.add_argument('ses'); p.add_argument('--ad'); p.add_argument('--vokal', action='store_true')
    p.set_defaults(f=cmd_referans)
    p = alt.add_parser('olc'); p.add_argument('ses', nargs='+'); p.add_argument('--ad'); p.add_argument('--referans', default='porcelain')
    p.add_argument('--vokal', action='store_true', help='dosya zaten yalnız vokal'); p.add_argument('--ayrinti', action='store_true')
    p.set_defaults(f=cmd_olc)
    p = alt.add_parser('tablo'); p.add_argument('--referans', default='porcelain'); p.set_defaults(f=cmd_tablo)
    a = ap.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
