# Sổ tay Giáo dục công dân 6 (Kết nối tri thức với cuộc sống, GDPT 2018)
from ku_common import *
from ks_van6 import CH, boxes, tree
from ks_anh6 import two
SUBJ = "Giáo dục công dân"

def steps3(a, b, c):
    return boxes([a, b, c], y=30)

TH = r"Xử lí tình huống"
TH_M = r"Bước 1: xác định nhân vật đang gặp vấn đề gì. Bước 2: đánh giá việc làm đúng hay sai, vì sao. Bước 3: đề xuất cách ứng xử phù hợp."

G6 = [
CH(r"Giáo dục đạo đức", [
  r"Tự hào về truyền thống gia đình, dòng họ; yêu thương con người.",
  r"Siêng năng, kiên trì; tôn trọng sự thật.",
 ], [
 U(r"Bài 1. Tự hào về truyền thống gia đình, dòng họ", [
   r"<b>Truyền thống gia đình, dòng họ</b> là những giá trị tốt đẹp được truyền từ đời này sang đời khác: truyền thống yêu nước, hiếu học, cần cù lao động, giữ nghề truyền thống…",
   r"<b>Ý nghĩa</b>: giúp ta có thêm kinh nghiệm, sức mạnh, động lực trong cuộc sống; góp phần làm phong phú truyền thống dân tộc.",
   r"<b>Cách giữ gìn, phát huy</b>: tìm hiểu, tự hào về truyền thống; chăm ngoan học tốt; không làm điều gì tổn hại đến thanh danh gia đình, dòng họ.",
   r"Cần phê phán hành vi chê bai, coi thường hoặc khoe khoang, lợi dụng truyền thống gia đình.",
  ], S(360, 110, steps3(("Tìm hiểu", "truyền thống"), ("Tự hào", "trân trọng"), ("Phát huy", "học tốt, sống tốt")), cap="Giữ gìn truyền thống gia đình, dòng họ"),
  [(TH, TH_M,
    [(r"Gia đình Lan có truyền thống làm gốm lâu đời nhưng Lan cho rằng nghề gốm \"quê mùa\", ngại kể với bạn bè. Em có nhận xét gì và khuyên Lan thế nào?", [
      r"Vấn đề: Lan chưa tự hào về nghề truyền thống của gia đình.",
      r"Đánh giá: suy nghĩ của Lan chưa đúng; nghề gốm là giá trị văn hoá quý được ông bà gìn giữ.",
      r"Lời khuyên: Lan nên tìm hiểu lịch sử nghề, giới thiệu sản phẩm gốm với bạn bè, học tập tốt để có thể phát triển nghề.",
      r"Vậy Lan cần trân trọng và tự hào về nghề truyền thống của gia đình."])]),
  ]),
 U(r"Bài 2. Yêu thương con người", [
   r"<b>Yêu thương con người</b> là quan tâm, giúp đỡ, làm những điều tốt đẹp cho người khác, nhất là những người gặp khó khăn.",
   r"<b>Biểu hiện</b>: quan tâm, chia sẻ, cảm thông, giúp đỡ, tha thứ, hi sinh quyền lợi của mình vì người khác.",
   r"<b>Ý nghĩa</b>: là truyền thống quý của dân tộc; giúp con người gắn kết, được mọi người yêu quý, xã hội tốt đẹp hơn.",
   r"Cần phê phán thói vô cảm, ích kỉ, thờ ơ trước khó khăn của người khác.",
  ], S(360, 120, tree("Yêu thương", [("Quan tâm", "hỏi han"), ("Chia sẻ", "giúp đỡ"), ("Tha thứ", "cảm thông")])),
  [(r"Nhận biết hành vi yêu thương con người", r"Hành vi xuất phát từ sự quan tâm, mong muốn điều tốt cho người khác, không vụ lợi là biểu hiện yêu thương.",
    [(r"Việc nào thể hiện yêu thương con người: (1) quyên góp sách vở cho bạn vùng lũ; (2) chế giễu bạn có hoàn cảnh khó khăn; (3) giúp cụ già qua đường?", [
      r"(1) Chia sẻ với người gặp hoạn nạn ⇒ yêu thương.",
      r"(2) Làm tổn thương người khác ⇒ trái với yêu thương.",
      r"(3) Giúp đỡ người già yếu ⇒ yêu thương.",
      r"Vậy việc (1) và (3) thể hiện lòng yêu thương con người."])]),
  ]),
 U(r"Bài 3. Siêng năng, kiên trì", [
   r"<b>Siêng năng</b> là cần cù, tự giác, miệt mài làm việc thường xuyên, đều đặn. <b>Kiên trì</b> là quyết tâm làm đến cùng, không nản lòng trước khó khăn.",
   r"<b>Biểu hiện</b>: tự giác học bài, làm việc nhà; gặp bài khó không bỏ cuộc; đặt mục tiêu và cố gắng đạt được.",
   r"<b>Ý nghĩa</b>: giúp thành công trong học tập, công việc; được mọi người tin yêu.",
   r"Trái với siêng năng, kiên trì: lười biếng, ỷ lại, dễ nản chí, làm việc qua loa.",
  ], S(360, 110, two("Siêng năng", "cần cù, tự giác", "Kiên trì", "làm đến cùng")),
  [(r"Rèn luyện siêng năng, kiên trì", r"Đặt mục tiêu cụ thể, lập kế hoạch hằng ngày, tự theo dõi và không bỏ dở khi gặp khó.",
    [(r"Nam học kém Tiếng Anh, định bỏ cuộc vì học mãi không tiến bộ. Em hãy giúp Nam lập kế hoạch.", [
      r"Mục tiêu: mỗi ngày học 10 từ mới, cuối tuần ôn lại.",
      r"Cách làm: viết từ vào sổ, đặt câu, nhờ bạn kiểm tra; học đều 30 phút mỗi tối.",
      r"Theo dõi: đánh dấu ngày đã học, mỗi tháng tự kiểm tra lại.",
      r"Vậy nếu Nam siêng năng học đều và kiên trì không bỏ cuộc, kết quả sẽ tiến bộ dần."])]),
  ]),
 U(r"Bài 4. Tôn trọng sự thật", [
   r"<b>Tôn trọng sự thật</b> là luôn nói đúng sự thật, suy nghĩ, hành động theo lẽ phải; không nói sai, nói dối.",
   r"<b>Biểu hiện</b>: nhận lỗi khi làm sai; không gian lận trong thi cử; dũng cảm bảo vệ lẽ phải; phản đối việc xuyên tạc sự thật.",
   r"<b>Ý nghĩa</b>: giúp con người nâng cao phẩm giá, được mọi người tin tưởng, xã hội lành mạnh.",
   r"Trường hợp đặc biệt: có thể chưa nói hết sự thật để động viên người bệnh nặng, nhưng mục đích phải tốt.",
  ], S(360, 110, two("Nên làm", "nói thật, nhận lỗi", "Không nên", "nói dối, gian lận")),
  [(TH, TH_M,
    [(r"Hùng làm vỡ lọ hoa của lớp nhưng sợ bị phạt nên im lặng, để cả lớp bị nhắc nhở. Em khuyên Hùng thế nào?", [
      r"Vấn đề: Hùng không dám nhận lỗi, để tập thể chịu trách nhiệm thay.",
      r"Đánh giá: việc im lặng là thiếu tôn trọng sự thật, không công bằng với các bạn.",
      r"Lời khuyên: Hùng nên gặp cô chủ nhiệm nhận lỗi, xin lỗi lớp và tìm cách khắc phục.",
      r"Vậy dũng cảm nói thật và nhận lỗi sẽ giúp Hùng được mọi người tin tưởng hơn."])]),
  ]),
 ]),
CH(r"Giáo dục kĩ năng sống", [
  r"Tự lập; tự nhận thức bản thân; ứng phó với tình huống nguy hiểm.",
 ], [
 U(r"Bài 5. Tự lập", [
   r"<b>Tự lập</b> là tự làm lấy, tự giải quyết công việc của mình, tự lo liệu, tạo dựng cuộc sống cho mình; không trông chờ, dựa dẫm vào người khác.",
   r"<b>Biểu hiện</b>: tự giác học tập, tự chuẩn bị đồ dùng, tự làm việc nhà phù hợp lứa tuổi.",
   r"<b>Ý nghĩa</b>: giúp con người thành công, được mọi người kính trọng.",
   r"Rèn luyện: tự làm những việc vừa sức hằng ngày, lập thời gian biểu, không ỷ lại.",
  ], S(360, 110, steps3(("Tự giác", "việc của mình"), ("Tự làm", "không ỷ lại"), ("Tự tin", "trưởng thành"))),
  [(r"Lập kế hoạch tự lập", r"Liệt kê các việc em có thể tự làm; sắp xếp vào thời gian biểu; thực hiện và tự đánh giá.",
    [(r"Kể ba việc học sinh lớp 6 có thể tự làm ở nhà để rèn tính tự lập.", [
      r"Tự soạn sách vở, đồ dùng học tập theo thời khoá biểu.",
      r"Tự giặt quần áo nhỏ, gấp chăn màn, dọn góc học tập.",
      r"Tự đặt báo thức, dậy đúng giờ và chuẩn bị đi học.",
      r"Vậy tự lập bắt đầu từ những việc nhỏ, vừa sức, làm thường xuyên."])]),
  ]),
 U(r"Bài 6. Tự nhận thức bản thân", [
   r"<b>Tự nhận thức bản thân</b> là biết nhìn nhận, đánh giá đúng về bản thân: điểm mạnh, điểm yếu, sở thích, giá trị, vị trí của mình.",
   r"<b>Ý nghĩa</b>: giúp tự tin, phát huy điểm mạnh, khắc phục điểm yếu, đặt mục tiêu phù hợp.",
   r"<b>Cách tự nhận thức</b>: tự quan sát, suy ngẫm về việc làm của mình; lắng nghe nhận xét của người khác; so sánh với chuẩn mực.",
  ], S(360, 110, two("Điểm mạnh", "phát huy", "Điểm yếu", "khắc phục")),
  [(r"Lập bảng tự đánh giá", r"Chia hai cột điểm mạnh – điểm yếu; với mỗi điểm yếu nêu một cách khắc phục cụ thể.",
    [(r"Mai giỏi vẽ nhưng nhút nhát, ngại phát biểu. Mai nên làm gì?", [
      r"Điểm mạnh: vẽ đẹp ⇒ tham gia câu lạc bộ vẽ, trang trí báo tường.",
      r"Điểm yếu: nhút nhát ⇒ tập phát biểu ở nhóm nhỏ trước, chuẩn bị bài kĩ.",
      r"Tự theo dõi tiến bộ mỗi tuần, nhờ bạn thân góp ý.",
      r"Vậy biết rõ bản thân giúp Mai phát huy tài năng và tự tin hơn."])]),
  ]),
 U(r"Bài 7. Ứng phó với tình huống nguy hiểm", [
   r"<b>Tình huống nguy hiểm</b> là sự việc bất ngờ xảy ra, có thể gây tổn hại về tính mạng, sức khoẻ, tài sản: từ tự nhiên (lũ lụt, sét đánh, động đất) hoặc từ con người (bắt cóc, cháy nổ, đuối nước, xâm hại).",
   r"<b>Cách ứng phó</b>: bình tĩnh; tìm nơi an toàn; gọi người lớn giúp đỡ; gọi số khẩn cấp: <b>113</b> (công an), <b>114</b> (cứu hoả, cứu nạn), <b>115</b> (cấp cứu), <b>111</b> (tổng đài bảo vệ trẻ em).",
   r"Phòng tránh: không đi một mình nơi vắng, không đi theo người lạ, không tắm ở nơi nước sâu, không nghịch điện, lửa.",
  ], S(360, 110, table(30, 20, [["113", "114", "115", "111"], ["Công an", "Cứu hoả", "Cấp cứu", "Bảo vệ trẻ em"]], [70, 70, 70, 110], rh=30), cap="Các số điện thoại khẩn cấp"),
  [(r"Chọn cách ứng phó và số khẩn cấp", r"Xác định loại nguy hiểm → giữ an toàn cho bản thân trước → gọi đúng số khẩn cấp.",
    [(r"Đang ở nhà một mình, em thấy khói bốc ra từ ổ điện. Em sẽ làm gì?", [
      r"Bình tĩnh, ngắt cầu dao điện nếu có thể làm an toàn; không dùng nước dập lửa điện.",
      r"Rời khỏi phòng, ra nơi thoáng, hô hoán hàng xóm giúp đỡ.",
      r"Gọi 114 báo cháy, nói rõ địa chỉ; gọi cho bố mẹ.",
      r"Vậy cần giữ bình tĩnh, đến nơi an toàn và gọi số 114."])]),
  ]),
 ]),
CH(r"Giáo dục kinh tế", [
  r"Tiết kiệm thời gian, tiền bạc, của cải.",
 ], [
 U(r"Bài 8. Tiết kiệm", [
   r"<b>Tiết kiệm</b> là sử dụng một cách hợp lí, đúng mức của cải vật chất, thời gian, sức lực của mình và của người khác.",
   r"<b>Biểu hiện</b>: tắt điện, nước khi không dùng; giữ gìn sách vở, đồ dùng; dùng thời gian hợp lí; chi tiêu có kế hoạch.",
   r"<b>Ý nghĩa</b>: giúp quý trọng thành quả lao động, ổn định cuộc sống, góp phần bảo vệ môi trường.",
   r"Trái với tiết kiệm: hoang phí, xa hoa; cũng không được keo kiệt, bủn xỉn.",
  ], S(360, 120, bars(60, 100, 240, 70, [50, 30, 20], ["Chi tiêu", "Tiết kiệm", "Dự phòng"], vmax=55, gap=30), T(180, 14, "Kế hoạch chia tiền tiêu vặt (%)", "t sm")),
  [(r"Lập kế hoạch tiết kiệm tiền", r"Xác định số tiền có mỗi tuần, mục tiêu cần mua; tính số tuần cần để dành; ghi chép chi tiêu.",
    [(r"Mỗi tuần em được 50 000 đồng tiêu vặt, để dành 20 000 đồng. Cần bao nhiêu tuần để mua cuốn sách 160 000 đồng?", [
      r"Số tiền để dành mỗi tuần: $20\,000$ đồng.",
      r"Số tuần cần: $160\,000 : 20\,000 = 8$ tuần.",
      r"Mỗi tuần còn $50\,000 - 20\,000 = 30\,000$ đồng để chi tiêu cần thiết.",
      r"Vậy sau 8 tuần em sẽ đủ tiền mua sách."])]),
  ]),
 ]),
CH(r"Giáo dục pháp luật", [
  r"Công dân nước Cộng hòa xã hội chủ nghĩa Việt Nam; quyền và nghĩa vụ cơ bản của công dân.",
  r"Quyền cơ bản của trẻ em và thực hiện quyền trẻ em.",
 ], [
 U(r"Bài 9. Công dân nước Cộng hòa xã hội chủ nghĩa Việt Nam", [
   r"<b>Công dân</b> là người dân của một nước. <b>Quốc tịch</b> là căn cứ xác định công dân của một nước.",
   r"Công dân nước CHXHCN Việt Nam là người có quốc tịch Việt Nam.",
   r"Trẻ em sinh ra có cha mẹ đều là công dân Việt Nam thì có quốc tịch Việt Nam; trẻ em sinh ra trên lãnh thổ Việt Nam mà không rõ cha mẹ là ai cũng có quốc tịch Việt Nam.",
   r"Người nước ngoài có thể được nhập quốc tịch Việt Nam theo quy định của pháp luật.",
  ], S(360, 110, boxes([("Quốc tịch", "Việt Nam"), ("Công dân", "nước CHXHCN VN"), ("Quyền và", "nghĩa vụ")], y=30)),
  [(r"Xác định công dân Việt Nam", r"Kiểm tra người đó có quốc tịch Việt Nam hay không (theo cha mẹ, nơi sinh, hoặc được nhập quốc tịch).",
    [(r"Bé An sinh ra ở Nhật Bản, có bố mẹ đều là công dân Việt Nam. An có phải công dân Việt Nam không?", [
      r"Căn cứ: trẻ có cha mẹ đều là công dân Việt Nam thì có quốc tịch Việt Nam, dù sinh ở đâu.",
      r"An có bố mẹ đều là công dân Việt Nam.",
      r"Vậy An là công dân nước CHXHCN Việt Nam."])]),
  ]),
 U(r"Bài 10. Quyền và nghĩa vụ cơ bản của công dân", [
   r"Quyền và nghĩa vụ cơ bản của công dân được quy định trong <b>Hiến pháp</b> năm 2013.",
   r"<b>Quyền</b>: bình đẳng trước pháp luật; được bảo hộ về tính mạng, sức khoẻ, danh dự; bất khả xâm phạm về chỗ ở; tự do ngôn luận; học tập; lao động…",
   r"<b>Nghĩa vụ</b>: trung thành với Tổ quốc, bảo vệ Tổ quốc; tuân theo Hiến pháp, pháp luật; nộp thuế; học tập (giáo dục tiểu học là bắt buộc)…",
   r"Quyền đi đôi với nghĩa vụ: công dân thực hiện quyền của mình nhưng không được xâm phạm lợi ích của người khác, của xã hội.",
  ], S(360, 110, two("Quyền", "được hưởng", "Nghĩa vụ", "phải thực hiện")),
  [(r"Phân biệt quyền và nghĩa vụ", r"Việc công dân được phép làm, được hưởng là quyền; việc công dân bắt buộc phải làm là nghĩa vụ.",
    [(r"Việc nào là quyền, việc nào là nghĩa vụ: (1) học tập; (2) nộp thuế; (3) tự do ngôn luận; (4) bảo vệ Tổ quốc?", [
      r"(1) Học tập vừa là quyền vừa là nghĩa vụ của công dân.",
      r"(2) Nộp thuế và (4) bảo vệ Tổ quốc là nghĩa vụ.",
      r"(3) Tự do ngôn luận là quyền.",
      r"Vậy quyền: (1), (3); nghĩa vụ: (1), (2), (4)."])]),
  ]),
 U(r"Bài 11. Quyền cơ bản của trẻ em", [
   r"<b>Trẻ em</b> là người dưới 16 tuổi (Luật Trẻ em 2016).",
   r"Bốn nhóm quyền cơ bản: <b>quyền được sống còn</b> (được sống, chăm sóc sức khoẻ); <b>quyền được bảo vệ</b> (khỏi bạo lực, bóc lột, xâm hại); <b>quyền được phát triển</b> (học tập, vui chơi, giải trí); <b>quyền được tham gia</b> (bày tỏ ý kiến về việc liên quan đến mình).",
   r"<b>Ý nghĩa</b>: là điều kiện để trẻ em phát triển đầy đủ về thể chất, trí tuệ, tinh thần.",
  ], S(360, 130, tree("Quyền trẻ em", [("Sống còn", "sống, sức khoẻ"), ("Bảo vệ", "chống xâm hại"), ("Phát triển", "học, chơi"), ("Tham gia", "bày tỏ ý kiến")], w=84)),
  [(r"Xếp quyền vào đúng nhóm", r"Sống, chăm sóc sức khoẻ ⇒ sống còn; chống bạo lực, xâm hại ⇒ bảo vệ; học tập, vui chơi ⇒ phát triển; nêu ý kiến ⇒ tham gia.",
    [(r"Các quyền sau thuộc nhóm nào: (1) được tiêm phòng; (2) được đi học; (3) được nêu ý kiến trong cuộc họp lớp; (4) không bị đánh đập?", [
      r"(1) Chăm sóc sức khoẻ ⇒ quyền được sống còn.",
      r"(2) Học tập ⇒ quyền được phát triển.",
      r"(3) Bày tỏ ý kiến ⇒ quyền được tham gia.",
      r"(4) Không bị bạo lực ⇒ quyền được bảo vệ.",
      r"Vậy mỗi quyền thuộc một nhóm khác nhau: sống còn, phát triển, tham gia, bảo vệ."])]),
  ]),
 U(r"Bài 12. Thực hiện quyền trẻ em", [
   r"<b>Gia đình</b>: nuôi dưỡng, chăm sóc, giáo dục, tôn trọng ý kiến của trẻ.",
   r"<b>Nhà trường</b>: giáo dục, bảo đảm môi trường an toàn, không bạo lực.",
   r"<b>Xã hội, Nhà nước</b>: ban hành luật, tạo điều kiện vui chơi, học tập, xử lí người vi phạm quyền trẻ em.",
   r"<b>Bổn phận của trẻ em</b>: kính trọng, lễ phép với ông bà, cha mẹ, thầy cô; chăm chỉ học tập; tuân thủ pháp luật. Khi bị xâm phạm quyền, gọi <b>111</b> hoặc báo người tin cậy.",
  ], S(360, 120, steps3(("Gia đình", "chăm sóc"), ("Nhà trường", "giáo dục"), ("Xã hội", "bảo vệ")), cap="Trách nhiệm thực hiện quyền trẻ em"),
  [(TH, TH_M,
    [(r"Bố mẹ Hoa bắt Hoa nghỉ học ở nhà để bán hàng phụ giúp gia đình. Em có nhận xét gì? Hoa nên làm gì?", [
      r"Vấn đề: Hoa bị buộc thôi học khi đang ở tuổi đến trường.",
      r"Đánh giá: việc làm của bố mẹ Hoa vi phạm quyền được học tập (quyền được phát triển) của trẻ em.",
      r"Hoa nên nói chuyện với bố mẹ về mong muốn đi học; nhờ thầy cô, chính quyền địa phương giúp đỡ; có thể gọi 111.",
      r"Vậy Hoa cần được tiếp tục đi học; gia đình phải bảo đảm quyền học tập của con."])]),
  ]),
 ]),
]

G = {"6": G6}
