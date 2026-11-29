# Reference code: face detection, embedding similarity, skin/hair/iris colour in CIELAB, texture. Needs insightface, opencv, scikit-image.
"""Mila ölçüm kitaplığı. Bir görüntüden yüz, renk, doku ve gövde ölçülerini çıkarır.
Kayıt (karakter/mila.json) ve kapı (karakter/kapi.py) bu ölçüleri kullanır.

  yuz(img)   -> {benzerlik için gömü, oranlar, renkler, doku, bakış açısı} ya da None
  govde(img) -> {oranlar} ya da None   (tam boy, ayakta, önden)

Not: oranlar 3B yüz ağı uzaklıklarıyla hesaplanır (başın dönüşünden az etkilenir); yine de 25 dereceden
fazla dönük ya da ağzı açık yüzde oran karşılaştırması yapılmaz, kapı bunu kendisi atlar.
"""
import sys, math
sys.path.insert(0, './klip/03'); import ortsinir  # iş parçacığı sınırı (insightface'ten önce)
import cv2, numpy as np
from skimage.color import rgb2lab, deltaE_ciede2000

_app = None; _rb = None


def _insight():
    global _app
    if _app is None:
        from insightface.app import FaceAnalysis
        _app = FaceAnalysis(name='buffalo_l', providers=['CPUExecutionProvider'], allowed_modules=['detection', 'recognition', 'landmark_3d_68'])
        _app.prepare(ctx_id=-1, det_size=(960, 960))
    return _app


def _bul(img):
    """En büyük yüz. Kadrajı dolduran yüzü bulucu kaçırır; çevresine gri dolgu ekleyip yeniden dener."""
    dolgu = 0; fs = _insight().get(img)
    for oran in (0.3, 0.8):   # yüz kadrajdan büyükse daha geniş dolgu
        if fs: break
        dolgu = int(max(img.shape[:2]) * oran); fs = _insight().get(cv2.copyMakeBorder(img, dolgu, dolgu, dolgu, dolgu, cv2.BORDER_CONSTANT, value=(128, 128, 128)))
    if not fs: return None, 0
    return max(fs, key=lambda a: (a.bbox[2] - a.bbox[0]) * (a.bbox[3] - a.bbox[1])), dolgu


def lab(bgr_pikseller):
    """Piksel kümesinin ortanca rengi -> (L, a, b), hex."""
    p = np.asarray(bgr_pikseller, np.float32).reshape(-1, 3)
    m = np.median(p, axis=0); rgb = m[::-1] / 255.0
    l = rgb2lab(rgb.reshape(1, 1, 3)).reshape(3)
    return [round(float(v), 1) for v in l], '#%02x%02x%02x' % tuple(int(round(v)) for v in m[::-1])


def de(l1, l2):
    return round(float(deltaE_ciede2000(np.array(l1, float).reshape(1, 1, 3), np.array(l2, float).reshape(1, 1, 3))[0, 0]), 1)


