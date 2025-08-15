import os

def test_video_download():
    """Video indirme testini yap"""
    print("🧪 Video İndirme Testi")
    print("-" * 30)
    
    from video_downloader import download_full_audio
    
    test_link = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"  # Test linki
    downloaded_file, video_id = download_full_audio(test_link, 'test_downloads')
    
    if downloaded_file and os.path.exists(downloaded_file):
        print("✅ Video indirme testi başarılı!")
        return downloaded_file
    else:
        print("❌ Video indirme testi başarısız!")
        return None

def test_audio_cutting(input_file):
    """Ses kesme testini yap"""
    print("\n🧪 Ses Kesme Testi")
    print("-" * 30)
    
    from audio_cutter import cut_audio_segment
    
    output_file = "test_output.wav"
    success = cut_audio_segment(input_file, "00:00:10", "00:00:15", output_file)
    
    if success and os.path.exists(output_file):
        print("✅ Ses kesme testi başarılı!")
        return True
    else:
        print("❌ Ses kesme testi başarısız!")
        return False

def test_excel_reading():
    """Excel okuma testini yap"""
    print("\n🧪 Excel Okuma Testi")
    print("-" * 30)
    
    from excel_reader import read_excel_data
    
    excel_path = input("Test için Excel dosyası yolu (boş bırakırsanız atlanır): ")
    
    if excel_path and os.path.exists(excel_path):
        data = read_excel_data(excel_path)
        if data:
            print("✅ Excel okuma testi başarılı!")
            return True
        else:
            print("❌ Excel okuma testi başarısız!")
            return False
    else:
        print("⏭️ Excel testi atlandı")
        return True

def main():
    print("🧪 Modüler Test Scripti")
    print("=" * 40)
    
    # 1. Excel okuma testi
    test_excel_reading()
    
    # 2. Video indirme testi
    downloaded_file = test_video_download()
    
    # 3. Ses kesme testi (eğer video indirme başarılıysa)
    if downloaded_file:
        test_audio_cutting(downloaded_file)
        
        # Test dosyalarını temizle
        try:
            os.remove(downloaded_file)
            if os.path.exists("test_output.wav"):
                os.remove("test_output.wav")
            print("\n🗑️ Test dosyaları temizlendi")
        except:
            pass
    
    print("\n🎯 Test tamamlandı!")

if __name__ == "__main__":
    main()