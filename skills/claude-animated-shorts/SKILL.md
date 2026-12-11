---
name: claude-animated-shorts
description: YouTube Shorts / TikTok / Reels için dikey (9:16, 1080x1920) animasyonlu kısa videolar üretir. Konu verildiğinde senaryoyu yazar, Manim (Python) ile animasyonu kodlar, MP4 olarak render eder, kareleri kontrol eder ve başlık, açıklama ve etiket önerir. Kullanıcı "short yap", "kısa video", "YouTube Shorts", "reels", "animasyonlu video" dediğinde veya /claude-animated-shorts yazdığında kullan.
---

# Claude Animated Shorts

Bir konudan, yüklemeye hazır dikey bir animasyon videosu (MP4) üret.

## Girdi

Kullanıcıdan konu gelir. Belirtilmediyse şu varsayılanları kullan, sorma:
- Dil: Türkçe
- Süre: 20–40 saniye
- Stil: koyu arka plan, sarı vurgu rengi, büyük kalın yazılar

## İş akışı

### 1. Senaryo
Önce kısa bir senaryo yaz ve kullanıcıya göster (5–8 satır):
- **Hook (0–2 sn):** Merak uyandıran tek bir soru veya şaşırtıcı iddia. İzleyici ilk 2 saniyede kaydırıp geçmeye karar verir.
- **3–5 adım:** Her adımda tek bir fikir ve ekranda en fazla 6–8 kelime.
- **Kapanış (son 2 sn):** Sonuç veya "takip et" çağrısı. Video başa sararsa döngü hissi verecek biçimde bitirmek iyi olur.

Rakam ve bilgileri doğru ver. Emin olmadığın bir bilgiyi videoya koyma.

### 2. Proje klasörü
Çalışma klasöründe `shorts/<kisa-konu-adi>/` aç. Bu skill'in `templates/short_template.py` dosyasını `scene.py` adıyla oraya kopyala ve `Short` sahnesini konuya göre yeniden yaz. Şablondaki `config`, `caption()` ve güvenli alan sabitlerini koru.

Kurallar:
- **LaTeX kullanma.** `Tex`, `MathTex`, `Integer`, `DecimalNumber` LaTeX ister ve çoğu makinede kurulu değildir. Bunların yerine her zaman `Text` / `caption()` kullan.
- **Güvenli alan:** Shorts arayüzü altı ve sağ kenarı kapatır. Önemli içeriği y = `SAFE_BOTTOM` (-4.8) ile `SAFE_TOP` (6.2) arasında, x = -3.8 ile 3.8 arasında tut.
- Yazılar büyük olsun: başlık 88–110, gövde 56–72 `font_size`.
- Emoji kullanma, Windows'ta kutu olarak görünebilir.
- Her şeyi hareketli tut: aynı ekranda 2 saniyeden uzun durma.

### 3. Render
Proje klasöründe:

```
python -m manim -qh --media_dir <kisa_yol> scene.py Short
```

**Windows notu:** Manim uzun ara dosya adları üretir. Proje yolu uzunsa `WinError 206 (dosya adı çok uzun)` hatası alınır. Bunu önlemek için `--media_dir` olarak kısa bir yol ver, örneğin PowerShell'de `"$env:TEMP\shm"`.

MP4 dosyası `<kisa_yol>/videos/scene/1920p30/Short.mp4` altına düşer. Bitince onu proje klasörüne `<konu>.mp4` adıyla kopyala.

### 4. Kontrol
```
python <skill_klasoru>/scripts/check_video.py <mp4_yolu>
```
Bu komut çözünürlüğü, süreyi ve fps'i yazdırır, videonun %10, %50 ve %90'ından birer kareyi PNG olarak kaydeder. PNG'leri aç ve gözle kontrol et: yazı taşması, üst üste binen öğe, güvenli alan dışına çıkan içerik var mı? Sorun varsa düzelt ve yeniden render et. Çözünürlük 1080x1920 değilse `config` ayarlarını kontrol et.

### 5. Teslim
Kullanıcıya şunları ver:
- MP4 dosyasının yolu
- 3 başlık önerisi (en fazla 60 karakter, merak uyandırıcı)
- 1–2 cümlelik açıklama
- 5–8 hashtag (#Shorts dahil)
- Not: Video sessizdir. Müzik YouTube Shorts editöründen eklenebilir.

## Gereksinimler
- Python 3.10+
- `pip install manim` (PyAV ve Pillow ile birlikte gelir, ayrıca ffmpeg veya LaTeX gerekmez)
