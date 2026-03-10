#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube Video İndirici
Belirtilen YouTube linkindeki videoları 1080p çözünürlükte indirir.
"""

import yt_dlp
import sys
import os
import shutil

def check_ffmpeg():
    """ffmpeg'in yüklü olup olmadığını kontrol eder."""
    return shutil.which('ffmpeg') is not None

def download_videos(url, output_path="downloads"):
    """
    YouTube videolarını 1080p çözünürlükte indirir.
    
    Args:
        url: YouTube video veya playlist URL'si
        output_path: İndirilen videoların kaydedileceği klasör
    """
    # İndirme klasörünü oluştur
    if not os.path.exists(output_path):
        os.makedirs(output_path)
    
    # ffmpeg kontrolü
    has_ffmpeg = check_ffmpeg()
    if not has_ffmpeg:
        print("UYARI: ffmpeg yüklü değil. Sadece birleşik formatlar indirilecek.")
        print("1080p için video+ses birleştirme gerekiyorsa ffmpeg yükleyin.")
        print("ffmpeg indirme: https://ffmpeg.org/download.html")
        print("-" * 50)
        # Sadece birleşik formatları kullan
        format_string = 'best[height<=1080]'
    else:
        # ffmpeg varsa video+ses formatlarını da kullanabilir
        format_string = 'best[height<=1080]/bestvideo[height<=1080]+bestaudio/best[height<=1080]'
    
    # yt-dlp seçenekleri
    ydl_opts = {
        'format': format_string,
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',  # Video ve sesi mp4 formatında birleştir (ffmpeg gerektirir)
        'noplaylist': False,  # Playlist'i de indir
        'quiet': False,  # İlerleme bilgilerini göster
        'no_warnings': False,
        'ignoreerrors': True,  # Hataları yoksay ve devam et
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"İndirme başlatılıyor: {url}")
            print(f"Çıkış klasörü: {os.path.abspath(output_path)}")
            print("-" * 50)
            
            # Video bilgilerini al
            info = ydl.extract_info(url, download=False)
            
            if 'entries' in info:
                # Playlist
                print(f"Playlist bulundu: {info.get('title', 'Bilinmeyen')}")
                print(f"Toplam video sayısı: {len(info['entries'])}")
                print("-" * 50)
            else:
                # Tek video
                print(f"Video bulundu: {info.get('title', 'Bilinmeyen')}")
                print("-" * 50)
            
            # İndirmeyi başlat
            ydl.download([url])
            
            print("-" * 50)
            print("İndirme tamamlandı!")
            print(f"Videolar şu klasöre kaydedildi: {os.path.abspath(output_path)}")
            
    except Exception as e:
        print(f"Hata oluştu: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    # URL'yi komut satırı argümanından al veya varsayılan olarak kullan
    if len(sys.argv) > 1:
        video_url = sys.argv[1]
    else:
        # Varsayılan URL (kullanıcının verdiği link)
        video_url = "https://www.youtube.com/watch?v=vKmbanPB9UI&list=PLIg3DZMk4QGTODo1_35kM6FWUPuXxaO9l"
    
    # İndirme klasörü
    download_folder = "downloads"
    
    # İndirmeyi başlat
    download_videos(video_url, download_folder)
