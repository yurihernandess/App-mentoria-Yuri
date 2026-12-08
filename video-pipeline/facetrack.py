"""rastreia o rosto num video horizontal e devolve keyframes de crop vertical (t, cx, cy, z)."""
import cv2, subprocess, json, sys, numpy as np
def track(src, step=0.2, w=960):
    h = int(w * 9 / 16); dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'fps={1/step},scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    cas = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'); out = []; i = 0
    while True:
        b = p.stdout.read(w * h)
        if len(b) < w * h: break
        g = np.frombuffer(b, np.uint8).reshape(h, w); f = cas.detectMultiScale(g, 1.1, 5, minSize=(40, 40))
        if len(f): x, y, fw, fh = max(f, key=lambda r: r[2] * r[3]); out.append((i * step, (x + fw / 2) / w, (y + fh / 2) / h, fh / h))
        else: out.append((i * step, None, None, None))
        i += 1
    # preenche buracos e suaviza (janela ~1,2 s): camera "operada", sem tremer
    xs = np.array([o[1] if o[1] is not None else np.nan for o in out]); ys = np.array([o[2] if o[2] is not None else np.nan for o in out])
    for a in (xs, ys):
        idx = np.arange(len(a)); ok = ~np.isnan(a); a[:] = np.interp(idx, idx[ok], a[ok])
    k = int(1.2 / step) | 1; ker = np.ones(k) / k
    xs = np.convolve(np.pad(xs, k // 2, mode='edge'), ker, 'valid'); ys = np.convolve(np.pad(ys, k // 2, mode='edge'), ker, 'valid')
    return [(round(o[0], 2), round(float(x), 4), round(float(y), 4)) for o, x, y in zip(out, xs, ys)]
if __name__ == '__main__':
    res = {}
    for s in sys.argv[2:]: res[s] = track(s); print(s, len(res[s]))
    json.dump(res, open(sys.argv[1], 'w'))
