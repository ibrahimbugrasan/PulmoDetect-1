import os
import pandas as pd
from yt_dlp import YoutubeDL
import re
import hashlib

def download_full_audio(link, output_dir='downloads'):
    """YouTube linkinden tam ses dosyasını indir"""
    
    # Çıktı dizinini oluştur
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Video ID'sini al
    video_id = None
    if 'youtube.com' in link:
        match = re.search(r'v=([^&]+)', link)
        if match:
            video_id = match.group(1)
    elif 'youtu.be' in link:
        video_id = link.split('/')[-1]
    
    if not video_id:
        video_id = hashlib.md5(link.encode()).hexdigest()[:10]
    
    # yt-dlp seçenekleri
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(output_dir, f'{video_id}.%(ext)s'),
        'quiet': False,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
            'preferredquality': '192',
        }],
    }
    
    print(f"Video indiriliyor: {link}")
    print(f"Video ID: {video_id}")
    
    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(link, download=True)
            title = info.get('title', 'Unknown')
            duration = info.get('duration', 0)
            
            print(f"Başlık: {title}")
            print(f"Süre: {duration} saniye")
            
            # İndirilen dosyayı bul
            downloaded_file = os.path.join(output_dir, f'{video_id}.wav')
            
            if os.path.exists(downloaded_file):
                file_size = os.path.getsize(downloaded_file)
                print(f"İndirme başarılı: {downloaded_file}")
                print(f"Dosya boyutu: {file_size} bytes")
                return downloaded_file, video_id
            else:
                print(f"Hata: İndirilen dosya bulunamadı: {downloaded_file}")
                return None, None
                
    except Exception as e:
        print(f"İndirme hatası: {e}")
        return None, None

def main():
    # Test için bir YouTube linki
    test_link = input("YouTube linkini girin: ")
    
    if test_link:
        downloaded_file, video_id = download_full_audio(test_link)
        if downloaded_file:
            print(f"\n✅ İndirme tamamlandı!")
            print(f"Dosya: {downloaded_file}")
            print(f"Video ID: {video_id}")
        else:
            print("\n❌ İndirme başarısız!")

if __name__ == "__main__":
    main()