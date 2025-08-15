import os
import subprocess
import re

def time_to_seconds(time_str):
    """00:00:00 formatındaki zamanı saniyeye çevir"""
    try:
        parts = time_str.split(':')
        if len(parts) == 3:
            h, m, s = map(int, parts)
            return h * 3600 + m * 60 + s
        elif len(parts) == 2:
            m, s = map(int, parts)
            return m * 60 + s
        else:
            return int(parts[0])
    except:
        print(f"Zaman formatı hatası: {time_str}")
        return 0

def cut_audio_segment(input_file, start_time, end_time, output_file):
    """Ses dosyasından belirli bir bölümü kes"""
    
    if not os.path.exists(input_file):
        print(f"Hata: Giriş dosyası bulunamadı: {input_file}")
        return False
    
    # Zamanları saniyeye çevir
    start_seconds = time_to_seconds(start_time)
    end_seconds = time_to_seconds(end_time)
    duration = end_seconds - start_seconds
    
    if duration <= 0:
        print(f"Hata: Geçersiz süre. Başlangıç: {start_time}, Bitiş: {end_time}")
        return False
    
    print(f"Kesiliyor: {start_seconds}s'den {duration}s süreyle")
    
    # Çıktı dizinini oluştur
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # FFmpeg komutu
    cmd = [
        'ffmpeg',
        '-i', input_file,
        '-ss', str(start_seconds),
        '-t', str(duration),
        '-acodec', 'copy',  # Ses kodlama yapmadan kopyala (daha hızlı)
        '-y',  # Varolan dosyaların üzerine yaz
        output_file
    ]
    
    try:
        print(f"FFmpeg komutu: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
            print(f"✅ Kesme başarılı: {output_file}")
            return True
        else:
            print(f"❌ Çıktı dosyası oluşturulamadı")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg hatası: {e}")
        print(f"Hata çıktısı: {e.stderr}")
        return False

def main():
    # Test için
    input_file = input("Giriş ses dosyası yolu: ")
    start_time = input("Başlangıç zamanı (HH:MM:SS veya MM:SS): ")
    end_time = input("Bitiş zamanı (HH:MM:SS veya MM:SS): ")
    output_file = input("Çıktı dosyası yolu: ")
    
    if all([input_file, start_time, end_time, output_file]):
        success = cut_audio_segment(input_file, start_time, end_time, output_file)
        if success:
            print("\n✅ Ses kesme işlemi tamamlandı!")
        else:
            print("\n❌ Ses kesme işlemi başarısız!")

if __name__ == "__main__":
    main()