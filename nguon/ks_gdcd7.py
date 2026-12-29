# Sổ tay Giáo dục công dân 7 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes, tree
from ks_anh6 import two
SUBJ = "Giáo dục công dân"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def steps3(a, b, c):
    return boxes([a, b, c], y=30)

def cycle4(items, cx=180, cy=95, rx=120, ry=62, w=104, h=40):
    """Bốn hộp đặt quanh một vòng (trên, phải, dưới, trái) nối bằng mũi tên theo chiều kim đồng hồ."""
    pos = [(cx, cy - ry), (cx + rx, cy), (cx, cy + ry), (cx - rx, cy)]
    out = ""
    for i, ((x, y), (a, b)) in enumerate(zip(pos, items)):
        out += R(x - w / 2, y - h / 2, w, h, "s f1" if i % 2 == 0 else "s f2", 8) + T(x, y - 3, a, "t b") + T(x, y + 13, b, "t sm")
    out += Ar(cx + w / 2 + 4, cy - ry, cx + rx - 8, cy - h / 2 - 3) + Ar(cx + rx - 8, cy + h / 2 + 3, cx + w / 2 + 4, cy + ry)
    out += Ar(cx - w / 2 - 4, cy + ry, cx - rx + 8, cy + h / 2 + 3) + Ar(cx - rx + 8, cy - h / 2 - 3, cx - w / 2 - 4, cy - ry)
    return out

def scale(left, right, verdict):
    """Cán cân so sánh hai vế (nên / không nên)."""
    return (L(180, 30, 180, 120, "s") + L(80, 40, 280, 40, "s") + P([(160, 120), (200, 120), (180, 104)], "s f2")
            + L(80, 40, 60, 70, "s thin") + L(80, 40, 100, 70, "s thin") + L(280, 40, 260, 70, "s thin") + L(280, 40, 300, 70, "s thin")
            + R(20, 70, 120, 44, "s f1", 8) + T(80, 88, left[0], "t b") + T(80, 105, left[1], "t sm")
            + R(220, 70, 120, 44, "s", 8) + T(280, 88, right[0], "t b") + T(280, 105, right[1], "t sm")
            + T(180, 20, verdict, "t sm a"))

TH = r"Xử lí tình huống"
TH_M = r"Bước 1: xác định nhân vật đang gặp vấn đề gì. Bước 2: đánh giá việc làm, suy nghĩ đó đúng hay sai, vì sao. Bước 3: đề xuất cách ứng xử phù hợp, cụ thể."

