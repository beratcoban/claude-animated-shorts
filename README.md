# claude-animated-shorts

Claude ile YouTube Shorts / TikTok / Reels için dikey (9:16, 1080x1920) animasyonlu kısa videolar üretme skill'i. Animasyonlar [Manim](https://www.manim.community/) ile yapılır.

## Ne yapar?

Claude'a bir konu verirsin, o da şunları yapar:

1. Hook, 3–5 adım ve kapanıştan oluşan kısa bir senaryo yazar
2. Manim ile animasyonu kodlar
3. 1080x1920, 30 fps MP4 olarak render eder
4. Videodan kareler alıp taşma ve hizalama hatalarını kontrol eder
5. Başlık, açıklama ve hashtag önerir

## Kurulum

1. Python 3.10+ ve Manim:
   ```
   pip install manim
   ```
2. `skills/claude-animated-shorts` klasörünü Claude skill klasörüne kopyala:
   - Windows: `%USERPROFILE%\.claude\skills\claude-animated-shorts`
   - macOS/Linux: `~/.claude/skills/claude-animated-shorts`

## Kullanım

Claude Code'da:

```
/claude-animated-shorts Bir kâğıdı 42 kez katlarsan ne olur?
```

ya da doğrudan "şu konuda bir short yap" yaz.

## İçerik

```
skills/claude-animated-shorts/
├── SKILL.md                    # Claude'un izlediği iş akışı
├── templates/short_template.py # 9:16 Manim şablonu + örnek sahne
└── scripts/check_video.py      # Çözünürlük/süre kontrolü ve kare çıkarma
```
