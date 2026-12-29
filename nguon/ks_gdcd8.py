# Sổ tay Giáo dục công dân 8 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes, tree
from ks_anh6 import two
SUBJ = "Giáo dục công dân"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def steps3(a, b, c):
    return boxes([a, b, c], y=30)

def steps4(items):
    out = ""
    for i, (a, b) in enumerate(items):
        x = 8 + i * 88
        out += R(x, 30, 80, 46, "s f1" if i % 2 == 0 else "s f2", 8) + T(x + 40, 50, a, "t b") + T(x + 40, 67, b, "t sm")
    return out

TH = r"Xử lí tình huống"
TH_M = r"Bước 1: xác định nhân vật và vấn đề đang gặp. Bước 2: đánh giá việc làm đúng hay sai, căn cứ vào chuẩn mực đạo đức hoặc quy định pháp luật. Bước 3: đề xuất cách ứng xử phù hợp, an toàn."

G8 = [
CH(r"Giáo dục đạo đức", [
  r"Tự hào về truyền thống dân tộc Việt Nam; tôn trọng sự đa dạng của các dân tộc.",
  r"Lao động cần cù, sáng tạo; bảo vệ lẽ phải.",
  r"Bảo vệ môi trường và tài nguyên thiên nhiên.",
 ], [
 U(r"Bài 1. Tự hào về truyền thống dân tộc Việt Nam", [
   r"<b>Truyền thống dân tộc</b> là những giá trị tinh thần (tư tưởng, đạo đức, lối sống, cách ứng xử, phong tục…) được hình thành trong quá trình lịch sử lâu dài và được truyền từ thế hệ này sang thế hệ khác.",
   r"<b>Một số truyền thống tiêu biểu</b>: yêu nước; đoàn kết; cần cù lao động; hiếu học; tôn sư trọng đạo; hiếu thảo; nhân nghĩa, \"uống nước nhớ nguồn\"; truyền thống văn hoá (lễ hội, áo dài, hát quan họ, ca trù, nghề thủ công…).",
   r"<b>Ý nghĩa</b>: truyền thống là tài sản vô giá, góp phần tạo nên bản sắc riêng của dân tộc Việt Nam; giúp mỗi người có thêm sức mạnh, niềm tin để vượt khó, phát triển và hội nhập với thế giới.",
   r"<b>Cách giữ gìn, phát huy</b>: tìm hiểu, trân trọng, tự hào về truyền thống; học tập, rèn luyện tốt; tích cực tham gia các hoạt động tri ân, giữ gìn văn hoá; phê phán việc làm xa rời, xuyên tạc, xúc phạm truyền thống.",
   r"Lưu ý: tự hào không có nghĩa là bảo thủ, giữ cả những hủ tục lạc hậu; cần tiếp thu có chọn lọc cái hay của các dân tộc khác.",
  ], S(360, 130, tree("Truyền thống", [("Yêu nước", "giữ nước"), ("Đoàn kết", "tương thân"), ("Hiếu học", "tôn sư"), ("Văn hoá", "lễ hội, nghề")], w=84), cap="Một số truyền thống tốt đẹp của dân tộc Việt Nam"),
  [(r"Nhận biết việc làm giữ gìn truyền thống", r"Việc làm thể hiện sự trân trọng, tìm hiểu, tiếp nối và lan toả giá trị tốt đẹp của dân tộc là giữ gìn truyền thống; việc chê bai, xa rời, chạy theo cái lạ thiếu chọn lọc là trái với truyền thống.",
    [(r"Việc nào thể hiện lòng tự hào về truyền thống dân tộc: (1) tham gia dọn dẹp nghĩa trang liệt sĩ; (2) cho rằng áo dài là lỗi thời; (3) giới thiệu món ăn quê hương cho bạn nước ngoài; (4) học tập chăm chỉ để đạt học bổng?", [
      r"(1) Thể hiện truyền thống \"uống nước nhớ nguồn\", tri ân người có công ⇒ đúng.",
      r"(2) Coi thường trang phục truyền thống ⇒ chưa đúng.",
      r"(3) Lan toả nét đẹp văn hoá ẩm thực ⇒ đúng.",
      r"(4) Phát huy truyền thống hiếu học ⇒ đúng.",
      r"Vậy các việc (1), (3), (4) thể hiện lòng tự hào về truyền thống dân tộc."])]),
   (TH, TH_M,
    [(r"Trong buổi sinh hoạt lớp, M. cho rằng \"Học các lễ hội truyền thống chỉ tốn thời gian, giới trẻ nên theo trào lưu nước ngoài\". Em sẽ góp ý thế nào?", [
      r"Vấn đề: M. coi nhẹ giá trị văn hoá truyền thống.",
      r"Đánh giá: ý kiến của M. chưa đúng; lễ hội là nơi lưu giữ lịch sử, tín ngưỡng, nghệ thuật, tạo nên bản sắc dân tộc.",
      r"Góp ý: tiếp thu cái hay của nước ngoài là cần thiết nhưng phải có chọn lọc, không được quay lưng với văn hoá dân tộc; M. có thể tìm hiểu một lễ hội ở quê mình để thấy giá trị của nó.",
      r"Vậy em cần góp ý nhẹ nhàng để M. hiểu và biết trân trọng truyền thống dân tộc."])]),
  ]),
 U(r"Bài 2. Tôn trọng sự đa dạng của các dân tộc", [
   r"Việt Nam có <b>54 dân tộc</b> anh em cùng chung sống. Trên thế giới có hàng nghìn dân tộc với nhiều nền văn hoá khác nhau.",
   r"<b>Sự đa dạng</b> của các dân tộc thể hiện ở: ngôn ngữ, trang phục, nhà ở, ẩm thực, phong tục tập quán, lễ hội, tín ngưỡng, nghệ thuật…",
   r"<b>Biểu hiện tôn trọng</b>: tìm hiểu, học hỏi văn hoá các dân tộc; tôn trọng ngôn ngữ, trang phục, phong tục của họ; không kì thị, phân biệt đối xử, không chế giễu sự khác biệt; ứng xử bình đẳng, thân thiện.",
   r"<b>Ý nghĩa</b>: giúp các dân tộc hiểu biết, đoàn kết, hợp tác cùng phát triển; làm phong phú nền văn hoá chung; góp phần giữ gìn hoà bình.",
   r"Cần phê phán: thái độ kì thị, coi thường dân tộc khác; tư tưởng cho rằng văn hoá của mình là duy nhất đúng.",
  ], S(360, 130, tree("Đa dạng", [("Ngôn ngữ", "chữ viết"), ("Trang phục", "nhà ở"), ("Ẩm thực", "món ăn"), ("Lễ hội", "phong tục")], w=84), cap="Các biểu hiện của sự đa dạng dân tộc"),
  [(r"Đánh giá thái độ, hành vi", r"Hành vi thể hiện sự tò mò tích cực, học hỏi, bình đẳng là tôn trọng; hành vi chế giễu, xa lánh, áp đặt văn hoá của mình lên người khác là thiếu tôn trọng.",
    [(r"Lớp em có bạn H. người dân tộc Mông mới chuyển đến. Một số bạn bắt chước giọng nói của H. để trêu chọc. Em nhận xét và sẽ làm gì?", [
      r"Vấn đề: H. bị trêu chọc vì khác biệt về giọng nói.",
      r"Đánh giá: hành vi của các bạn là kì thị, thiếu tôn trọng sự đa dạng dân tộc, làm H. tổn thương.",
      r"Cách làm: khuyên các bạn dừng lại; chủ động làm quen, giúp H. hoà nhập; đề xuất lớp tổ chức buổi tìm hiểu văn hoá dân tộc Mông.",
      r"Vậy em cần tôn trọng, giúp đỡ H. và vận động các bạn cùng đối xử bình đẳng."])]),
   (r"Kể biểu hiện của sự đa dạng", r"Nêu theo từng mặt: ngôn ngữ, trang phục, nhà ở, ẩm thực, lễ hội; mỗi mặt cho một ví dụ cụ thể.",
    [(r"Nêu ba ví dụ thể hiện sự đa dạng văn hoá giữa các dân tộc ở Việt Nam.", [
      r"Nhà ở: người Ê-đê có nhà dài, nhiều dân tộc vùng núi có nhà sàn.",
      r"Lễ hội: người Khơ-me có lễ Chôl Chnăm Thmây; người Chăm có lễ Ka-tê.",
      r"Ẩm thực: người Thái có món cơm lam, cá nướng (pa pỉnh tộp).",
      r"Vậy văn hoá các dân tộc rất phong phú, mỗi dân tộc đều có nét đẹp riêng cần được tôn trọng."])]),
  ]),
 U(r"Bài 3. Lao động cần cù, sáng tạo", [
   r"<b>Lao động cần cù</b> là chăm chỉ, chịu khó, làm việc thường xuyên, miệt mài, không ngại khó khăn, gian khổ.",
   r"<b>Lao động sáng tạo</b> là luôn suy nghĩ, tìm tòi, cải tiến để tìm ra cách làm mới, sản phẩm mới, đạt năng suất, chất lượng, hiệu quả cao hơn.",
   r"<b>Biểu hiện</b>: chăm chỉ, kiên trì, có kế hoạch; không ngại khó; luôn tìm cách cải tiến phương pháp học tập, làm việc; mạnh dạn đề xuất ý tưởng mới.",
   r"<b>Ý nghĩa</b>: giúp con người làm việc hiệu quả, tạo ra nhiều của cải, thành công trong cuộc sống; góp phần xây dựng đất nước giàu mạnh.",
   r"Trái với cần cù, sáng tạo: lười biếng, ỷ lại, làm qua loa, đại khái; làm việc máy móc, rập khuôn, không chịu đổi mới.",
  ], S(360, 110, two("Cần cù", "chăm chỉ, chịu khó", "Sáng tạo", "tìm cách làm mới"), T(180, 104, r"→ năng suất, chất lượng, hiệu quả", "t sm a"), cap="Hai phẩm chất của người lao động"),
  [(r"Phân biệt cần cù và sáng tạo", r"Cần cù gắn với sự chăm chỉ, bền bỉ (làm nhiều, làm đều); sáng tạo gắn với cái mới, cách làm mới hiệu quả hơn. Một việc có thể thể hiện cả hai.",
    [(r"Bạn T. mỗi tối dành 1 giờ ôn bài; khi thấy cách học thuộc lòng không hiệu quả, T. chuyển sang vẽ sơ đồ tư duy và kết quả tốt lên rõ rệt. T. thể hiện phẩm chất gì?", [
      r"Ôn bài đều đặn mỗi tối ⇒ cần cù.",
      r"Đổi sang cách học bằng sơ đồ tư duy để hiệu quả hơn ⇒ sáng tạo.",
      r"Vậy T. vừa cần cù vừa sáng tạo trong học tập."])]),
   (r"Rèn luyện lao động cần cù, sáng tạo", r"Lập kế hoạch, làm việc đều đặn; sau mỗi việc tự hỏi \"có cách nào làm nhanh hơn, tốt hơn không?\"; học hỏi người khác.",
    [(r"Gợi ý cho học sinh lớp 8 hai việc làm cụ thể để rèn tính sáng tạo khi làm việc nhà.", [
      r"Sắp xếp lại góc học tập, tủ quần áo theo cách mới cho gọn, dễ tìm.",
      r"Tận dụng chai nhựa cũ làm chậu trồng cây, hộp đựng bút.",
      r"Vậy sáng tạo có thể bắt đầu từ những việc nhỏ hằng ngày, miễn là tìm được cách làm tốt hơn."])]),
  ]),
 U(r"Bài 4. Bảo vệ lẽ phải", [
   r"<b>Lẽ phải</b> là những điều được coi là đúng đắn, phù hợp với đạo lí và lợi ích chung của xã hội.",
   r"<b>Bảo vệ lẽ phải</b> là công nhận, ủng hộ, tuân theo và bảo vệ những điều đúng đắn; biết điều chỉnh suy nghĩ, hành vi theo hướng tích cực; đấu tranh, phê phán những quan điểm, việc làm sai trái.",
   r"<b>Biểu hiện</b>: dám nói thật, dám nhận lỗi; lên tiếng bảo vệ người bị bắt nạt, bị đối xử bất công; không a dua, không im lặng trước cái sai; khiêm tốn tiếp thu ý kiến đúng của người khác.",
   r"<b>Ý nghĩa</b>: giúp mọi người có cách ứng xử đúng đắn, góp phần làm lành mạnh các mối quan hệ xã hội, đẩy lùi cái xấu, cái ác.",
   r"Lưu ý: bảo vệ lẽ phải cần <b>khéo léo và an toàn</b> (báo thầy cô, người lớn, cơ quan chức năng), không dùng bạo lực, không tự ý xử lí khi nguy hiểm. Trái với bảo vệ lẽ phải: gió chiều nào che chiều ấy, \"dĩ hoà vi quý\" bất chấp đúng sai, nói sai sự thật.",
  ], S(360, 110, steps3(("Nhận ra", "đúng – sai"), ("Ủng hộ", "điều đúng"), ("Phê phán", "điều sai")), cap="Các bước bảo vệ lẽ phải"),
  [(TH, TH_M,
    [(r"Trong giờ kiểm tra, K. thấy nhóm bạn thân trao đổi bài. Sau đó cô hỏi cả lớp, các bạn dặn K. im lặng \"vì tình bạn\". Nếu là K., em sẽ làm gì?", [
      r"Vấn đề: nhóm bạn gian lận, K. bị đặt vào thế phải bao che.",
      r"Đánh giá: im lặng là bao che cái sai, không công bằng với các bạn làm bài nghiêm túc; giúp bạn đúng cách mới là tình bạn thật.",
      r"Cách làm: K. khuyên các bạn tự nhận lỗi với cô; nếu các bạn không nghe, K. trung thực trả lời khi cô hỏi, nói rõ mong các bạn tiến bộ.",
      r"Vậy K. nên bảo vệ lẽ phải một cách khéo léo, không bao che cho việc làm sai."])]),
   (r"Nhận diện câu nói trái với lẽ phải", r"Câu tục ngữ, thành ngữ đề cao sự im lặng, cầu an, ba phải là trái với bảo vệ lẽ phải; câu đề cao sự thẳng thắn, công bằng là phù hợp.",
    [(r"Câu nào trái với bảo vệ lẽ phải: (1) \"Gió chiều nào che chiều ấy\"; (2) \"Thẳng như ruột ngựa\"; (3) \"Một điều nhịn chín điều lành\" (dùng để im lặng trước bất công)?", [
      r"(1) Thay đổi thái độ theo người có lợi ⇒ trái với lẽ phải.",
      r"(2) Thẳng thắn, nói đúng sự thật ⇒ phù hợp.",
      r"(3) Nếu dùng để né tránh, im lặng trước bất công ⇒ trái với lẽ phải.",
      r"Vậy (1) và (3) (trong hoàn cảnh này) trái với bảo vệ lẽ phải."])]),
  ]),
 U(r"Bài 5. Bảo vệ môi trường và tài nguyên thiên nhiên", [
   r"<b>Môi trường</b> bao gồm các yếu tố vật chất tự nhiên và nhân tạo quan hệ mật thiết với nhau, bao quanh con người, ảnh hưởng đến đời sống, sức khoẻ, sản xuất của con người và sinh vật.",
   r"<b>Tài nguyên thiên nhiên</b> là những của cải vật chất có sẵn trong tự nhiên mà con người khai thác, sử dụng: đất, nước, rừng, khoáng sản, biển, các loài động vật, thực vật…",
   r"<b>Vai trò</b>: môi trường và tài nguyên là nền tảng cho sự sống và phát triển kinh tế – xã hội. Chúng đang bị suy thoái do khai thác bừa bãi, chặt phá rừng, xả thải, rác thải nhựa…",
   r"<b>Một số quy định pháp luật</b> (Luật Bảo vệ môi trường 2020 và các luật liên quan): nghiêm cấm phá hoại, khai thác trái phép rừng, khoáng sản; xả chất thải chưa xử lí ra môi trường; săn bắt, buôn bán động vật hoang dã quý hiếm; vận chuyển, chôn lấp chất độc trái quy định.",
   r"<b>Học sinh cần</b>: tiết kiệm điện, nước; phân loại rác; hạn chế đồ nhựa dùng một lần; trồng và chăm sóc cây xanh; tuyên truyền, nhắc nhở và báo cho cơ quan chức năng khi phát hiện vi phạm.",
  ], S(380, 120, boxes([("Giảm", "dùng ít đi"), ("Tái sử dụng", "dùng lại"), ("Tái chế", "làm mới")], y=30, x0=20, w=104), cap="Nguyên tắc 3R trong bảo vệ môi trường"),
  [(r"Phân loại hành vi", r"Hành vi giữ gìn, sử dụng tiết kiệm, tái tạo tài nguyên là bảo vệ; hành vi khai thác quá mức, làm ô nhiễm, huỷ hoại là vi phạm.",
    [(r"Hành vi nào vi phạm quy định bảo vệ môi trường: (1) đốt rừng làm nương rẫy; (2) dùng điện để đánh bắt cá; (3) mang túi vải khi đi chợ; (4) xả nước thải chưa xử lí ra sông?", [
      r"(1) Phá rừng trái phép ⇒ vi phạm.",
      r"(2) Huỷ diệt nguồn lợi thuỷ sản ⇒ vi phạm.",
      r"(3) Giảm rác thải nhựa ⇒ bảo vệ môi trường.",
      r"(4) Gây ô nhiễm nguồn nước ⇒ vi phạm.",
      r"Vậy các hành vi (1), (2), (4) vi phạm quy định bảo vệ môi trường."])]),
   (TH, TH_M,
    [(r"Gần trường em có một xưởng nhỏ thường xả nước thải đen, hôi xuống mương vào ban đêm. Em sẽ làm gì?", [
      r"Vấn đề: xả thải gây ô nhiễm nước, ảnh hưởng sức khoẻ người dân.",
      r"Đánh giá: đây là hành vi vi phạm pháp luật về bảo vệ môi trường.",
      r"Cách làm: không tự ý đối chất; báo với bố mẹ, thầy cô để cùng phản ánh tới chính quyền địa phương (UBND xã, phường) hoặc cơ quan quản lí môi trường.",
      r"Vậy em nên báo người lớn và cơ quan chức năng để hành vi xả thải được xử lí."])]),
  ]),
 ]),
CH(r"Giáo dục kĩ năng sống", [
  r"Xác định mục tiêu cá nhân và lập kế hoạch thực hiện.",
  r"Phòng, chống bạo lực gia đình.",
 ], [
 U(r"Bài 6. Xác định mục tiêu cá nhân", [
   r"<b>Mục tiêu cá nhân</b> là những điều cá nhân mong muốn đạt được trong một khoảng thời gian nhất định và nỗ lực để thực hiện. Có mục tiêu <b>ngắn hạn</b> (vài ngày, vài tuần, một học kì) và <b>dài hạn</b> (một năm, nhiều năm, nghề nghiệp tương lai).",
   r"Mục tiêu tốt nên theo tiêu chí <b>SMART</b>: cụ thể (S), đo lường được (M), có thể đạt được (A), thực tế, phù hợp với bản thân (R), có thời hạn (T).",
   r"<b>Các bước lập kế hoạch</b>: (1) xác định mục tiêu; (2) liệt kê việc cần làm, thời gian thực hiện; (3) xác định thuận lợi, khó khăn và biện pháp khắc phục; (4) thực hiện, theo dõi và điều chỉnh khi cần.",
   r"<b>Ý nghĩa</b>: giúp định hướng hành động, tập trung thời gian, công sức; tạo động lực, tự tin; dễ đánh giá được sự tiến bộ của bản thân.",
   r"Lưu ý hay nhầm: \"Em muốn học giỏi\" mới là mong muốn chung chung; \"Cuối học kì I đạt điểm Toán từ 8 trở lên\" mới là mục tiêu cụ thể, đo được, có thời hạn.",
  ], S(400, 110, boxes([("S", "cụ thể"), ("M", "đo được"), ("A", "khả thi"), ("R", "phù hợp"), ("T", "thời hạn")], y=30, w=64, gap=14, x0=12), cap="Tiêu chí SMART của một mục tiêu"),
  [(r"Viết mục tiêu theo SMART", r"Chuyển mong muốn chung thành mục tiêu có: việc cụ thể, con số đo được, mức vừa sức, phù hợp bản thân, mốc thời gian.",
    [(r"Hãy sửa mong muốn \"Em muốn giỏi Tiếng Anh\" thành một mục tiêu theo SMART.", [
      r"Cụ thể: tăng vốn từ vựng và kĩ năng nghe.",
      r"Đo được: học 5 từ mới mỗi ngày, nghe 15 phút mỗi tối; điểm kiểm tra cuối kì từ 8 trở lên.",
      r"Khả thi và phù hợp: vừa với thời gian biểu, hỗ trợ ước mơ học ngành du lịch.",
      r"Thời hạn: đến hết học kì II năm học này.",
      r"Vậy mục tiêu SMART: \"Đến hết học kì II, mỗi ngày học 5 từ mới và nghe 15 phút để đạt điểm Tiếng Anh cuối kì từ 8 trở lên\"."])]),
   (r"Phân loại mục tiêu ngắn hạn, dài hạn", r"Căn cứ thời gian để đạt được: dưới một năm (vài tuần, một kì) là ngắn hạn; một năm trở lên, gắn với nghề nghiệp, cuộc đời là dài hạn.",
    [(r"Phân loại: (1) trở thành kĩ sư công nghệ thông tin; (2) đọc xong một cuốn sách trong tháng này; (3) đỗ vào trường trung học phổ thông mình mong muốn.", [
      r"(1) Gắn với nghề nghiệp, cần nhiều năm ⇒ dài hạn.",
      r"(2) Thực hiện trong một tháng ⇒ ngắn hạn.",
      r"(3) Cần khoảng hai năm học (lớp 8, 9) ⇒ dài hạn (so với hiện tại).",
      r"Vậy (2) là mục tiêu ngắn hạn; (1) và (3) là mục tiêu dài hạn."])]),
  ]),
 U(r"Bài 7. Phòng, chống bạo lực gia đình", [
   r"<b>Bạo lực gia đình</b> là hành vi cố ý của thành viên gia đình gây tổn hại hoặc có khả năng gây tổn hại về thể chất, tinh thần, tình dục, kinh tế đối với thành viên khác trong gia đình.",
   r"<b>Các hình thức</b>: bạo lực <b>thể chất</b> (đánh đập, hành hạ); <b>tinh thần</b> (lăng mạ, chì chiết, xúc phạm, cô lập, đuổi khỏi nhà); <b>kinh tế</b> (chiếm đoạt, kiểm soát tài sản, thu nhập để tạo sự lệ thuộc; cưỡng ép lao động quá sức); <b>tình dục</b>. Cưỡng ép tảo hôn, bỏ mặc không chăm sóc thành viên là người cao tuổi, trẻ em… cũng là bạo lực gia đình.",
   r"<b>Tác hại</b>: gây tổn thương thể chất, tinh thần cho nạn nhân (nhất là trẻ em); làm gia đình tan vỡ; ảnh hưởng đến trật tự, an toàn xã hội. Người có hành vi bạo lực gia đình có thể bị xử lí hành chính hoặc truy cứu trách nhiệm hình sự.",
   r"<b>Pháp luật</b>: Luật Phòng, chống bạo lực gia đình năm 2022 nghiêm cấm các hành vi bạo lực gia đình, cưỡng ép, kích động, che giấu bạo lực gia đình; trả thù, đe doạ người phát hiện, báo tin.",
   r"<b>Cách ứng phó</b>: giữ bình tĩnh, tìm nơi an toàn; kể với người tin cậy (ông bà, thầy cô); báo cho công an, UBND xã, phường; gọi <b>113</b> (công an) hoặc <b>111</b> (Tổng đài quốc gia bảo vệ trẻ em) khi cần.",
  ], S(360, 130, tree("Bạo lực gia đình", [("Thể chất", "đánh đập"), ("Tinh thần", "lăng mạ"), ("Kinh tế", "kiểm soát tiền"), ("Tình dục", "xâm hại")], w=84), cap="Các hình thức bạo lực gia đình"),
  [(r"Nhận diện hình thức bạo lực gia đình", r"Xem hành vi gây tổn hại về mặt nào: cơ thể ⇒ thể chất; danh dự, tâm lí ⇒ tinh thần; tiền bạc, tài sản, sức lao động ⇒ kinh tế.",
    [(r"Xác định hình thức bạo lực: (1) bố thường xuyên chửi mắng, chê con \"vô dụng\"; (2) chồng giữ toàn bộ lương của vợ, không cho vợ chi tiêu; (3) anh đánh em gây bầm tím.", [
      r"(1) Xúc phạm, gây tổn thương tâm lí ⇒ bạo lực tinh thần.",
      r"(2) Kiểm soát thu nhập để tạo sự lệ thuộc ⇒ bạo lực kinh tế.",
      r"(3) Gây thương tích trên cơ thể ⇒ bạo lực thể chất.",
      r"Vậy ba hành vi lần lượt là bạo lực tinh thần, kinh tế và thể chất."])]),
   (TH, TH_M,
    [(r"Nhà hàng xóm thường có tiếng la hét; bạn P. (con nhà hàng xóm) hay đến lớp với vết bầm tím và kể bị bố đánh khi say rượu. Em nên làm gì?", [
      r"Vấn đề: P. có dấu hiệu là nạn nhân của bạo lực gia đình.",
      r"Đánh giá: hành vi của bố P. vi phạm pháp luật, xâm phạm quyền được bảo vệ của trẻ em.",
      r"Cách làm: động viên, giữ bí mật cho P. với các bạn; báo ngay với thầy cô chủ nhiệm, bố mẹ mình; có thể gọi 111 để được hỗ trợ; không tự ý can thiệp gây nguy hiểm cho bản thân.",
      r"Vậy em cần báo người lớn tin cậy và cơ quan có trách nhiệm để P. được bảo vệ kịp thời."])]),
  ]),
 ]),
CH(r"Giáo dục kinh tế", [
  r"Ý nghĩa của việc lập kế hoạch chi tiêu; các bước lập kế hoạch chi tiêu hợp lí.",
 ], [
 U(r"Bài 8. Lập kế hoạch chi tiêu", [
   r"<b>Kế hoạch chi tiêu</b> là bản dự tính các khoản chi trong một khoảng thời gian dựa trên số tiền mình có, nhằm sử dụng tiền hợp lí, đúng mục đích.",
   r"<b>Ý nghĩa</b>: giúp cân đối thu – chi, tránh tiêu hoang phí, thiếu hụt; hình thành thói quen tiết kiệm; thực hiện được các mục tiêu tài chính (mua đồ dùng, quỹ dự phòng); rèn tính tự chủ, trách nhiệm.",
   r"<b>Các bước</b>: (1) xác định mục tiêu chi tiêu và tiết kiệm; (2) tính tổng số tiền có (tiền tiêu vặt, tiền thưởng…); (3) liệt kê khoản chi, chia thành <b>cần thiết</b> (ăn sáng, đồ dùng học tập) và <b>mong muốn</b> (đồ chơi, quà vặt); (4) dành một phần để tiết kiệm; (5) thực hiện, ghi chép và điều chỉnh.",
   r"<b>Nguyên tắc</b>: chi tiêu không vượt quá số tiền có; ưu tiên khoản cần thiết trước khoản mong muốn; luôn \"trả cho mình trước\" một phần tiết kiệm; không vay mượn để mua sắm theo phong trào.",
   r"Lưu ý: kế hoạch có thể điều chỉnh khi hoàn cảnh thay đổi, nhưng phải ghi chép để biết tiền đã đi đâu.",
  ], S(360, 150, bars(40, 110, 290, 80, [200, 120, 80], ["Cần thiết", "Tiết kiệm", "Mong muốn"]), T(185, 143, r"Ví dụ chia 400 nghìn đồng/tháng (đơn vị: nghìn đồng)", "t sm"), cap="Một kế hoạch chi tiêu tháng"),
  [(r"Lập bảng kế hoạch chi tiêu", r"Tính tổng tiền có; liệt kê khoản cần thiết trước, trích tiết kiệm; phần còn lại mới dành cho khoản mong muốn; kiểm tra tổng chi + tiết kiệm = tổng tiền có.",
    [(r"Mỗi tháng Lan có 500 nghìn đồng tiền tiêu vặt. Lan muốn sau 4 tháng mua được chiếc cặp giá 400 nghìn đồng. Tiền ăn sáng thêm và đồ dùng học tập hết khoảng 300 nghìn đồng/tháng. Hãy giúp Lan lập kế hoạch.", [
      r"Mục tiêu: tiết kiệm 400 nghìn đồng trong 4 tháng ⇒ mỗi tháng cần để dành $400 : 4 = 100$ nghìn đồng.",
      r"Khoản cần thiết: 300 nghìn đồng/tháng.",
      r"Còn lại cho khoản mong muốn: $500 - 300 - 100 = 100$ nghìn đồng/tháng.",
      r"Ghi chép chi tiêu hằng tuần; nếu tháng nào chi vượt thì giảm khoản mong muốn.",
      r"Vậy mỗi tháng Lan chi 300 nghìn cho khoản cần thiết, để dành 100 nghìn và tiêu tối đa 100 nghìn cho khoản mong muốn."])]),
   (r"Phân biệt khoản cần thiết và khoản mong muốn", r"Cần thiết: thiếu nó ảnh hưởng đến học tập, sinh hoạt, sức khoẻ. Mong muốn: có thì vui hơn nhưng không có vẫn sinh hoạt bình thường.",
    [(r"Xếp loại các khoản: (1) mua vở, bút; (2) mua thẻ game; (3) tiền xe buýt đi học; (4) mua áo theo trào lưu.", [
      r"(1) và (3) phục vụ trực tiếp việc học, đi lại ⇒ cần thiết.",
      r"(2) và (4) để giải trí, theo sở thích ⇒ mong muốn.",
      r"Vậy khoản cần thiết: (1), (3); khoản mong muốn: (2), (4)."])]),
  ]),
 ]),
CH(r"Giáo dục pháp luật", [
  r"Phòng ngừa tai nạn vũ khí, cháy, nổ và các chất độc hại.",
  r"Quyền và nghĩa vụ lao động của công dân; lao động chưa thành niên.",
 ], [
 U(r"Bài 9. Phòng ngừa tai nạn vũ khí, cháy, nổ và các chất độc hại", [
   r"<b>Tai nạn vũ khí, cháy, nổ và các chất độc hại</b> là những tai nạn gây ra bởi vũ khí (súng, đạn, vật liệu nổ, vũ khí thô sơ…), cháy nổ (bình gas, điện, pháo, xăng dầu…) và chất độc hại (hoá chất, thuốc trừ sâu, chất phóng xạ…).",
   r"<b>Nguyên nhân</b>: thiếu hiểu biết, chủ quan, sử dụng sai cách; tò mò nghịch vật lạ, bom mìn còn sót lại; tàng trữ, sử dụng trái phép; sơ ý khi dùng lửa, điện; vi phạm quy định an toàn.",
   r"<b>Hậu quả</b>: gây thương tích, tử vong, thiệt hại tài sản, ô nhiễm môi trường, ảnh hưởng an ninh trật tự.",
   r"<b>Quy định pháp luật</b>: nghiêm cấm sản xuất, tàng trữ, vận chuyển, mua bán, sử dụng trái phép vũ khí, vật liệu nổ, chất phóng xạ, chất độc; nghiêm cấm sản xuất, buôn bán, đốt pháo nổ; cơ quan, tổ chức, cá nhân quản lí, sử dụng các loại này phải được phép và tuân thủ quy định an toàn.",
   r"<b>Học sinh cần</b>: không nghịch, cưa, đục bom mìn, vật lạ; không đốt pháo nổ; dùng điện, gas an toàn; để hoá chất đúng nơi, có nhãn; khi có cháy gọi <b>114</b>, cấp cứu <b>115</b>, báo công an <b>113</b>.",
  ], S(360, 110, steps4([("114", "cứu hoả"), ("115", "cấp cứu"), ("113", "công an"), ("111", "trẻ em")]), cap="Các số điện thoại khẩn cấp cần nhớ"),
  [(r"Nhận diện nguy cơ và cách xử lí", r"Xác định vật/chất nguy hiểm thuộc loại nào (vũ khí, cháy nổ, độc hại); không tự ý tiếp xúc; báo người lớn, gọi số khẩn cấp phù hợp.",
    [(r"Đi chăn trâu, bạn Q. phát hiện một vật bằng kim loại hoen gỉ, hình giống quả đạn pháo. Q. định mang về bán phế liệu. Em khuyên Q. thế nào?", [
      r"Vấn đề: vật lạ có thể là bom, mìn, đạn còn sót lại sau chiến tranh, rất dễ phát nổ.",
      r"Đánh giá: mang về, cưa, đập để bán phế liệu là cực kì nguy hiểm, có thể gây chết người.",
      r"Cách làm: không chạm vào, đánh dấu vị trí, tránh xa và báo ngay cho người lớn, công an hoặc chính quyền địa phương.",
      r"Vậy Q. không được mang vật lạ về mà phải báo cơ quan chức năng xử lí."])]),
   (r"Xử lí khi xảy ra cháy", r"Bình tĩnh; báo động và gọi 114; ngắt điện nếu an toàn; thoát theo lối gần nhất, cúi thấp, che mũi miệng bằng khăn ướt; không dùng thang máy, không quay lại lấy đồ.",
    [(r"Đang ở nhà một mình, em thấy khói bốc ra từ ổ điện phòng khách. Em sẽ làm gì?", [
      r"Ngắt cầu dao điện tổng nếu ở gần và an toàn; không dùng nước dập lửa điện.",
      r"Nếu lửa lớn: hô hoán hàng xóm, thoát ra ngoài, cúi thấp, che mũi bằng khăn ướt.",
      r"Gọi 114 báo địa chỉ cụ thể; gọi cho bố mẹ.",
      r"Vậy em cần ngắt điện, thoát ra nơi an toàn và gọi 114, không cố dập lửa khi không an toàn."])]),
  ]),
 U(r"Bài 10. Quyền và nghĩa vụ lao động của công dân", [
   r"<b>Lao động</b> là hoạt động có mục đích của con người tạo ra của cải vật chất và các giá trị tinh thần cho xã hội; là điều kiện để con người tồn tại và phát triển.",
   r"<b>Quyền lao động</b> (Hiến pháp 2013, Bộ luật Lao động 2019): làm việc, tự do lựa chọn việc làm, nghề nghiệp, nơi làm việc; học nghề, nâng cao trình độ; hưởng lương phù hợp, được bảo đảm an toàn, vệ sinh lao động; nghỉ ngơi theo chế độ; tham gia tổ chức đại diện người lao động.",
   r"<b>Nghĩa vụ lao động</b>: thực hiện hợp đồng lao động, chấp hành kỉ luật lao động, nội quy; tuân thủ sự quản lí, điều hành hợp pháp của người sử dụng lao động; thực hiện quy định về bảo hiểm, an toàn lao động. Mỗi người có nghĩa vụ lao động để nuôi sống bản thân, gia đình, góp phần xây dựng đất nước.",
   r"<b>Hợp đồng lao động</b> là sự thoả thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên.",
   r"<b>Lao động chưa thành niên</b> (dưới 18 tuổi): từ đủ 15 đến dưới 18 tuổi không làm công việc nặng nhọc, độc hại, nguy hiểm, không quá 8 giờ/ngày và 40 giờ/tuần; từ đủ 13 đến dưới 15 tuổi chỉ làm công việc nhẹ theo danh mục, không quá 4 giờ/ngày và 20 giờ/tuần; dưới 13 tuổi chỉ làm một số công việc nghệ thuật, thể dục thể thao theo quy định. Nghiêm cấm cưỡng bức lao động, bóc lột sức lao động trẻ em.",
  ], S(400, 140, table(20, 20, [["Độ tuổi", "Được làm", "Tối đa"], ["Dưới 13", "nghệ thuật, thể thao", "theo quy định"], ["Đủ 13 – dưới 15", "công việc nhẹ", "4 giờ/ngày"], ["Đủ 15 – dưới 18", "không nặng, độc hại", "8 giờ/ngày"]], [110, 150, 100]), cap="Lao động chưa thành niên (Bộ luật Lao động 2019)"),
  [(r"Phân biệt quyền và nghĩa vụ lao động", r"Việc người lao động được hưởng, được lựa chọn là quyền; việc phải chấp hành, thực hiện là nghĩa vụ.",
    [(r"Xếp loại: (1) được trả lương đúng hạn; (2) chấp hành nội quy công ty; (3) được nghỉ phép năm; (4) bảo đảm an toàn khi sử dụng máy móc theo hướng dẫn.", [
      r"(1) và (3) là lợi ích người lao động được hưởng ⇒ quyền.",
      r"(2) và (4) là việc người lao động phải thực hiện ⇒ nghĩa vụ.",
      r"Vậy quyền: (1), (3); nghĩa vụ: (2), (4)."])]),
   (TH, TH_M,
    [(r"Một xưởng sản xuất thuê em V. (14 tuổi) làm việc 10 giờ mỗi ngày, tiếp xúc với hoá chất tẩy rửa, trả lương thấp. Việc làm của chủ xưởng đúng hay sai?", [
      r"Vấn đề: V. là lao động chưa thành niên (14 tuổi) bị sử dụng không đúng quy định.",
      r"Đánh giá: người từ đủ 13 đến dưới 15 tuổi chỉ được làm công việc nhẹ, không quá 4 giờ/ngày; tiếp xúc hoá chất độc hại, làm 10 giờ/ngày là vi phạm Bộ luật Lao động.",
      r"Cách làm: V. cần báo cho gia đình, chính quyền địa phương hoặc gọi 111; chủ xưởng phải bị xử lí theo pháp luật.",
      r"Vậy chủ xưởng đã vi phạm pháp luật về sử dụng lao động chưa thành niên."])]),
  ]),
 ]),
]

G = {"8": G8}
