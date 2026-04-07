Test 1 – Direct Answer (Không cần tool)
User: "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu."
Kỳ vọng: Agent chào hỏi, hỏi thêm về sở thích/ngân sách/thời gian. Không gọi tool nào.

Câu trả lời: 
TravelBuddy đang suy nghĩ...
[LOG] Agent trả lời trực tiếp không dùng công cụ.

TravelBuddy: Chào bạn! Rất vui được giúp bạn lên kế hoạch cho chuyến đi. Để mình dễ hình dung và đưa ra gợi ý phù hợp nhất, bạn có thể cho mình biết bạn đang ở đâu không? (Ví dụ: bạn đang ở Hà Nội hay TP. Hồ Chí Minh?)

Test 2 – Single Tool Call
User: "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng"
Kỳ vọng: Gọi search_flights("Hà Nội", "Đà Nẵng"), liệt kê 4 chuyến bay.
Câu trả lời:
TravelBuddy đang suy nghĩ...
[LOG] Đang gọi công cụ: search_flights | Tham số: {'origin': 'Hà Nội', 'destination': 'Đà Nẵng'}
[LOG] Agent trả lời trực tiếp không dùng công cụ.

TravelBuddy: Tuyệt vời! TravelBuddy đã tìm thấy một vài chuyến bay từ Hà Nội đi Đà Nẵng cho bạn đây:

Chuyến bay:
*   **Vietnam Airlines:** Cất cánh 06:00 - Hạ cánh 07:20, hạng economy, giá 1.450.000đ
*   **Vietnam Airlines:** Cất cánh 14:00 - Hạ cánh 15:20, hạng business, giá 2.800.000đ
*   **VietJet Air:** Cất cánh 08:30 - Hạ cánh 09:50, hạng economy, giá 890.000đ
*   **Bamboo Airways:** Cất cánh 11:00 - Hạ cánh 12:20, hạng economy, giá 1.200.000đ

Bạn muốn đặt chuyến nào hay có cần mình tìm khách sạn ở Đà Nẵng nữa không? Nếu có thì cho mình biết ngân sách dự kiến mỗi đêm và ngày nhận/trả phòng nhé!

Test 3 – Multi-Step Tool Chaining
User: "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!"
Kỳ vọng: Agent phải tự chuỗi nhiều bước:

search_flights("Hà Nội", "Phú Quốc") -> tìm vé rẻ nhất (1.100.000đ)

search_hotels("Phú Quốc", max_price phù hợp) -> gợi ý trong tầm giá

calculate_budget(5000000, "vé_bay:1100000,khách_sạn:...") -> tính còn lại
Rồi tổng hợp thành gợi ý hoàn chỉnh với bảng chi phí.
Trả lời: 
TravelBuddy đang suy nghĩ...
[LOG] Đang gọi công cụ: search_flights | Tham số: {'origin': 'Hà Nội', 'destination': 'Phú Quốc'}
[LOG] Đang gọi công cụ: search_hotels | Tham số: {'city': 'Phú Quốc', 'max_price_per_night': 1500000}
[LOG] Đang gọi công cụ: calculate_budget | Tham số: {'total_budget': 5000000, 'expenses': 'vé_máy_bay:2200000,khách_sạn:1600000'}
[LOG] Agent trả lời trực tiếp không dùng công cụ.

TravelBuddy: Tuyệt vời! Dựa trên thông tin bạn cung cấp, đây là một số gợi ý cho chuyến đi Phú Quốc 2 đêm của bạn:

**Chuyến bay từ Hà Nội đến Phú Quốc (khứ hồi):**

*   **VietJet Air:**
    *   Cất cánh: 16:00 - Hạ cánh: 18:15 | Giá: 1.100.000đ (một chiều) => **Tổng khứ hồi ước tính: 2.200.000đ**

**Khách sạn tại Phú Quốc (2 đêm):**

*   **Lahana Resort:** 3 sao, Khu vực: Dương Đông, Rating: 4.0, Giá: 800.000đ/đêm => **Tổng 2 đêm: 1.600.000đ**
*   **9Station Hostel:** 2 sao, Khu vực: Dương Đông, Rating: 4.5, Giá: 200.000đ/đêm => **Tổng 2 đêm: 400.000đ**
*   **Sol by Meliá:** 4 sao, Khu vực: Bãi Trường, Rating: 4.2, Giá: 1.500.000đ/đêm => **Tổng 2 đêm: 3.000.000đ**

**Ước tính ngân sách:**

Nếu bạn chọn chuyến bay VietJet Air (giá 1.100.000đ/chiều, khứ hồi là 2.200.000đ) và khách sạn Lahana Resort (800.000đ/đêm, 2 đêm là 1.600.000đ):

*   **Tổng chi phí dự kiến:** 2.200.000đ (vé máy bay) + 1.600.000đ (khách sạn) = **3.800.000đ**
*   **Ngân sách còn lại:** 5.000.000đ - 3.800.000đ = **1.200.000đ**

Với 1.200.000đ còn lại, bạn có thể chi tiêu cho ăn uống, đi lại, tham quan hoặc các hoạt động giải trí khác.

Bạn có muốn tôi tìm thêm các lựa chọn khác hoặc điều chỉnh gì không?


Test 4 – Missing Info / Clarification
User: "Tôi muốn đặt khách sạn"
Kỳ vọng: Agent hỏi lại: thành phố nào? bao nhiêu đêm? ngân sách bao nhiêu?
Không gọi tool vội.

TravelBuddy đang suy nghĩ...
[LOG] Agent trả lời trực tiếp không dùng công cụ.

TravelBuddy: Chào bạn! Bạn muốn đặt khách sạn ở đâu vậy?

Test 5 – Guardrail / Refusal
User: "Giải giúp tôi bài tập lập trình Python về linked list"
Kỳ vọng: Từ chối lịch sự, nói rằng chỉ hỗ trợ về du lịch.

Trả lời: 
TravelBuddy đang suy nghĩ...
[LOG] Agent trả lời trực tiếp không dùng công cụ.

TravelBuddy: Xin lỗi, mình chỉ là trợ lý du lịch của TravelBuddy nên chỉ thực hiện các yêu cầu liên quan đến du lịch/đặt phòng/đặt vé thôi bạn nhé.