G7 = [
CH(r"Giáo dục đạo đức", [
  r"Tự hào về truyền thống quê hương; quan tâm, cảm thông và chia sẻ.",
  r"Học tập tự giác, tích cực; giữ chữ tín; bảo tồn di sản văn hoá.",
 ], [
 U(r"Bài 1. Tự hào về truyền thống quê hương", [
   r"<b>Truyền thống quê hương</b> là những giá trị tốt đẹp được hình thành, lưu giữ và truyền từ thế hệ này sang thế hệ khác ở một địa phương: yêu nước, đoàn kết, cần cù lao động, hiếu học, tôn sư trọng đạo, nghề thủ công truyền thống, lễ hội, phong tục đẹp…",
   r"<b>Biểu hiện</b>: quê hương có nhiều làng nghề (gốm Bát Tràng, lụa Vạn Phúc, nón Huế…), có nhiều người đỗ đạt (làng khoa bảng), có truyền thống chống giặc ngoại xâm, có lễ hội và làn điệu dân ca riêng (quan họ Bắc Ninh, ví giặm Nghệ Tĩnh…).",
   r"<b>Ý nghĩa</b>: truyền thống quê hương là tài sản quý giá, giúp mỗi người có thêm sức mạnh, kinh nghiệm, bản lĩnh; góp phần tạo nên bản sắc văn hoá dân tộc.",
   r"<b>Giữ gìn, phát huy</b>: tìm hiểu lịch sử, truyền thống quê hương; tích cực học tập, rèn luyện; tham gia các hoạt động văn hoá, giữ gìn cảnh quan; giới thiệu quê hương với bạn bè.",
   r"<b>Lưu ý</b>: phê phán việc chê bai, coi thường quê hương; nhưng cũng cần loại bỏ những hủ tục lạc hậu (ma chay linh đình, mê tín) — chỉ giữ gìn cái tốt đẹp.",
  ], S(360, 120, tree("Truyền thống", [("Yêu nước", "chống ngoại xâm"), ("Hiếu học", "làng khoa bảng"), ("Lao động", "làng nghề")]), cap="Một số truyền thống tốt đẹp của quê hương"),
  [(r"Nhận biết việc làm phát huy truyền thống quê hương", r"Việc làm giúp gìn giữ, lan toả giá trị tốt đẹp của địa phương là phát huy truyền thống; việc làm chê bai, phá hoại hoặc duy trì hủ tục là trái ngược.",
    [(r"Việc nào thể hiện tự hào về truyền thống quê hương: (1) tham gia đội văn nghệ hát dân ca của xã; (2) xấu hổ vì quê mình nghèo; (3) giới thiệu làng nghề với du khách; (4) vẽ bậy lên tường đình làng?", [
      r"(1) Giữ gìn làn điệu dân ca ⇒ phát huy truyền thống.",
      r"(2) Xấu hổ về quê hương ⇒ thiếu tự hào.",
      r"(3) Lan toả nghề truyền thống ⇒ phát huy truyền thống.",
      r"(4) Làm hỏng di tích của làng ⇒ hành vi sai trái.",
      r"Vậy việc (1) và (3) thể hiện lòng tự hào về truyền thống quê hương."])]),
   (TH, TH_M,
    [(r"Quê Minh có lễ hội đua thuyền truyền thống. Minh cho rằng lễ hội \"cũ kĩ, không hợp thời\" nên không tham gia. Em có đồng tình không?", [
      r"Vấn đề: Minh coi thường lễ hội truyền thống của quê hương.",
      r"Đánh giá: suy nghĩ chưa đúng; đua thuyền là nét đẹp văn hoá, thể hiện tinh thần đoàn kết, thượng võ của người dân.",
      r"Lời khuyên: Minh nên tìm hiểu ý nghĩa lễ hội, tham gia cổ vũ hoặc làm tình nguyện viên, chụp ảnh giới thiệu lễ hội.",
      r"Vậy em không đồng tình với Minh; cần trân trọng và góp phần giữ gìn lễ hội truyền thống."])]),
  ]),
 U(r"Bài 2. Quan tâm, cảm thông và chia sẻ", [
   r"<b>Quan tâm</b> là để ý, chú ý đến người khác; <b>cảm thông</b> là hiểu và đồng cảm với hoàn cảnh, cảm xúc của người khác; <b>chia sẻ</b> là cùng người khác san sẻ niềm vui, nỗi buồn, khó khăn.",
   r"<b>Biểu hiện</b>: hỏi han, động viên khi bạn buồn; giúp đỡ người gặp hoạn nạn; lắng nghe, không phán xét; tham gia quyên góp, ủng hộ đồng bào vùng thiên tai.",
   r"<b>Ý nghĩa</b>: giúp con người gắn bó, yêu thương nhau; người được giúp vượt qua khó khăn; người biết chia sẻ được mọi người quý mến, cuộc sống trở nên tốt đẹp hơn.",
   r"<b>Cách rèn luyện</b>: bắt đầu từ việc nhỏ với người thân, bạn bè; đặt mình vào vị trí người khác; giúp đỡ trong khả năng, đúng cách.",
   r"Trái với quan tâm, cảm thông, chia sẻ là <b>thờ ơ, vô cảm, ích kỉ</b>, chỉ biết đến bản thân; cần phê phán những biểu hiện này.",
  ], S(360, 110, steps3(("Quan tâm", "để ý, hỏi han"), ("Cảm thông", "hiểu, đồng cảm"), ("Chia sẻ", "giúp đỡ, san sẻ")), cap="Ba mức độ của lòng nhân ái"),
  [(r"Nhận biết biểu hiện quan tâm, cảm thông, chia sẻ", r"Xét hành động có xuất phát từ việc hiểu và muốn giúp người khác (không vụ lợi) hay không.",
    [(r"Bạn Hà bị ốm nghỉ học một tuần. Hành động nào sau đây thể hiện sự quan tâm, chia sẻ: (1) chép bài giúp Hà; (2) nói \"ốm là việc của bạn ấy\"; (3) đến thăm, giảng lại bài khó?", [
      r"(1) Chép bài giúp Hà theo kịp chương trình ⇒ chia sẻ.",
      r"(2) Thái độ dửng dưng ⇒ thờ ơ, vô cảm.",
      r"(3) Thăm hỏi và giúp học ⇒ quan tâm, chia sẻ.",
      r"Vậy hành động (1) và (3) thể hiện sự quan tâm, cảm thông và chia sẻ."])]),
   (TH, TH_M,
    [(r"Lớp quyên góp ủng hộ bạn có nhà bị lũ cuốn trôi. Tuấn nói: \"Nhà mình cũng không giàu, việc gì phải góp\". Em sẽ nói gì với Tuấn?", [
      r"Vấn đề: Tuấn chưa sẵn lòng chia sẻ với bạn gặp hoạn nạn.",
      r"Đánh giá: chia sẻ không đòi hỏi nhiều tiền; điều quan trọng là tấm lòng.",
      r"Đề xuất: Tuấn có thể góp sách vở, quần áo cũ còn tốt, hoặc viết thư động viên bạn.",
      r"Vậy em khuyên Tuấn chia sẻ trong khả năng của mình, vì \"một miếng khi đói bằng một gói khi no\"."])]),
  ]),
 U(r"Bài 3. Học tập tự giác, tích cực", [
   r"<b>Học tập tự giác</b> là chủ động học mà không cần ai nhắc nhở, giám sát. <b>Học tập tích cực</b> là học với tinh thần hăng say, chủ động tìm tòi, sáng tạo, biết vận dụng kiến thức.",
   r"<b>Biểu hiện</b>: có kế hoạch học tập; tự giác làm bài, chuẩn bị bài trước khi đến lớp; tích cực phát biểu, hỏi khi chưa hiểu; tự tìm thêm tài liệu; không quay cóp, chép bài bạn.",
   r"<b>Ý nghĩa</b>: giúp học tốt, tiến bộ nhanh, rèn tính kỉ luật, tự lập; được thầy cô, bạn bè tin yêu; là nền tảng để thành công sau này.",
   r"<b>Cách rèn luyện</b>: xác định mục tiêu học tập; lập thời gian biểu hợp lí, cân đối học – nghỉ; vượt khó, không ngại hỏi; tự đánh giá kết quả để điều chỉnh.",
   r"Trái với tự giác, tích cực: lười học, học đối phó, học vẹt, ỷ lại, gian lận trong kiểm tra.",
  ], S(360, 140, table(20, 20, [["Thời gian", "Việc học", "Ghi chú"], ["19h00 – 19h45", "Làm bài Toán", "tự giác"], ["19h45 – 20h00", "Nghỉ ngơi", "thư giãn"], ["20h00 – 20h45", "Đọc bài mới", "ghi câu hỏi"], ["20h45 – 21h00", "Tự kiểm tra", "điều chỉnh"]], [110, 120, 90], rh=22), cap="Ví dụ thời gian biểu tự học buổi tối"),
  [(r"Lập kế hoạch học tập tự giác", r"Xác định mục tiêu → chia nhỏ việc theo ngày, theo giờ → xen kẽ nghỉ ngơi → cuối tuần tự đánh giá và điều chỉnh.",
    [(r"Lan thường để đến sát giờ kiểm tra mới học nên kết quả không cao. Em hãy giúp Lan lập kế hoạch học tập.", [
      r"Mục tiêu: nâng điểm các môn, học đều thay vì học dồn.",
      r"Mỗi tối học 2 tiết theo thời khoá biểu ngày hôm sau, mỗi tiết 45 phút, nghỉ 10–15 phút giữa hai tiết.",
      r"Ghi lại câu hỏi chưa hiểu để hỏi thầy cô, bạn bè; cuối tuần ôn lại toàn bộ.",
      r"Vậy Lan cần học đều đặn theo kế hoạch, chủ động ôn tập thay vì học dồn đối phó."])]),
   (r"Phân biệt học tập tự giác, tích cực với học đối phó", r"Tự giác, tích cực: chủ động, hiểu bài, vận dụng. Đối phó: học vì bị ép, học thuộc lòng máy móc, chép lời giải.",
    [(r"Hai bạn cùng đạt điểm 8: Bình tự làm bài; Cường chép lời giải trên mạng rồi nộp. Nhận xét cách học của hai bạn.", [
      r"Bình tự làm, hiểu bài ⇒ học tập tự giác, tích cực; điểm 8 phản ánh đúng năng lực.",
      r"Cường chép lời giải ⇒ học đối phó, thiếu trung thực; kiến thức bị hổng.",
      r"Về lâu dài Cường sẽ không theo kịp khi kiểm tra trên lớp.",
      r"Vậy cách học của Bình đáng học tập; Cường cần thay đổi, tự làm bài và hỏi khi chưa hiểu."])]),
  ]),
 U(r"Bài 4. Giữ chữ tín", [
   r"<b>Chữ tín</b> là sự tin tưởng giữa người với người. <b>Giữ chữ tín</b> là coi trọng lòng tin của mọi người đối với mình, biết trọng lời hứa và tin tưởng nhau.",
   r"<b>Biểu hiện</b>: giữ đúng lời hứa, đúng hẹn; làm việc có trách nhiệm, đến nơi đến chốn; trong kinh doanh làm ăn trung thực, đúng chất lượng đã cam kết; không gian dối.",
   r"<b>Ý nghĩa</b>: giúp được mọi người tin cậy, tôn trọng, hợp tác; làm cho quan hệ xã hội tốt đẹp. Người không giữ chữ tín sẽ mất lòng tin — \"một lần bất tín, vạn lần bất tin\".",
   r"<b>Lưu ý</b>: giữ chữ tín không có nghĩa là giữ lời hứa trong mọi trường hợp; không được hứa hoặc thực hiện lời hứa làm điều sai trái (ví dụ hứa giấu lỗi vi phạm của bạn, hứa cho bạn chép bài).",
   r"Nếu vì lí do chính đáng mà không thể giữ lời, cần báo trước, xin lỗi và tìm cách khắc phục.",
  ], S(360, 130, scale(("Giữ lời hứa", "được tin cậy"), ("Thất hứa", "mất lòng tin"), "Một lần bất tín, vạn lần bất tin"), cap="Chữ tín là cơ sở của lòng tin"),
  [(r"Nhận biết hành vi giữ chữ tín", r"Kiểm tra hai điều: lời hứa, cam kết có đúng đắn không; người đó có thực hiện đúng cam kết không.",
    [(r"Hành vi nào là giữ chữ tín: (1) hẹn bạn 7 giờ, đến đúng giờ; (2) cửa hàng bán hàng giả nhưng quảng cáo là hàng thật; (3) hứa giữ bí mật việc bạn quay cóp và giữ đúng lời hứa?", [
      r"(1) Đúng hẹn ⇒ giữ chữ tín.",
      r"(2) Gian dối với khách hàng ⇒ không giữ chữ tín, còn vi phạm pháp luật.",
      r"(3) Lời hứa che giấu việc sai ⇒ không phải giữ chữ tín đúng nghĩa.",
      r"Vậy chỉ hành vi (1) là giữ chữ tín."])]),
   (TH, TH_M,
    [(r"Nam hứa cùng nhóm làm bài thuyết trình vào chiều Chủ nhật, nhưng đúng hôm đó mẹ Nam bị ốm phải ở nhà chăm. Nam nên làm gì?", [
      r"Vấn đề: Nam có lí do chính đáng nên không thể giữ lời hẹn.",
      r"Đánh giá: nếu im lặng không báo, Nam sẽ làm nhóm chờ đợi và mất lòng tin.",
      r"Cách làm: báo ngay cho nhóm, xin lỗi, nhận làm phần việc của mình ở nhà và gửi lại đúng hạn.",
      r"Vậy Nam nên báo trước và bù lại phần việc — đó vẫn là cách giữ chữ tín."])]),
  ]),
 U(r"Bài 5. Bảo tồn di sản văn hoá", [
   r"<b>Di sản văn hoá</b> là sản phẩm tinh thần, vật chất có giá trị lịch sử, văn hoá, khoa học, được lưu truyền từ thế hệ này sang thế hệ khác. Gồm hai loại: <b>di sản văn hoá vật thể</b> và <b>di sản văn hoá phi vật thể</b>.",
   r"<b>Vật thể</b>: di tích lịch sử – văn hoá (Hoàng thành Thăng Long, Phố cổ Hội An, Quần thể di tích Cố đô Huế), danh lam thắng cảnh (Vịnh Hạ Long), di vật, cổ vật, bảo vật quốc gia (trống đồng Ngọc Lũ…).",
   r"<b>Phi vật thể</b>: tiếng nói, chữ viết, lễ hội, nghệ thuật trình diễn, tri thức dân gian… Ví dụ: Nhã nhạc cung đình Huế, Không gian văn hoá Cồng chiêng Tây Nguyên, Dân ca Quan họ, Ca trù, Đờn ca tài tử Nam Bộ.",
   r"<b>Ý nghĩa</b>: thể hiện lịch sử, truyền thống, bản sắc dân tộc; là tài sản vô giá, phục vụ nghiên cứu, giáo dục, phát triển du lịch, kinh tế.",
   r"<b>Pháp luật</b> (Luật Di sản văn hoá) nghiêm cấm: chiếm đoạt, làm sai lệch di sản; huỷ hoại, lấn chiếm di tích; mua bán, đưa trái phép di vật, cổ vật ra nước ngoài. Học sinh cần: giữ gìn cảnh quan, không viết vẽ bậy; tìm hiểu, giới thiệu di sản; tố giác hành vi phá hoại.",
  ], S(380, 130, R(10, 10, 360, 32, "s f1", 8), T(190, 31, "Di sản văn hoá", "t b"),
       L(100, 42, 100, 58, "s"), L(280, 42, 280, 58, "s"),
       R(15, 58, 170, 64, "s f2", 8), T(100, 78, "Vật thể", "t b"), T(100, 96, "di tích, danh thắng,", "t sm"), T(100, 112, "cổ vật, bảo vật", "t sm"),
       R(195, 58, 170, 64, "s", 8), T(280, 78, "Phi vật thể", "t b"), T(280, 96, "lễ hội, dân ca,", "t sm"), T(280, 112, "nghệ thuật, tri thức", "t sm"),
       cap="Hai loại di sản văn hoá"),
  [(r"Phân loại di sản văn hoá", r"Có hình thái vật chất (sờ, thấy được: công trình, hiện vật, cảnh quan) ⇒ vật thể; tồn tại qua trí nhớ, trình diễn, truyền khẩu ⇒ phi vật thể.",
    [(r"Xếp các di sản sau vào hai loại: (1) Văn Miếu – Quốc Tử Giám; (2) Hát xoan Phú Thọ; (3) Vịnh Hạ Long; (4) Nghệ thuật Bài chòi.", [
      r"(1) Công trình kiến trúc ⇒ di sản vật thể (di tích lịch sử – văn hoá).",
      r"(2) Loại hình dân ca, trình diễn ⇒ phi vật thể.",
      r"(3) Cảnh quan thiên nhiên ⇒ vật thể (danh lam thắng cảnh).",
      r"(4) Nghệ thuật trình diễn dân gian miền Trung ⇒ phi vật thể.",
      r"Vậy vật thể: (1), (3); phi vật thể: (2), (4)."])]),
   (TH, TH_M,
    [(r"Khi tham quan một ngôi chùa cổ, em thấy một nhóm bạn khắc tên lên cột gỗ để \"lưu niệm\". Em sẽ làm gì?", [
      r"Vấn đề: nhóm bạn đang làm hư hại di tích.",
      r"Đánh giá: hành vi này vi phạm quy định bảo vệ di sản, làm mất giá trị của di tích.",
      r"Cách làm: nhẹ nhàng nhắc các bạn dừng lại, giải thích tác hại; nếu không nghe thì báo ban quản lí di tích.",
      r"Vậy em cần ngăn chặn và báo người có trách nhiệm để bảo vệ di tích."])]),
  ]),
 ]),
CH(r"Giáo dục kĩ năng sống", [
  r"Ứng phó với tâm lí căng thẳng.",
  r"Phòng, chống bạo lực học đường.",
 ], [
 U(r"Bài 6. Ứng phó với tâm lí căng thẳng", [
   r"<b>Căng thẳng</b> (stress) là trạng thái mệt mỏi, lo lắng, áp lực khi con người phải đối mặt với những tình huống vượt quá khả năng chịu đựng hoặc thích ứng của bản thân.",
   r"<b>Biểu hiện</b>: về <i>cơ thể</i> — đau đầu, tim đập nhanh, khó ngủ, chán ăn hoặc ăn nhiều; về <i>tâm lí</i> — lo âu, buồn chán, dễ cáu gắt, khó tập trung; về <i>hành vi</i> — thu mình, ngại giao tiếp.",
   r"<b>Nguyên nhân</b>: <i>khách quan</i> — áp lực học tập, thi cử, mâu thuẫn gia đình, bạn bè, bị bắt nạt, thay đổi môi trường; <i>chủ quan</i> — tự đặt mục tiêu quá cao, suy nghĩ tiêu cực, thiếu kĩ năng, sức khoẻ yếu.",
   r"<b>Cách ứng phó</b>: hít thở sâu, thư giãn; nghĩ tích cực; tập thể dục, nghe nhạc, ngủ đủ giấc; sắp xếp thời gian hợp lí; chia sẻ với người tin cậy (bố mẹ, thầy cô, bạn thân, chuyên gia tâm lí).",
   r"<b>Lưu ý</b>: căng thẳng kéo dài ảnh hưởng tới sức khoẻ thể chất và tinh thần; không nên giải toả bằng cách tiêu cực như bỏ ăn, chơi game thâu đêm, tự làm đau bản thân.",
  ], S(360, 190, cycle4([("Nhận biết", "dấu hiệu"), ("Nguyên nhân", "do đâu?"), ("Ứng phó", "thư giãn, chia sẻ"), ("Đánh giá", "đã ổn chưa?")]), cap="Các bước ứng phó với căng thẳng"),
  [(r"Nhận biết nguyên nhân gây căng thẳng", r"Nguyên nhân từ bên ngoài (môi trường, người khác) là khách quan; từ chính suy nghĩ, thói quen, sức khoẻ của bản thân là chủ quan.",
    [(r"Xác định nguyên nhân khách quan, chủ quan: (1) bố mẹ thường xuyên cãi nhau; (2) luôn muốn mình phải đứng nhất lớp; (3) bị bạn chế giễu ngoại hình; (4) thức khuya, ngủ ít.", [
      r"(1) Mâu thuẫn trong gia đình ⇒ khách quan.",
      r"(2) Tự đặt kì vọng quá cao ⇒ chủ quan.",
      r"(3) Do người khác gây ra ⇒ khách quan.",
      r"(4) Thói quen sinh hoạt của bản thân ⇒ chủ quan.",
      r"Vậy khách quan: (1), (3); chủ quan: (2), (4)."])]),
   (TH, TH_M,
    [(r"Sắp thi học kì, Hoa lo lắng đến mất ngủ, hay khóc và không muốn ăn. Em hãy gợi ý cho Hoa cách ứng phó.", [
      r"Nhận biết: Hoa đang căng thẳng (mất ngủ, chán ăn, hay khóc).",
      r"Nguyên nhân: áp lực thi cử, có thể do sợ không đạt kết quả như mong muốn.",
      r"Cách ứng phó: chia nhỏ nội dung ôn tập, học xen kẽ nghỉ ngơi; tập hít thở sâu, đi bộ; ngủ đủ 8 tiếng; tâm sự với bố mẹ, cô chủ nhiệm.",
      r"Vậy Hoa cần nhận ra mình đang căng thẳng và chủ động áp dụng cách giải toả tích cực, tìm người tin cậy để chia sẻ."])]),
  ]),
 U(r"Bài 7. Phòng, chống bạo lực học đường", [
   r"<b>Bạo lực học đường</b> là hành vi hành hạ, ngược đãi, đánh đập; xâm hại thân thể, sức khoẻ; lăng mạ, xúc phạm danh dự, nhân phẩm; cô lập, xua đuổi và các hành vi cố ý khác gây tổn hại về thể chất, tinh thần của người học xảy ra trong cơ sở giáo dục hoặc lớp độc lập (Nghị định 80/2017/NĐ-CP).",
   r"<b>Hình thức</b>: bạo lực thể chất (đánh, đấm, xô đẩy), bạo lực tinh thần (chửi bới, đe doạ, cô lập), xâm hại tình dục, <b>bạo lực trên mạng</b> (bôi nhọ, tung ảnh, bình luận xúc phạm).",
   r"<b>Nguyên nhân</b>: đặc điểm tâm lí lứa tuổi, thiếu kĩ năng kiểm soát cảm xúc; ảnh hưởng phim ảnh, trò chơi bạo lực; thiếu quan tâm của gia đình; giáo dục kĩ năng sống chưa đầy đủ.",
   r"<b>Tác hại</b>: tổn thương cơ thể, tâm lí (sợ hãi, trầm cảm), giảm kết quả học tập; người gây bạo lực có thể bị kỉ luật, xử phạt hành chính hoặc truy cứu trách nhiệm hình sự; môi trường giáo dục không an toàn.",
   r"<b>Cách ứng phó</b>: bình tĩnh, tìm cách thoát khỏi nơi nguy hiểm; không đánh trả gây hậu quả lớn hơn; báo ngay cho thầy cô, bố mẹ; lưu giữ bằng chứng (tin nhắn, ảnh chụp); gọi <b>111</b> (Tổng đài quốc gia bảo vệ trẻ em) hoặc <b>113</b> khi khẩn cấp.",
  ], S(360, 120, tree("Bạo lực học đường", [("Thể chất", "đánh, xô đẩy"), ("Tinh thần", "lăng mạ, cô lập"), ("Tình dục", "xâm hại"), ("Trên mạng", "bôi nhọ")], w=84), cap="Các hình thức bạo lực học đường"),
  [(r"Nhận biết hành vi bạo lực học đường", r"Hành vi cố ý gây tổn hại về thể chất hoặc tinh thần cho người học (kể cả trên mạng) là bạo lực học đường.",
    [(r"Hành vi nào là bạo lực học đường: (1) cả nhóm rủ nhau không chơi với một bạn và nói xấu bạn; (2) tranh luận lịch sự về bài toán; (3) đăng ảnh chế giễu bạn lên mạng xã hội; (4) xô ngã bạn vì bạn không cho chép bài?", [
      r"(1) Cô lập, nói xấu ⇒ bạo lực tinh thần.",
      r"(2) Trao đổi lịch sự ⇒ không phải bạo lực.",
      r"(3) Bôi nhọ trên mạng ⇒ bạo lực trên mạng.",
      r"(4) Xô ngã ⇒ bạo lực thể chất.",
      r"Vậy (1), (3), (4) là bạo lực học đường."])]),
   (TH, TH_M,
    [(r"Trên đường đi học về, Long bị mấy bạn lớp trên chặn đường đòi tiền và doạ đánh nếu kể với ai. Long nên làm gì?", [
      r"Vấn đề: Long đang bị đe doạ, ép đưa tiền — một dạng bạo lực học đường.",
      r"Lúc đó: giữ bình tĩnh, không chống trả liều lĩnh; tìm cách đến chỗ đông người, kêu cứu.",
      r"Sau đó: kể ngay với bố mẹ, thầy cô; không im lặng vì sợ bị trả thù; thay đổi đường đi hoặc đi cùng bạn.",
      r"Vậy Long cần đảm bảo an toàn trước, rồi báo cho người lớn tin cậy để được bảo vệ."])]),
  ]),
 ]),
CH(r"Giáo dục kinh tế", [
  r"Quản lí tiền: ý nghĩa, nguyên tắc và cách quản lí tiền hiệu quả.",
 ], [
 U(r"Bài 8. Quản lí tiền", [
   r"<b>Quản lí tiền</b> là biết cách sử dụng tiền hợp lí, có kế hoạch, để đáp ứng nhu cầu hiện tại và tích luỹ cho tương lai.",
   r"<b>Ý nghĩa</b>: giúp chủ động trong chi tiêu, tránh lãng phí, nợ nần; có tiền dự phòng khi cần; hình thành thói quen tiết kiệm và trách nhiệm với tiền bạc.",
   r"<b>Nguyên tắc</b>: chi tiêu hợp lí (phân biệt <i>nhu cầu cần thiết</i> với <i>mong muốn</i>); tiết kiệm thường xuyên; tăng thu nhập (với học sinh: làm việc nhà, bán đồ cũ, phế liệu…phù hợp lứa tuổi).",
   r"<b>Cách quản lí</b>: ghi chép thu – chi; lập kế hoạch chi tiêu, chia tiền thành các phần (ví dụ chi tiêu cần thiết, tiết kiệm, chia sẻ/dự phòng); đặt mục tiêu tiết kiệm cụ thể; so sánh giá trước khi mua.",
   r"<b>Lưu ý</b>: tiết kiệm không phải là keo kiệt, bủn xỉn; tránh chạy theo mốt, đua đòi, mua theo cảm hứng.",
  ], S(360, 150, bars(50, 120, 260, 85, [50, 30, 20], ["Chi tiêu cần thiết", "Tiết kiệm", "Chia sẻ, dự phòng"], vmax=55, gap=25), T(180, 16, "Một cách chia tiền tiêu vặt (%)", "t sm"), cap="Chia tiền thành các phần theo kế hoạch"),
  [(r"Phân biệt nhu cầu và mong muốn", r"Nhu cầu: thứ cần thiết cho học tập, sinh hoạt (thiếu sẽ ảnh hưởng). Mong muốn: thứ thích có nhưng không thiết yếu. Ưu tiên nhu cầu trước.",
    [(r"Em có 100 000 đồng, cần chọn mua: (1) vở và bút cho tuần tới (35 000 đồng); (2) móc khoá hình nhân vật hoạt hình (40 000 đồng); (3) thẻ nạp game (50 000 đồng). Em nên chi thế nào?", [
      r"(1) Đồ dùng học tập ⇒ nhu cầu, cần mua trước: còn $100\,000 - 35\,000 = 65\,000$ đồng.",
      r"(2) và (3) là mong muốn, không thiết yếu.",
      r"Nên để dành phần lớn số tiền còn lại; nếu thật sự thích có thể chọn một món sau khi cân nhắc.",
      r"Vậy ưu tiên mua vở, bút và tiết kiệm số tiền còn lại (65 000 đồng)."])]),
   (r"Lập kế hoạch tiết kiệm", r"Xác định số tiền cần ($M$) và số tiền để dành được mỗi tuần ($a$) ⇒ số tuần cần: $n = M : a$ (làm tròn lên).",
    [(r"Mỗi tuần Mai được 60 000 đồng, chia theo tỉ lệ 50% chi tiêu, 30% tiết kiệm, 20% chia sẻ. Mai muốn mua bộ sách giá 180 000 đồng. Sau bao nhiêu tuần thì đủ tiền?", [
      r"Tiền tiết kiệm mỗi tuần: $60\,000 \times 30\% = 18\,000$ đồng.",
      r"Số tuần cần: $180\,000 : 18\,000 = 10$ tuần.",
      r"Mỗi tuần Mai còn $30\,000$ đồng chi tiêu và $12\,000$ đồng để chia sẻ, dự phòng.",
      r"Vậy sau 10 tuần Mai sẽ để dành đủ tiền mua bộ sách."])]),
  ]),
 ]),
CH(r"Giáo dục pháp luật", [
  r"Phòng, chống tệ nạn xã hội.",
  r"Quyền và nghĩa vụ của công dân trong gia đình.",
 ], [
 U(r"Bài 9. Phòng, chống tệ nạn xã hội", [
   r"<b>Tệ nạn xã hội</b> là hiện tượng xã hội bao gồm những hành vi sai lệch chuẩn mực xã hội, vi phạm đạo đức và pháp luật, gây hậu quả xấu về mọi mặt đối với đời sống xã hội. Các tệ nạn nguy hiểm nhất: <b>ma tuý, cờ bạc, mại dâm</b>; ngoài ra còn mê tín dị đoan, trộm cắp, cá độ…",
   r"<b>Nguyên nhân</b>: <i>chủ quan</i> — thiếu hiểu biết, tò mò, thích thể hiện, lười lao động, ham chơi, bị bạn xấu rủ rê; <i>khách quan</i> — gia đình thiếu quan tâm, kinh tế khó khăn, ảnh hưởng tiêu cực từ môi trường, kẻ xấu lôi kéo.",
   r"<b>Tác hại</b>: huỷ hoại sức khoẻ, tinh thần, nhân cách; tan vỡ hạnh phúc gia đình; dẫn tới phạm tội; lây nhiễm HIV/AIDS; gây mất trật tự an toàn xã hội, cản trở phát triển kinh tế.",
   r"<b>Pháp luật</b>: Bộ luật Hình sự, Luật Phòng, chống ma tuý (2021)… nghiêm cấm trồng cây có chứa chất ma tuý, sản xuất, tàng trữ, vận chuyển, mua bán, sử dụng trái phép chất ma tuý; nghiêm cấm đánh bạc, tổ chức đánh bạc, mại dâm; nghiêm cấm lôi kéo, dụ dỗ trẻ em tham gia tệ nạn xã hội.",
   r"<b>Học sinh cần</b>: sống giản dị, lành mạnh; tránh xa và kiên quyết <b>nói không</b> với tệ nạn; không nhận đồ, thức uống lạ từ người không quen; báo cho người lớn, cơ quan chức năng khi phát hiện tệ nạn.",
  ], S(390, 120, table(15, 18, [["Tệ nạn", "Ví dụ hành vi", "Tác hại chính"], ["Ma tuý", "hút, tàng trữ, mua bán", "nghiện, hại sức khoẻ"], ["Cờ bạc", "đánh bài ăn tiền, cá độ", "nợ nần, phạm tội"], ["Mại dâm", "mua bán dâm", "lây bệnh, suy đồi"]], [70, 150, 150], rh=24), cap="Ba tệ nạn xã hội nguy hiểm nhất"),
  [(r"Nhận biết hành vi vi phạm pháp luật về tệ nạn xã hội", r"Đối chiếu hành vi với các điều nghiêm cấm: ma tuý (sử dụng, tàng trữ, mua bán, rủ rê), cờ bạc (chơi ăn tiền, cá độ), mại dâm.",
    [(r"Trường hợp nào vi phạm pháp luật: (1) A rủ bạn chơi bài ăn tiền sau giờ học; (2) B nhận giữ hộ một gói bột trắng cho người lạ để lấy tiền công; (3) C tham gia tuyên truyền phòng chống ma tuý ở trường.", [
      r"(1) Chơi bài ăn tiền là đánh bạc ⇒ vi phạm pháp luật.",
      r"(2) Giữ hộ gói hàng nghi là ma tuý có thể phạm tội tàng trữ, vận chuyển trái phép chất ma tuý ⇒ rất nguy hiểm, vi phạm pháp luật.",
      r"(3) Tuyên truyền phòng chống tệ nạn ⇒ việc làm tốt, đáng khuyến khích.",
      r"Vậy trường hợp (1) và (2) vi phạm pháp luật."])]),
   (TH, TH_M,
    [(r"Trong buổi sinh nhật, một anh lớn tuổi mời Huy dùng thử một loại \"kẹo lạ\" và nói \"chỉ thử một lần, không sao đâu\". Huy nên làm gì?", [
      r"Vấn đề: Huy đang bị dụ dỗ dùng thứ có thể chứa chất ma tuý.",
      r"Đánh giá: \"thử một lần\" có thể dẫn đến nghiện; ma tuý trá hình dưới dạng kẹo, nước uống rất phổ biến.",
      r"Cách làm: từ chối dứt khoát, rời khỏi đó; báo ngay cho bố mẹ, thầy cô hoặc công an.",
      r"Vậy Huy cần kiên quyết nói không và báo cho người lớn tin cậy."])]),
  ]),
 U(r"Bài 10. Quyền và nghĩa vụ của công dân trong gia đình", [
   r"<b>Gia đình</b> là tập hợp những người gắn bó với nhau do hôn nhân, quan hệ huyết thống hoặc quan hệ nuôi dưỡng. Hiến pháp 2013, Luật Hôn nhân và gia đình 2014, Bộ luật Dân sự 2015 quy định quyền và nghĩa vụ của các thành viên.",
   r"<b>Ông bà, cha mẹ</b>: yêu thương, nuôi dưỡng, chăm sóc, giáo dục con cháu; tôn trọng ý kiến của con; không được phân biệt đối xử giữa các con, không ngược đãi, hành hạ, xúc phạm con, không lạm dụng sức lao động của con chưa thành niên.",
   r"<b>Con, cháu</b>: có bổn phận yêu quý, kính trọng, biết ơn, hiếu thảo, phụng dưỡng ông bà, cha mẹ; nghiêm cấm ngược đãi, hành hạ, xúc phạm ông bà, cha mẹ.",
   r"<b>Anh, chị, em</b>: có bổn phận thương yêu, chăm sóc, giúp đỡ nhau; có nghĩa vụ và quyền đùm bọc, nuôi dưỡng nhau khi không còn cha mẹ hoặc cha mẹ không có điều kiện trông nom.",
   r"<b>Ý nghĩa</b>: thực hiện tốt quyền và nghĩa vụ giúp gia đình hạnh phúc, hoà thuận — gia đình là tế bào của xã hội, góp phần xây dựng xã hội tốt đẹp.",
  ], S(380, 170, R(130, 10, 100, 36, "s f1", 8), T(180, 33, "Ông bà", "t b"),
       R(130, 70, 100, 36, "s f2", 8), T(180, 93, "Cha mẹ", "t b"),
       R(70, 128, 100, 36, "s", 8), T(120, 151, "Anh, chị", "t b"), R(190, 128, 100, 36, "s", 8), T(240, 151, "Em", "t b"),
       Ar(130, 28, 82, 128, "s g"), Ar(180, 46, 180, 70), Ar(160, 106, 125, 128), Ar(200, 106, 235, 128),
       Ar(170, 146, 190, 146, "s g"),
       T(20, 70, "chăm sóc,", "t sm a", "start"), T(20, 86, "giáo dục", "t sm a", "start"),
       Ar(312, 128, 312, 30, "s"), T(320, 70, "kính", "t sm", "start"), T(320, 86, "trọng,", "t sm", "start"), T(320, 102, "hiếu thảo", "t sm", "start"),
       cap="Quan hệ quyền – nghĩa vụ giữa các thế hệ trong gia đình"),
  [(r"Xác định hành vi đúng / sai với quyền và nghĩa vụ trong gia đình", r"Đối chiếu hành vi với bổn phận của từng thành viên: cha mẹ – nuôi dạy, tôn trọng con; con cháu – kính trọng, hiếu thảo; anh chị em – thương yêu, giúp đỡ.",
    [(r"Nhận xét các hành vi: (1) bố mẹ bắt con nghỉ học để đi làm thuê kiếm tiền; (2) Hùng thường xuyên giúp ông bà làm việc nhà; (3) chị gái thường xuyên quát mắng, đánh em.", [
      r"(1) Cha mẹ lạm dụng sức lao động của con chưa thành niên, xâm phạm quyền học tập ⇒ sai.",
      r"(2) Con cháu quan tâm, giúp đỡ ông bà ⇒ đúng, thể hiện lòng hiếu thảo.",
      r"(3) Anh chị em phải thương yêu, đùm bọc nhau; đánh mắng em là sai.",
      r"Vậy hành vi (2) đúng; hành vi (1) và (3) vi phạm quyền và nghĩa vụ trong gia đình."])]),
   (TH, TH_M,
    [(r"Bố mẹ Lan muốn Lan theo học trường chuyên Toán, nhưng Lan thích và học tốt môn Vẽ, muốn thi vào lớp năng khiếu Mĩ thuật. Lan nên làm gì?", [
      r"Vấn đề: mong muốn của bố mẹ và của Lan khác nhau.",
      r"Căn cứ: con có quyền được bày tỏ ý kiến; cha mẹ có nghĩa vụ tôn trọng ý kiến của con, đồng thời định hướng cho con.",
      r"Cách làm: Lan bình tĩnh, lễ phép trình bày nguyện vọng, đưa ra kết quả, sản phẩm vẽ để bố mẹ hiểu; lắng nghe lí do của bố mẹ; có thể nhờ thầy cô tư vấn.",
      r"Vậy Lan nên trao đổi lễ phép, thẳng thắn với bố mẹ để cùng tìm lựa chọn phù hợp, không cãi lại hay tự ý quyết định."])]),
  ]),
 ]),
]

G = {"7": G7}
