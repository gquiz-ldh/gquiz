# Sổ tay Công nghệ 6 (Kết nối tri thức với cuộc sống, GDPT 2018)
from ku_common import *
from ks_van6 import CH, boxes, tree
from ks_anh6 import two
SUBJ = "Công nghệ"

def house():
    out = P([(70, 60), (180, 12), (290, 60)], "s f1") + R(90, 60, 180, 60, "s f2")
    out += R(160, 82, 40, 38, "s") + R(105, 74, 36, 26, "s") + R(219, 74, 36, 26, "s")
    out += T(180, 46, "Mái nhà", "t sm") + T(180, 136, "Móng nhà (dưới mặt đất)", "t sm") + L(70, 120, 290, 120, "s a")
    out += T(300, 92, "Tường", "t sm", "start") + T(60, 92, "Cửa sổ", "t sm", "end")
    return out

G6 = [
CH(r"Chương 1. Nhà ở", [
  r"Vai trò, đặc điểm, kiến trúc nhà ở Việt Nam; vật liệu và quy trình xây dựng.",
  r"Ngôi nhà thông minh; sử dụng năng lượng tiết kiệm, hiệu quả.",
 ], [
 U(r"Bài 1. Khái quát về nhà ở", [
   r"<b>Vai trò</b>: nhà ở là nơi trú ngụ, bảo vệ con người trước thời tiết; là nơi sinh hoạt, nghỉ ngơi, gắn kết các thành viên gia đình.",
   r"<b>Cấu tạo chung</b>: phần móng (dưới mặt đất, đỡ toàn bộ ngôi nhà), phần thân (cột, tường, sàn, cửa), phần mái (che chắn).",
   r"Nhà thường có các khu vực: sinh hoạt chung (phòng khách), nghỉ ngơi (phòng ngủ), nấu ăn (bếp), vệ sinh, thờ cúng…",
   r"<b>Kiến trúc nhà ở Việt Nam</b>: nhà ba gian (nông thôn), nhà ống, nhà chung cư (đô thị), nhà sàn (miền núi), nhà nổi (vùng sông nước).",
  ], S(360, 150, house(), cap="Ba phần chính: móng, thân, mái"),
  [(r"Nhận biết kiểu nhà theo vùng", r"Dựa vào điều kiện tự nhiên và cách sống: vùng núi ẩm thấp, nhiều thú dữ ⇒ nhà sàn; sông nước ⇒ nhà nổi; đô thị chật ⇒ nhà ống, chung cư.",
    [(r"Vì sao đồng bào miền núi thường làm nhà sàn?", [
      r"Miền núi đất dốc, ẩm thấp, có nhiều thú dữ và côn trùng.",
      r"Nhà sàn có sàn cao, tránh ẩm, tránh thú dữ; gầm sàn để nông cụ hoặc nuôi gia súc.",
      r"Vật liệu (gỗ, tre, nứa, lá) sẵn có ở địa phương.",
      r"Vậy nhà sàn phù hợp với điều kiện tự nhiên và cách sống ở miền núi."])]),
  ]),
 U(r"Bài 2. Xây dựng nhà ở", [
   r"<b>Vật liệu xây dựng</b>: tự nhiên (cát, đá, sỏi, gỗ, tre, đất sét) và nhân tạo (gạch, ngói, xi măng, thép, kính…).",
   r"Vữa xây gồm cát, xi măng, nước; bê tông gồm cát, đá (sỏi), xi măng, nước; bê tông cốt thép có thêm thép, rất bền chắc.",
   r"<b>Quy trình xây dựng</b>: chuẩn bị (thiết kế, dự toán, xin phép) → thi công thô (móng, khung, tường, mái) → hoàn thiện (trát, sơn, lắp điện nước, nội thất).",
   r"Khi xây dựng phải đảm bảo an toàn lao động: đội mũ bảo hộ, đeo dây an toàn, che chắn khu vực thi công.",
  ], S(360, 110, boxes([("Chuẩn bị", "thiết kế"), ("Thi công thô", "móng, tường, mái"), ("Hoàn thiện", "trát, sơn")], y=30, w=110)),
  [(r"Phân biệt vữa, bê tông", r"Có đá (sỏi) là bê tông; chỉ có cát, xi măng, nước là vữa; có thêm thép là bê tông cốt thép.",
    [(r"Hỗn hợp gồm cát, xi măng, đá nhỏ và nước được trộn đều là gì? Dùng để làm gì?", [
      r"Thành phần có đá nhỏ ⇒ không phải vữa.",
      r"Cát + xi măng + đá + nước ⇒ bê tông.",
      r"Bê tông dùng đổ móng, sàn, cột; nếu kèm thép thì chịu lực tốt hơn.",
      r"Vậy hỗn hợp đó là bê tông, dùng làm các bộ phận chịu lực của ngôi nhà."])]),
  ]),
 U(r"Bài 3. Ngôi nhà thông minh", [
   r"<b>Ngôi nhà thông minh</b> có các thiết bị tự động hoặc điều khiển từ xa (qua điện thoại, giọng nói) giúp cuộc sống tiện nghi, an toàn, tiết kiệm năng lượng.",
   r"Các nhóm hệ thống: chiếu sáng, an ninh – an toàn (camera, báo cháy, khoá cửa), kiểm soát nhiệt độ, giải trí, điều khiển thiết bị gia dụng.",
   r"Nguyên lí chung: <b>Nhận lệnh → Xử lí → Chấp hành</b> (ví dụ cảm biến chuyển động → bộ điều khiển → bật đèn).",
   r"Đặc điểm: tiện ích, an ninh an toàn, tiết kiệm năng lượng.",
  ], S(360, 110, boxes([("Nhận lệnh", "cảm biến"), ("Xử lí", "bộ điều khiển"), ("Chấp hành", "đèn, quạt")], y=30)),
  [(r"Phân tích nguyên lí hoạt động", r"Xác định bộ phận nhận lệnh (cảm biến, điện thoại), bộ phận xử lí và thiết bị chấp hành.",
    [(r"Khi có người đi vào hành lang vào ban đêm, đèn tự bật sáng. Hãy mô tả nguyên lí.", [
      r"Nhận lệnh: cảm biến chuyển động và cảm biến ánh sáng phát hiện có người, trời tối.",
      r"Xử lí: bộ điều khiển quyết định cần bật đèn.",
      r"Chấp hành: đèn hành lang bật sáng, sau một thời gian không có người thì tắt.",
      r"Vậy hệ thống hoạt động theo trình tự nhận lệnh → xử lí → chấp hành."])]),
  ]),
 U(r"Bài 4. Sử dụng năng lượng trong gia đình", [
   r"Năng lượng dùng trong gia đình: điện, chất đốt (gas, than, củi), năng lượng mặt trời, gió…",
   r"<b>Tiết kiệm điện</b>: tắt thiết bị khi không dùng, tận dụng ánh sáng tự nhiên, dùng thiết bị tiết kiệm (đèn LED, nhãn năng lượng 5 sao).",
   r"<b>Tiết kiệm chất đốt</b>: điều chỉnh lửa phù hợp, chuẩn bị sẵn thực phẩm trước khi nấu, dùng nồi áp suất.",
   r"Điện năng tiêu thụ: $A = P \cdot t$ ($P$: công suất W, $t$: thời gian h, $A$: Wh); $1$ kWh $= 1000$ Wh $= 1$ \"số điện\".",
  ], S(360, 110, bars(60, 88, 240, 58, [60, 9], ["Sợi đốt (W)", "LED (W)"], vmax=65, gap=50), T(180, 14, "Công suất cho cùng độ sáng", "t sm")),
  [(r"Tính điện năng tiêu thụ và tiền điện", r"Tính $A = P \cdot t$ cho mỗi ngày, nhân số ngày, đổi ra kWh, nhân với giá mỗi kWh.",
    [(r"Một bóng đèn 60 W bật 5 giờ mỗi ngày. Tính điện năng tiêu thụ trong 30 ngày và tiền điện nếu giá 2 000 đồng/kWh.", [
      r"Mỗi ngày: $A = 60 \cdot 5 = 300$ Wh.",
      r"30 ngày: $300 \cdot 30 = 9\,000$ Wh $= 9$ kWh.",
      r"Tiền điện: $9 \cdot 2\,000 = 18\,000$ đồng.",
      r"Vậy bóng đèn tiêu thụ 9 kWh, tốn 18 000 đồng mỗi tháng."])]),
   (r"So sánh để tiết kiệm", r"Tính điện năng của hai thiết bị trong cùng thời gian rồi lấy hiệu.",
    [(r"Thay đèn 60 W bằng đèn LED 9 W (cùng bật 5 giờ/ngày) thì mỗi tháng (30 ngày) tiết kiệm bao nhiêu kWh?", [
      r"Đèn LED: $9 \cdot 5 \cdot 30 = 1\,350$ Wh $= 1{,}35$ kWh.",
      r"Đèn sợi đốt: $9$ kWh (tính ở ví dụ trên).",
      r"Tiết kiệm: $9 - 1{,}35 = 7{,}65$ kWh.",
      r"Vậy mỗi tháng tiết kiệm được 7,65 kWh điện."])]),
  ]),
 ]),
CH(r"Chương 2. Bảo quản và chế biến thực phẩm", [
  r"Các nhóm thực phẩm, bữa ăn hợp lí; bảo quản và chế biến thực phẩm an toàn.",
 ], [
 U(r"Bài 5. Thực phẩm và dinh dưỡng", [
   r"Các nhóm chất dinh dưỡng chính: <b>tinh bột, đường</b> (gạo, ngô, khoai) – cung cấp năng lượng; <b>chất đạm</b> (thịt, cá, trứng, đậu) – xây dựng cơ thể; <b>chất béo</b> (mỡ, dầu, lạc) – năng lượng, hoà tan vitamin; <b>vitamin và chất khoáng</b> (rau, quả) – tăng sức đề kháng.",
   r"<b>Bữa ăn hợp lí</b>: đủ các nhóm chất với tỉ lệ cân đối; ăn đúng bữa, đủ nước; hạn chế đồ ngọt, đồ chiên rán, đồ ăn nhanh.",
   r"Thiếu chất gây suy dinh dưỡng, còi xương; thừa chất (nhất là chất béo, đường) gây béo phì, bệnh tim mạch.",
  ], S(360, 130, tree("Chất dinh dưỡng", [("Tinh bột", "gạo, khoai"), ("Đạm", "thịt, cá"), ("Béo", "dầu, mỡ"), ("Vitamin", "rau, quả")], w=84)),
  [(r"Xếp thực phẩm vào nhóm chất", r"Xác định chất dinh dưỡng chủ yếu có trong thực phẩm.",
    [(r"Bữa ăn gồm: cơm, cá kho, rau muống luộc, dưa hấu. Bữa ăn đã đủ các nhóm chất chưa?", [
      r"Cơm: tinh bột. Cá kho: chất đạm (và một ít chất béo).",
      r"Rau muống, dưa hấu: vitamin, chất khoáng.",
      r"Dầu ăn dùng khi kho cá cung cấp chất béo.",
      r"Vậy bữa ăn đã có đủ 4 nhóm chất dinh dưỡng."])]),
  ]),
 U(r"Bài 6. Bảo quản và chế biến thực phẩm trong gia đình", [
   r"<b>Bảo quản thực phẩm</b> làm chậm hư hỏng: làm lạnh, đông lạnh, làm khô, ướp muối, ướp đường, hút chân không.",
   r"<b>Chế biến</b>: không dùng nhiệt (trộn dầu giấm, muối chua) và dùng nhiệt (luộc, nấu, kho, hấp, nướng, rán, xào).",
   r"<b>An toàn thực phẩm</b>: chọn thực phẩm tươi; rửa sạch, nấu chín; dùng riêng thớt cho đồ sống và đồ chín; bảo quản đúng nhiệt độ; giữ vệ sinh khi chế biến.",
   r"Nhiệt độ an toàn: tủ lạnh ngăn mát khoảng $0 - 5^\circ C$, ngăn đá dưới $-18^\circ C$; vi khuẩn phát triển mạnh khoảng $20 - 50^\circ C$.",
  ], S(360, 110, L(30, 60, 330, 60, "s") + R(30, 50, 40, 20, "s f2") + T(50, 90, "&lt; −18°C", "t sm") + R(110, 50, 30, 20, "s f2") + T(125, 90, "0–5°C", "t sm") + R(170, 50, 90, 20, "s f1") + T(215, 90, "20–50°C: nguy hiểm", "t sm") + T(50, 40, "ngăn đá", "t sm") + T(125, 40, "ngăn mát", "t sm"), cap="Nhiệt độ và sự phát triển của vi khuẩn"),
  [(r"Chọn phương pháp bảo quản, chế biến", r"Xét loại thực phẩm và thời gian cần giữ: dùng trong ngày ⇒ ngăn mát; lâu dài ⇒ đông lạnh, phơi khô, ướp muối.",
    [(r"Gia đình mua 2 kg cá tươi, ăn trong 1 tuần. Nên bảo quản thế nào?", [
      r"Làm sạch cá, chia thành các phần vừa đủ cho từng bữa.",
      r"Phần ăn trong ngày để ngăn mát ($0 - 5^\circ C$).",
      r"Các phần còn lại cho vào túi kín, để ngăn đá (dưới $-18^\circ C$); rã đông phần nào dùng phần đó.",
      r"Vậy chia nhỏ và đông lạnh giúp giữ cá tươi trong 1 tuần."])]),
  ]),
 U(r"Bài 7. Dự án: Bữa ăn kết nối yêu thương", [
   r"Các bước tổ chức bữa ăn: xây dựng thực đơn → chọn thực phẩm → sơ chế → chế biến → trình bày → dọn dẹp.",
   r"Thực đơn bữa cơm gia đình thường gồm: món chính (cơm), món mặn (thịt, cá), món xào hoặc luộc (rau), món canh, tráng miệng (hoa quả).",
   r"Tính chi phí: cộng chi phí các thực phẩm cần mua; điều chỉnh để phù hợp với ngân sách gia đình.",
  ], S(360, 110, boxes([("Thực đơn", "đủ chất"), ("Chế biến", "an toàn"), ("Trình bày", "đẹp mắt")], y=30)),
  [(r"Tính chi phí bữa ăn", r"Liệt kê thực phẩm, khối lượng, đơn giá; nhân rồi cộng.",
    [(r"Bữa ăn cần 0,5 kg thịt (120 000 đồng/kg), 1 kg rau (20 000 đồng/kg), 1 kg cá (80 000 đồng/kg). Tính tổng chi phí.", [
      r"Thịt: $0{,}5 \cdot 120\,000 = 60\,000$ đồng.",
      r"Rau: $1 \cdot 20\,000 = 20\,000$ đồng; cá: $1 \cdot 80\,000 = 80\,000$ đồng.",
      r"Tổng: $60\,000 + 20\,000 + 80\,000 = 160\,000$ đồng.",
      r"Vậy chi phí bữa ăn là 160 000 đồng."])]),
  ]),
 ]),
CH(r"Chương 3. Trang phục và thời trang", [
  r"Các loại vải; trang phục, thời trang; sử dụng và bảo quản trang phục.",
 ], [
 U(r"Bài 8. Các loại vải thường dùng trong may mặc", [
   r"<b>Vải sợi thiên nhiên</b> (bông, tơ tằm, lanh, len): mềm, hút ẩm tốt, thoáng mát; dễ nhàu, lâu khô.",
   r"<b>Vải sợi hoá học</b>: nhân tạo (visco, lụa nhân tạo) – mềm, hút ẩm; tổng hợp (nilon, polyester) – bền, ít nhàu, mau khô nhưng hút ẩm kém, bí.",
   r"<b>Vải sợi pha</b> (cotton pha polyester…): kết hợp ưu điểm của các loại sợi.",
   r"Nhận biết: vò vải (nhàu hay không), nhỏ nước (thấm nhanh hay chậm), đốt sợi (tro mịn hay vón cục).",
  ], S(360, 130, table(10, 10, [["Loại vải", "Hút ẩm", "Nhàu", "Tro khi đốt"], ["Thiên nhiên", "Tốt", "Nhiều", "Bóp tan"], ["Nhân tạo", "Tốt", "Nhiều", "Bóp tan"], ["Tổng hợp", "Kém", "Ít", "Vón cục"]], [100, 70, 60, 110]), cap="Đặc điểm các loại vải"),
  [(r"Nhận biết loại vải", r"Kết hợp kết quả vò vải, thấm nước và đốt sợi rồi đối chiếu bảng.",
    [(r"Một mảnh vải ít nhàu, nhỏ nước thấm chậm, đốt sợi thấy tro vón cục, bóp không tan. Đó là vải gì? Có nên may áo mặc mùa hè không?", [
      r"Ít nhàu, thấm chậm, tro vón cục ⇒ vải sợi tổng hợp.",
      r"Vải tổng hợp hút ẩm kém nên mặc mùa hè dễ bí, nóng.",
      r"Vậy đây là vải sợi tổng hợp; mùa hè nên chọn vải bông hoặc vải pha có nhiều sợi bông."])]),
  ]),
 U(r"Bài 9. Trang phục và thời trang", [
   r"<b>Vai trò của trang phục</b>: che chở, bảo vệ cơ thể; làm đẹp, thể hiện cá tính, nghề nghiệp, văn hoá.",
   r"Phân loại: theo thời tiết (mùa nóng, mùa lạnh), công dụng (mặc lót, thường ngày, lễ hội, đồng phục, bảo hộ lao động), lứa tuổi, giới tính.",
   r"<b>Lựa chọn trang phục</b> theo vóc dáng: người gầy nên chọn màu sáng, kẻ ngang; người béo nên chọn màu tối, kẻ dọc, kiểu đơn giản.",
   r"<b>Thời trang</b> là kiểu trang phục được ưa chuộng trong một thời gian; mỗi người có <b>phong cách</b> riêng (cổ điển, thể thao, dân gian, lãng mạn).",
  ], S(360, 110, two("Người gầy", "màu sáng, kẻ ngang", "Người béo", "màu tối, kẻ dọc")),
  [(r"Chọn trang phục phù hợp", r"Xét vóc dáng, hoàn cảnh sử dụng (đi học, lao động, lễ hội) và thời tiết.",
    [(r"Bạn Minh dáng cao gầy, chuẩn bị đi dã ngoại vào mùa hè. Gợi ý trang phục cho Minh.", [
      r"Hoàn cảnh dã ngoại ⇒ kiểu thể thao, thoải mái, dễ vận động.",
      r"Mùa hè ⇒ vải bông thoáng mát, hút mồ hôi.",
      r"Dáng cao gầy ⇒ màu sáng, áo có kẻ ngang để trông đầy đặn hơn.",
      r"Vậy Minh nên mặc áo phông vải bông màu sáng kẻ ngang, quần thể thao, đội mũ."])]),
  ]),
 U(r"Bài 10. Sử dụng và bảo quản trang phục", [
   r"<b>Sử dụng</b>: mặc phù hợp hoạt động (đi học mặc đồng phục, lao động mặc đồ bảo hộ, đi chơi mặc đồ thoải mái); biết phối hợp màu sắc, hoa văn.",
   r"<b>Bảo quản</b>: làm sạch (giặt, phơi) → làm phẳng (là) → cất giữ (gấp gọn, treo móc nơi khô ráo).",
   r"Đọc <b>kí hiệu giặt là</b> trên nhãn quần áo: nhiệt độ nước giặt, có được dùng chất tẩy, mức nhiệt khi là.",
   r"Là quần áo theo nhiệt độ từ thấp đến cao: vải tổng hợp (thấp) → tơ tằm → bông, lanh (cao).",
  ], S(360, 110, boxes([("Làm sạch", "giặt, phơi"), ("Làm phẳng", "là đúng nhiệt"), ("Cất giữ", "gấp, treo")], y=30)),
  [(r"Sắp xếp thứ tự là quần áo", r"Là loại vải cần nhiệt độ thấp trước, tăng dần để tiết kiệm điện và không làm hỏng vải.",
    [(r"Cần là áo polyester, khăn tơ tằm, quần vải bông. Nên là theo thứ tự nào?", [
      r"Polyester (vải tổng hợp) cần nhiệt độ thấp nhất.",
      r"Tơ tằm cần nhiệt độ trung bình.",
      r"Vải bông cần nhiệt độ cao nhất.",
      r"Vậy thứ tự là: áo polyester → khăn tơ tằm → quần vải bông."])]),
  ]),
 ]),
CH(r"Chương 4. Đồ dùng điện trong gia đình", [
  r"Thông số kĩ thuật, an toàn điện; đèn điện, nồi cơm điện, bếp hồng ngoại.",
 ], [
 U(r"Bài 11. Khái quát về đồ dùng điện trong gia đình", [
   r"Đồ dùng điện biến điện năng thành năng lượng khác: quang năng (đèn), nhiệt năng (nồi cơm, bàn là), cơ năng (quạt, máy giặt).",
   r"<b>Thông số kĩ thuật</b>: điện áp định mức (V), công suất định mức (W), dung tích… Ví dụ nồi cơm 220 V – 700 W – 1,8 L.",
   r"Chọn đồ dùng có điện áp phù hợp nguồn điện gia đình (220 V), công suất phù hợp nhu cầu, tiết kiệm điện.",
   r"<b>An toàn điện</b>: không chạm tay ướt vào thiết bị; không dùng dây điện hở; rút phích cắm khi không dùng hoặc khi vệ sinh; có cầu dao, aptomat chống quá tải.",
  ], S(360, 110, R(100, 20, 160, 70, "s f1", 10), T(180, 44, "Nồi cơm điện", "t b"), T(180, 64, "220 V – 700 W", "t sm"), T(180, 82, "Dung tích 1,8 L", "t sm"), cap="Đọc thông số kĩ thuật"),
  [(r"Kiểm tra thiết bị có dùng được không", r"So sánh điện áp định mức với điện áp nguồn: bằng nhau thì dùng được; nhỏ hơn nguồn thì dễ cháy hỏng.",
    [(r"Gia đình dùng điện 220 V. Có nên dùng quạt ghi 110 V – 40 W không? Vì sao?", [
      r"Điện áp định mức của quạt là 110 V, nhỏ hơn nguồn 220 V.",
      r"Cắm trực tiếp vào 220 V, quạt chịu điện áp gấp đôi ⇒ dễ cháy, gây nguy hiểm.",
      r"Vậy không nên dùng trực tiếp; phải chọn quạt 220 V hoặc dùng bộ đổi điện áp phù hợp."])]),
  ]),
 U(r"Bài 12. Đèn điện", [
   r"Các loại đèn: <b>đèn sợi đốt</b> (sợi đốt nóng phát sáng; hiệu suất thấp, nóng, tuổi thọ ngắn), <b>đèn huỳnh quang</b> (tiết kiệm hơn), <b>đèn LED</b> (rất tiết kiệm, bền, ít nóng).",
   r"Cấu tạo đèn LED: vỏ bóng, bảng mạch LED, đuôi đèn. Đèn sợi đốt: bóng thủy tinh, sợi đốt, đuôi đèn.",
   r"Nên dùng đèn LED để tiết kiệm điện; lắp đèn nơi thích hợp, tắt khi không dùng.",
  ], S(360, 120, C(180, 50, 34, "s f1"), R(166, 84, 28, 22, "s f2", 3), T(138, 54, "Bảng mạch LED", "t sm", "end"), L(140, 50, 168, 50, "s thin"), T(222, 100, "Đuôi đèn", "t sm", "start"), T(222, 30, "Vỏ bóng", "t sm", "start"), L(208, 34, 220, 30, "s thin"), cap="Cấu tạo bóng đèn LED"),
  [(r"So sánh tiền điện giữa các loại đèn", r"Tính điện năng mỗi loại theo $A = P \cdot t$ rồi so sánh.",
    [(r"Đèn sợi đốt 75 W và đèn LED 12 W cùng sáng như nhau, mỗi ngày bật 4 giờ. Mỗi ngày đèn LED tiết kiệm bao nhiêu Wh?", [
      r"Đèn sợi đốt: $75 \cdot 4 = 300$ Wh.",
      r"Đèn LED: $12 \cdot 4 = 48$ Wh.",
      r"Tiết kiệm: $300 - 48 = 252$ Wh.",
      r"Vậy mỗi ngày đèn LED tiết kiệm 252 Wh điện."])]),
  ]),
 U(r"Bài 13. Nồi cơm điện", [
   r"Cấu tạo: nắp nồi, thân nồi, nồi nấu, bộ phận sinh nhiệt (mâm nhiệt), bộ phận điều khiển (nút nấu, ủ, đèn báo).",
   r"Nguyên lí: khi nấu, mâm nhiệt nóng mạnh đun sôi nước; khi cạn nước, nhiệt độ tăng, bộ điều khiển tự chuyển sang chế độ <b>ủ</b> giữ ấm.",
   r"Sử dụng: không nấu quá dung tích; lau khô đáy nồi nấu trước khi đặt vào; không dùng vật cứng làm xước lòng nồi.",
  ], S(360, 110, boxes([("Nấu", "đun sôi nước"), ("Cạn nước", "nhiệt độ tăng"), ("Ủ", "giữ ấm cơm")], y=30)),
  [(r"Tính điện năng khi nấu", r"Đổi thời gian ra giờ rồi dùng $A = P \cdot t$.",
    [(r"Nồi cơm điện 600 W nấu trong 30 phút. Tính điện năng tiêu thụ.", [
      r"Đổi $30$ phút $= 0{,}5$ giờ.",
      r"$A = 600 \cdot 0{,}5 = 300$ Wh $= 0{,}3$ kWh.",
      r"Vậy mỗi lần nấu tiêu thụ 0,3 kWh."])]),
  ]),
 U(r"Bài 14 – 15. Bếp hồng ngoại. Dự án an toàn và tiết kiệm điện", [
   r"<b>Bếp hồng ngoại</b>: mặt bếp kính chịu nhiệt, mâm nhiệt hồng ngoại, bảng điều khiển. Mâm nhiệt nóng lên, truyền nhiệt cho nồi; dùng được hầu hết loại nồi đáy phẳng.",
   r"Sử dụng an toàn: không chạm vào mặt bếp khi đang nóng; không để vật dễ cháy gần bếp; lau mặt bếp khi đã nguội.",
   r"<b>Dự án tiết kiệm điện</b>: thống kê đồ dùng điện trong nhà (công suất, thời gian dùng) → tính điện năng → đề xuất cách tiết kiệm.",
  ], S(360, 120, table(10, 10, [["Đồ dùng", "P (W)", "t (h/ngày)", "A (Wh)"], ["Quạt", "50", "8", "400"], ["Tivi", "100", "3", "300"], ["Đèn LED", "10", "6", "60"]], [100, 70, 90, 80]), cap="Bảng thống kê điện năng"),
  [(r"Lập bảng và tính tổng điện năng", r"Với mỗi đồ dùng tính $A = P \cdot t$; cộng tất cả; nhân số ngày để có điện năng cả tháng.",
    [(r"Dựa vào bảng trên, tính điện năng gia đình dùng cho ba thiết bị trong 30 ngày (kWh).", [
      r"Một ngày: $400 + 300 + 60 = 760$ Wh.",
      r"30 ngày: $760 \cdot 30 = 22\,800$ Wh $= 22{,}8$ kWh.",
      r"Muốn tiết kiệm: giảm giờ xem tivi, tắt quạt khi ra khỏi phòng.",
      r"Vậy ba thiết bị tiêu thụ 22,8 kWh mỗi tháng."])]),
  ]),
 ]),
]

G = {"6": G6}
