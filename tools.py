from langchain_core.tools import tool

# =====================================================================
# MOCK DATA - Dữ liệu giả lập hệ thống du lịch
# =====================================================================

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"},
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"},
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"},
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"},
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"},
    ],
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7},
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5},
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6},
    ]
}

# --- HELPER FUNCTION ---
def format_vnd(amount: int) -> str:
    """Format số nguyên thành chuỗi tiền tệ VNĐ (VD: 1.450.000đ)"""
    return f"{amount:,}".replace(",", ".") + "đ"

# --- TOOLS IMPLEMENTATION ---

@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm các chuyến bay giữa hai thành phố.
    Tham số:
    - origin: thành phố khởi hành (VD: 'Hà Nội', 'Hồ Chí Minh')
    - destination: thành phố đến (VD: 'Đà Nẵng', 'Phú Quốc')
    Trả về danh sách chuyến bay với hãng, giờ bay, giá vé.
    Nếu không tìm thấy tuyến bay, trả về thông báo không có chuyến.
    """
    # 1. Tra cứu xuôi
    flights = FLIGHTS_DB.get((origin, destination))
    is_reverse = False
    
    # 2. Nếu không có, thử tra cứu ngược chiều
    if not flights:
        flights = FLIGHTS_DB.get((destination, origin))
        is_reverse = True
        
    # 3. Nếu vẫn không có
    if not flights:
        return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."
    
    # 4. Format kết quả
    direction = f"từ {destination} đến {origin} (tra cứu ngược chiều)" if is_reverse else f"từ {origin} đến {destination}"
    result = f"Danh sách chuyến bay {direction}:\n"
    for f in flights:
        result += f"- Hãng: {f['airline']} | Cất cánh: {f['departure']} - Hạ cánh: {f['arrival']} | Hạng: {f['class']} | Giá: {format_vnd(f['price'])}\n"
    
    return result


@tool
def search_hotels(city: str, max_price_per_night: int = 99999999) -> str:
    """
    Tìm kiếm khách sạn tại một thành phố, có thể lọc theo giá tối đa mỗi đêm.
    Tham số:
    - city: tên thành phố (VD: 'Đà Nẵng', 'Phú Quốc', 'Hồ Chí Minh')
    - max_price_per_night: giá tối đa mỗi đêm (VNĐ), mặc định không giới hạn
    Trả về danh sách khách sạn phù hợp với tên, số sao, giá, khu vực, rating.
    """
    hotels = HOTELS_DB.get(city)
    
    if not hotels:
        return f"Hiện không có dữ liệu khách sạn tại {city}."
    
    # Lọc theo max_price_per_night
    filtered_hotels = [h for h in hotels if h["price_per_night"] <= max_price_per_night]
    
    if not filtered_hotels:
        return f"Không tìm thấy khách sạn tại {city} với giá dưới {format_vnd(max_price_per_night)}/đêm. Hãy thử tăng ngân sách."
    
    # Sắp xếp theo rating giảm dần
    sorted_hotels = sorted(filtered_hotels, key=lambda x: x["rating"], reverse=True)
    
    # Format kết quả
    result = f"Danh sách khách sạn tại {city} (Giá dưới {format_vnd(max_price_per_night)}/đêm):\n"
    for h in sorted_hotels:
        result += f"- {h['name']} | {h['stars']} sao | Khu vực: {h['area']} | Rating: {h['rating']} | Giá: {format_vnd(h['price_per_night'])}/đêm\n"
        
    return result


@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """
    Tính toán ngân sách còn lại sau khi trừ các khoản chi phí.
    Tham số:
    - total_budget: tổng ngân sách ban đầu (VNĐ)
    - expenses: chuỗi mô tả các khoản chi, mỗi khoản cách nhau bởi dấu phẩy,
      định dạng 'tên_khoản:số_tiền' (VD:
      'vé_máy_bay:890000,khách_sạn:650000')
    Trả về bảng chi tiết các khoản chi và số tiền còn lại.
    Nếu vượt ngân sách, cảnh báo rõ ràng số tiền thiếu.
    """
    parsed_expenses = {}
    total_cost = 0
    
    # Parse chuỗi an toàn và xử lý lỗi
    try:
        items = [item.strip() for item in expenses.split(',') if item.strip()]
        for item in items:
            parts = item.split(':')
            if len(parts) != 2:
                raise ValueError
            
            # Format tên khoản chi đẹp hơn (VD: 'vé_máy_bay' -> 'Vé máy bay')
            name = parts[0].strip().replace('_', ' ').capitalize()
            cost = int(parts[1].strip())
            
            parsed_expenses[name] = cost
            total_cost += cost
    except Exception:
        return "Lỗi: Tham số expenses format sai. Vui lòng sử dụng đúng định dạng 'tên_khoản:số_tiền' (VD: 'vé_máy_bay:890000,khách_sạn:650000')."
    
    # Tính toán
    remaining = total_budget - total_cost
    
    # Khung format bảng chi tiết
    lines = [
        "Bảng chi phí:",
    ]
    for name, cost in parsed_expenses.items():
        lines.append(f"- {name}: {format_vnd(cost)}")
        
    lines.extend([
        "---",
        f"Tổng chi: {format_vnd(total_cost)}",
        f"Ngân sách: {format_vnd(total_budget)}",
        f"Còn lại: {format_vnd(remaining)}"
    ])
    
    # Cảnh báo nếu âm ngân sách
    if remaining < 0:
        lines.append(f"\n Vượt ngân sách {format_vnd(abs(remaining))}! Cần điều chỉnh.")
        
    return "\n".join(lines)