def yuz(img, hedef=768):
    """En büyük yüzü ölçer. 68 noktalı 3B yüz ağı (iBUG düzeni): 0-16 çene hattı, 17-26 kaşlar, 27-35 burun, 36-47 gözler, 48-67 dudak."""
    f, dolgu = _bul(img)
    if f is None: return None
    x0, y0, x1, y1 = [float(v) - dolgu for v in f.bbox]; b = max(x1 - x0, y1 - y0); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    H, W = img.shape[:2]; k = int(min(b * 2.0, H, W)); X = int(max(0, min(W - k, cx - k / 2))); Y = int(max(0, min(H - k, cy - k / 2)))
    kes = img[Y:Y + k, X:X + k]; s = hedef / k
    kes = cv2.resize(kes, (hedef, hedef), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    o = {'yuz_px': round(y1 - y0), 'kutu': [round(v) for v in (x0, y0, x1, y1)], 'gomu': f.normed_embedding, 'kesit': kes}
    g, d2 = _bul(kes)
    if g is None or g.landmark_3d_68 is None: return o
    p = np.asarray(g.landmark_3d_68, np.float32) - np.float32([d2, d2, 0]); q = p[:, :2]
    u = lambda i, j: float(np.linalg.norm(p[i] - p[j]))
    kas = (p[21] + p[22]) / 2; en = u(0, 16); boy = float(np.linalg.norm(kas - p[8])); agiz = u(48, 54)
    o['donus'] = round(float(g.pose[1])); o['egim'] = round(float(g.pose[0]))
    o['agiz_acik'] = round(u(62, 66) / agiz, 2)
    o['goz_acik'] = round((u(37, 41) + u(38, 40) + u(43, 47) + u(44, 46)) / 2 / (u(36, 39) + u(42, 45)), 2)
    o['oran'] = {
        'kas_cene/yuz_eni': round(boy / en, 3), 'cene_eni/yuz_eni': round(u(4, 12) / en, 3), 'gozler_arasi/yuz_eni': round(u(39, 42) / en, 3),
        'goz_eni/yuz_eni': round((u(36, 39) + u(42, 45)) / 2 / en, 3), 'burun_boyu/kas_cene': round(u(27, 33) / boy, 3),
        'burun_eni/yuz_eni': round(u(31, 35) / en, 3), 'agiz_eni/yuz_eni': round(agiz / en, 3), 'burun_alti_cene/kas_cene': round(u(33, 8) / boy, 3),
        'dudak_kalinligi/agiz_eni': round((u(51, 62) + u(66, 57)) / agiz, 3), 'kas_goz/kas_cene': round((u(19, 37) + u(24, 44)) / 2 / boy, 3)}
    def yama(nokta, yar):
        x, y = int(nokta[0]), int(nokta[1]); yar = max(2, int(yar)); return kes[max(0, y - yar):y + yar, max(0, x - yar):x + yar].reshape(-1, 3)
    en2 = float(np.linalg.norm(q[0] - q[16])); yukari = (q[27] - q[8]); yukari /= (np.linalg.norm(yukari) + 1e-6); boy2 = float(np.linalg.norm(kas[:2] - q[8]))
    alin = kas[:2] + yukari * boy2 * 0.16
    o['ten'], o['ten_hex'] = lab(np.concatenate([yama((q[2] + q[31]) / 2, en2 * 0.06), yama((q[14] + q[35]) / 2, en2 * 0.06), yama(alin, en2 * 0.06)]))
    yan = (q[16] - q[0]) / (en2 + 1e-6)
    sac = np.concatenate([yama(q[3] - yan * en2 * 0.30, en2 * 0.07), yama(q[13] + yan * en2 * 0.30, en2 * 0.07)])
    par = sac.astype(np.float32).mean(1); sac = sac[par > np.percentile(par, 30)]   # tel aralarındaki gölgeyi at
    if len(sac) > 200: o['sac'], o['sac_hex'] = lab(sac)
    iris = []
    for a in ((36, 37, 38, 39, 40, 41), (42, 43, 44, 45, 46, 47)):
        mk = np.zeros(kes.shape[:2], np.uint8); cv2.fillPoly(mk, [q[list(a)].astype(np.int32)], 255)
        pk = kes[cv2.erode(mk, np.ones((3, 3), np.uint8)) > 0].astype(np.float32)
        if len(pk) < 30: continue
        par = pk.mean(1); iris.append(pk[(par > np.percentile(par, 20)) & (par < np.percentile(par, 60))])
    if iris: o['iris'], o['iris_hex'] = lab(np.concatenate(iris))
    o['dudak'], o['dudak_hex'] = lab(np.concatenate([yama((q[51] + q[62]) / 2, en2 * 0.015), yama((q[57] + q[66]) / 2, en2 * 0.02)]))
    # cilt dokusu: yanak yaması, yüz eni 400 pikselmiş gibi ölçeklenir; yüksek frekans enerjisi (düşükse cilt pürüzsüz)
    sol_acik = np.linalg.norm(q[30] - q[2]) >= np.linalg.norm(q[30] - q[14])   # kameraya dönük yanak
    m = (q[2] + q[31]) / 2 if sol_acik else (q[14] + q[35]) / 2; yar = int(en2 * 0.08); o['yanak'] = [int(m[0]), int(m[1]), yar]; y = kes[int(m[1]) - yar:int(m[1]) + yar, int(m[0]) - yar:int(m[0]) + yar]
    if y.size:
        y = cv2.cvtColor(cv2.resize(y, None, fx=400 / en2, fy=400 / en2, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
        o['doku'] = round(float(cv2.Laplacian(y, cv2.CV_32F).std()), 2)
    o['noktalar'] = q
    # parlama: cilt maskesinde (göz, kaş, ağız, burun halkası dışında) hem çevresinden açık hem de rengi solmuş piksel payı = yağlı/ıslak parıltı
    try:
        LAB = cv2.cvtColor(kes, cv2.COLOR_BGR2LAB).astype(np.float32); L = LAB[..., 0] * 100 / 255; C = np.hypot(LAB[..., 1] - 128, LAB[..., 2] - 128)
        mk = np.zeros(kes.shape[:2], np.uint8); ust = [q[i] + yukari * boy2 * 0.10 for i in range(26, 16, -1)]
        cv2.fillPoly(mk, [np.array(list(q[1:16]) + ust, np.int32)], 255)
        for a in (range(36, 42), range(42, 48), range(48, 60)):
            t = np.zeros_like(mk); cv2.fillPoly(t, [cv2.convexHull(q[list(a)].astype(np.int32))], 255); mk[cv2.dilate(t, np.ones((int(en2 * 0.05) | 1,) * 2, np.uint8)) > 0] = 0
        for a in (range(17, 22), range(22, 27)): cv2.polylines(mk, [q[list(a)].astype(np.int32)], False, 0, max(3, int(en2 * 0.07)))
        cv2.circle(mk, (int(q[33][0]), int(q[33][1])), int(en2 * 0.08), 0, -1)
        mk = cv2.erode(mk, np.ones((5, 5), np.uint8)) > 0
        Lm, Cm = float(np.median(L[mk])), float(np.median(C[mk])); par = mk & (L > Lm + 12) & (C < Cm * 0.8)
        o['parlama'] = round(100.0 * par.sum() / max(1, mk.sum()), 2); o['parlama_guc'] = round(float(np.percentile(L[mk], 99) - Lm), 1)
        sm = cv2.GaussianBlur(LAB[..., 1], (0, 0), en2 * 0.02); o['ton_oynama'] = round(float(sm[mk].std()), 2)
        d = np.zeros_like(mk, np.uint8); cv2.fillPoly(d, [q[48:60].astype(np.int32)], 255); cv2.fillPoly(d, [q[60:68].astype(np.int32)], 0); d = d > 0
        if d.sum() > 50: o['dudak_parlama'] = round(100.0 * (d & (L > np.median(L[d]) + 14)).sum() / d.sum(), 2)
        o['cilt_maske'] = mk; o['parlama_maske'] = par
    except Exception as e: o['parlama_hata'] = str(e)
    return o


def govde(img):
    """Tam boy, ayakta, önden, bacaklar hafif aralık: siluet oranları. Koşul tutmuyorsa None."""
    global _rb
    from rembg import new_session, remove
    if _rb is None: _rb = new_session('u2net_human_seg')
    m = np.array(remove(cv2.cvtColor(img, cv2.COLOR_BGR2RGB), session=_rb, only_mask=True)) > 127
    m = cv2.erode(m.astype(np.uint8), np.ones((1, 5), np.uint8)).astype(bool); H, W = m.shape
    ys = np.where(m.any(1))[0]
    if not len(ys): return None
    ust, alt = int(ys.min()), int(ys.max()); boy = float(alt - ust)
    if boy < H * 0.6 or ust < 2 or alt > H - 3: return None   # tam boy değil ya da kadrajdan taşıyor
    govde_s = m[int(ust + boy * 0.25):int(ust + boy * 0.45)]; cx = int(np.median(np.where(govde_s)[1]))
    sutun = np.where(m[:, cx - 1:cx + 2].all(1))[0]; sutun = sutun[sutun < ust + boy * 0.75]
    if not len(sutun): return None
    kasik = int(sutun.max())
    if not (0.40 < (kasik - ust) / boy < 0.60): return None   # bacaklar bitişik ya da duruş farklı
    def parcalar(y):
        s = m[int(y)].astype(np.int8); d = np.diff(np.concatenate([[0], s, [0]])); return list(zip(np.where(d == 1)[0], np.where(d == -1)[0]))
    def orta(y):
        for a, b in parcalar(y):
            if a <= cx < b: return a, b
        return None
    def bacak(y, sinir=None):
        ps = parcalar(y); sol = [(a, b) for a, b in ps if b <= cx + 2]; sag = [(a, b) for a, b in ps if a >= cx - 2]
        if not (sol and sag): return 0
        (a1, b1), (a2, b2) = sol[-1], sag[0]
        if sinir: a1 = max(a1, sinir[0]); b2 = min(b2, sinir[1])
        return ((b1 - a1) + (b2 - a2)) / 2
    y_bel = min(range(int(ust + boy * 0.27), int(kasik - boy * 0.11)), key=lambda y: (orta(y)[1] - orta(y)[0]) if orta(y) else 1e9)
    o_bel = orta(y_bel)
    if not o_bel: return None
    sol, sag = o_bel; bel = sag - sol; kalca = bel; degdi = False; esik = max(4, boy * 0.006)
    for y in range(y_bel + 1, kasik):   # belden kasığa: kenar bir satırda sıçrarsa kol/el değmiştir, o kenar dondurulur
        o2 = orta(y)
        if not o2: continue
        if sol - o2[0] > esik: degdi = True
        else: sol = min(sol, o2[0]) if o2[0] < sol else max(sol - 0, o2[0]) if False else o2[0] if abs(o2[0] - sol) <= esik else sol
        if o2[1] - sag > esik: degdi = True
        else: sag = o2[1] if abs(o2[1] - sag) <= esik else sag
        kalca = max(kalca, sag - sol)
    uyluk = bacak(kasik + boy * 0.035, (sol, sag)); bb = alt - kasik
    baldir = max(bacak(y) for y in range(int(kasik + bb * 0.55), int(kasik + bb * 0.75)))
    diz = min(bacak(y) for y in range(int(kasik + bb * 0.40), int(kasik + bb * 0.55)))
    if min(bel, kalca, uyluk, baldir) <= 0: return None
    r3 = lambda v: round(float(v), 3)
    return {'boy_px': round(boy), 'kol_degdi': degdi, 'oran': {'bel/boy': r3(bel / boy), 'kalca/boy': r3(kalca / boy), 'bel/kalca': r3(bel / kalca),
            'uyluk/kalca': r3(uyluk / kalca), 'diz/uyluk': r3(diz / uyluk), 'baldir/uyluk': r3(baldir / uyluk), 'ic_bacak/boy': r3(bb / boy)}}
