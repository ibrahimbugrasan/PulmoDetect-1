import os
import time
from importlib import import_module

# Diğer scriptleri import et
try:
    from excel_reader import read_excel_data
    from video_downloader import download_full_audio
    from audio_cutter import cut_audio_segment
except ImportError:
    print("Hata: Diğer script dosyaları bulunamadı!")
    print("Lütfen tüm script dosyalarının aynı dizinde olduğundan emin olun.")
    exit(1)

def process_excel_file(excel_path):
    """Excel dosyasını işle ve tüm videoları indir/kes"""
    
    # Excel'i oku
    print("📊 Excel dosyası okunuyor...")
    data = read_excel_data(excel_path)
    if not data:
        return False
    
    # Her satır için işlem yap
    for item in data:
        print(f"\n🔄 İşleniyor: Satır {item['index'] + 1}")
        print(f"Link: {item['link']}")
        print(f"Sınıf: {item['class']}")
        print(f"Zaman: {item['start_time']} - {item['end_time']}")
        
        try:
            # 1. Videoyu indir
            print("📥 Video indiriliyor...")
            downloaded_file, video_id = download_full_audio(item['link'], 'temp_downloads')
            
            if not downloaded_file:
                print("❌ Video indirme başarısız, sonraki videoya geçiliyor...")
                continue
            
            # 2. Çıktı dizinini oluştur
            class_dir = os.path.join(os.path.dirname(excel_path), item['class'])
            if not os.path.exists(class_dir):
                os.makedirs(class_dir)
            
            # 3. Çıktı dosya adını oluştur
            output_filename = f"{video_id}_{item['start_time'].replace(':', '-')}_to_{item['end_time'].replace(':', '-')}.wav"
            output_path = os.path.join(class_dir, output_filename)
            
            # 4. Ses dosyasını kes
            print("✂️ Ses kesiliyor...")
            success = cut_audio_segment(downloaded_file, item['start_time'], item['end_time'], output_path)
            
            if success:
                print(f"✅ Başarılı: {output_path}")
            else:
                print("❌ Ses kesme başarısız")
            
            # 5. Temp dosyayı temizle
            try:
                os.remove(downloaded_file)
                print("🗑️ Geçici dosya temizlendi")
            except:
                pass
                
        except Exception as e:
            print(f"❌ Hata: {e}")
            print("5 saniye sonra devam ediliyor...")
            time.sleep(5)
    
    print("\n🎉 Tüm işlemler tamamlandı!")
    return True

def main():
    print("🚀 YouTube Ses İndirici - Ana Koordinatör")
    print("=" * 50)
    
    # Excel dosya yolunu al
    excel_path = input("Excel dosyası yolu: ").strip()
    
    if not excel_path:
        excel_path = r"C:\Users\ibrahimsan\Desktop\webscrapping\veriler.xlsx"  # Varsayılan yol
        print(f"Varsayılan yol kullanılıyor: {excel_path}")
    
    if not os.path.exists(excel_path):
        print(f"❌ Dosya bulunamadı: {excel_path}")
        return
    
    # İşlemi başlat
    success = process_excel_file(excel_path)
    
    if success:
        print("\n✅ Tüm işlemler başarıyla tamamlandı!")
    else:
        print("\n❌ İşlemler sırasında hatalar oluştu!")

if __name__ == "__main__":
    main()