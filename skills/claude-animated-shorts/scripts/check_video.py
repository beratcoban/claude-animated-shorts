"""
Render edilen Short videosunu kontrol eder.

Kullanım:
    python check_video.py <video.mp4> [cikti_klasoru]

Çözünürlüğü, süreyi ve fps'i yazdırır; videonun %10, %50 ve %90'ından
birer kareyi PNG olarak kaydeder (varsayılan: videonun yanındaki 'frames' klasörü).
"""
import sys
from pathlib import Path

import av  # manim ile birlikte kurulur (PyAV)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    video = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else video.parent / "frames"
    out.mkdir(parents=True, exist_ok=True)

    with av.open(str(video)) as container:
        stream = container.streams.video[0]
        duration = float(container.duration / av.time_base) if container.duration else 0.0
        print(f"Çözünürlük: {stream.width}x{stream.height}")
        print(f"Süre: {duration:.1f} sn")
        print(f"FPS: {stream.average_rate}")
        if (stream.width, stream.height) != (1080, 1920):
            print("UYARI: Shorts için 1080x1920 bekleniyordu.")
        if duration > 60:
            print("UYARI: 60 saniyeden uzun.")

        targets = [duration * f for f in (0.1, 0.5, 0.9)]
        idx = 0
        for frame in container.decode(video=0):
            if idx >= len(targets):
                break
            if frame.time is not None and frame.time >= targets[idx]:
                path = out / f"frame_{idx + 1}.png"
                frame.to_image().save(path)
                print(f"Kare kaydedildi: {path}")
                idx += 1


if __name__ == "__main__":
    main()
