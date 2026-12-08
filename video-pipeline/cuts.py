"""Cortes pelas pausas reais do audio + offset das legendas."""
import subprocess, re, statistics
def silences(src, db=-34, d=0.28):
    out = subprocess.run(['ffmpeg', '-v', 'info', '-i', src, '-vn', '-af', f'highpass=f=100,silencedetect=n={db}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', out)]; en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', out)]
    return list(zip(st, en))
def segs_from(src, start, end, drop=(), pad_in=0.10, pad_out=0.12):
    """fala = complemento dos silencios, dentro de [start,end]; drop = trechos a remover (sempre entre silencios)"""
    sil = silences(src); regs = []; cur = start
    for a, b in sil:
        if b <= start or a >= end: continue
        if a > cur: regs.append((cur, a))
        cur = max(cur, b)
    if cur < end: regs.append((cur, end))
    regs = [(a, b) for a, b in regs if not any(x <= a and b <= y for x, y in drop) and b - a > 0.12]
    return [(max(start, a - pad_in), min(end, b + pad_out)) for a, b in regs]
def offset(src, words):
    sil = silences(src); ds = []
    for a, b in sil:
        nxt = [w[0] for w in words if w[0] > b - 0.8]
        if nxt and abs(nxt[0] - b) < 0.8: ds.append(b - nxt[0])
    return statistics.median(ds) if ds else 0.0
def tight(src, start, end, keep=0.22, pin=0.10, pout=0.13, minsil=0.30):
    """mantem TODA a fala; so encurta pausas > minsil (corte no meio do silencio)."""
    sil = [(a, b) for a, b in silences(src) if b > start and a < end and b - a > minsil]
    segs = []; cur = start
    for a, b in sil:
        if a <= start: cur = max(cur, b - pin); continue
        ca, cb = a + pout, b - pin
        if cb - ca < 0.08: continue
        segs.append((cur, ca)); cur = cb
    segs.append((cur, end)); return [(round(a, 2), round(b, 2)) for a, b in segs if b - a > 0.1]
