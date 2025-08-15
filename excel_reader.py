import pandas as pd
import datetime
import re

def format_time_value(time_value):
    """Çeşitli zaman formatlarını HH:MM:SS formatına çevir"""
    if isinstance(time_value, str):
        if re.match(r'^\d{2}:\d{2}:\d{2}$', time_value):
            return time_value
        else:
            try:
                parts = time_value.split(':')
                if len(parts) == 3:
                    h, m, s = map(int, parts)
                    return f"{h:02d}:{m:02d}:{s:02d}"
                elif len(parts) == 2:
                    m, s = map(int, parts)
                    return f"00:{m:02d}:{s:02d}"
                else:
                    return "00:00:00"
            except:
                print(f"Uyarı: Zaman değeri '{time_value}' anlaşılamadı")
                return "00:00:00"
    
    elif isinstance(time_value, datetime.time):
        return time_value.strftime("%H:%M:%S")
    
    elif isinstance(time_value, (int, float)):
        total_seconds = int(time_value)
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
    
    else:
        print(f"Uyarı: Bilinmeyen zaman formatı ({type(time_value)})")
        return "00:00:00"

def read_excel_data(excel_path):
    """Excel dosyasını oku ve verileri döndür"""
    try:
        df = pd.read_excel(excel_path)
        print(f"Excel dosyası okundu. {len(df)} satır bulundu.")
        
        # Sütun bilgilerini göster
        print("\nSütun bilgileri:")
        for col in df.columns:
            print(f"- {col}: {df[col].dtype}")
        
        # Gerekli sütunları kontrol et
        required_columns = ['link', 'sınıf', 'başlangıç', 'bitiş']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            print(f"\n❌ Eksik sütunlar: {missing_columns}")
            print(f"Mevcut sütunlar: {list(df.columns)}")
            return None
        
        # Verileri işle
        processed_data = []
        for index, row in df.iterrows():
            link = str(row['link'])
            class_name = str(row['sınıf'])
            start_time = format_time_value(row['başlangıç'])
            end_time = format_time_value(row['bitiş'])
            
            processed_data.append({
                'index': index,
                'link': link,
                'class': class_name,
                'start_time': start_time,
                'end_time': end_time,
                'original_start': row['başlangıç'],
                'original_end': row['bitiş']
            })
        
        print(f"\n✅ {len(processed_data)} satır işlendi")
        return processed_data
        
    except Exception as e:
        print(f"❌ Excel okuma hatası: {e}")
        return None

def main():
    excel_path = input("Excel dosyası yolu: ")
    
    if excel_path:
        data = read_excel_data(excel_path)
        if data:
            print("\nİşlenmiş veriler:")
            for item in data[:3]:  # İlk 3 satırı göster
                print(f"Satır {item['index']}: {item['link']} | {item['start_time']}-{item['end_time']}")
            
            if len(data) > 3:
                print(f"... ve {len(data)-3} satır daha")

if __name__ == "__main__":
    main()