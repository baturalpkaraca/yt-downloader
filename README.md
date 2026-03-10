# YouTube Video İndirici

Bu proje, YouTube videolarını ve playlistlerini 1080p çözünürlükte indirmenizi sağlar.

## Kurulum

1. Python'un yüklü olduğundan emin olun (Python 3.7 veya üzeri)

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

## Kullanım

### Yöntem 1: Script içindeki varsayılan URL ile
```bash
python download_videos.py
```

### Yöntem 2: Kendi URL'nizi belirterek
```bash
python download_videos.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Yöntem 3: Playlist indirmek için
```bash
python download_videos.py "https://www.youtube.com/playlist?list=PLAYLIST_ID"
```

## Özellikler

- ✅ 1080p çözünürlükte video indirme
- ✅ Playlist desteği
- ✅ Otomatik video/ses birleştirme (MP4 formatında)
- ✅ İlerleme göstergesi
- ✅ İndirilen videolar `downloads` klasörüne kaydedilir

## Notlar

- İndirilen videolar `downloads` klasörüne kaydedilir
- Video başlıkları dosya adı olarak kullanılır
- Eğer 1080p mevcut değilse, mevcut en yüksek kalite indirilir
