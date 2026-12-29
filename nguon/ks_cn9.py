# Sổ tay Công nghệ 9 (Kết nối tri thức, GDPT 2018): Định hướng nghề nghiệp + mô-đun Lắp đặt mạng điện trong nhà, Trồng cây ăn quả, Chế biến thực phẩm.
# Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Công nghệ"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=30, w=104, h=46, gap=14, W=360, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + (20 if b else 28), a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, W=360, w=84, y0=10, rw=150):
    """Sơ đồ cây một gốc – nhiều nhánh: kids là list (tiêu đề, dòng phụ)."""
    n = len(kids); out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 46, "s f2" if i % 2 else "s", 8)
        out += T(cx, y0 + 77, a, "t b" if b else "t sm") + (T(cx, y0 + 95, b, "t sm") if b else "")
    return out

def lamp(x, y, r=11):
    return C(x, y, r, "s f1") + L(x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7, "s thin") + L(x - r * 0.7, y + r * 0.7, x + r * 0.7, y - r * 0.7, "s thin")

def fuse(x, y):
    return R(x - 14, y - 6, 28, 12, "s f2") + L(x - 14, y, x + 14, y, "s thin")

def switch(x, y):
    return D(x - 12, y) + L(x - 12, y, x + 10, y - 10, "s") + D(x + 12, y)

def socket(x, y):
    return C(x, y, 11, "s") + C(x - 4, y, 2, "s") + C(x + 4, y, 2, "s")

G9 = [
# ===================== ĐỊNH HƯỚNG NGHỀ NGHIỆP =====================
CH(r"Chương 1. Định hướng nghề nghiệp: nghề nghiệp và hệ thống giáo dục", [
  r"Nghề nghiệp có vai trò quan trọng với mỗi người và xã hội; lĩnh vực kĩ thuật, công nghệ có nhiều nghề đa dạng.",
  r"Cơ cấu hệ thống giáo dục quốc dân; các hướng đi (phân luồng) sau khi tốt nghiệp trung học cơ sở.",
 ], [
 U(r"Bài 1. Nghề nghiệp trong lĩnh vực kĩ thuật, công nghệ", [
   r"<b>Nghề nghiệp</b> là công việc được xã hội thừa nhận, đòi hỏi người lao động có kiến thức, kĩ năng được đào tạo, tạo ra sản phẩm (vật chất hoặc tinh thần) để mang lại thu nhập ổn định.",
   r"<b>Ý nghĩa</b>: với cá nhân – tạo thu nhập, nuôi sống bản thân, gia đình, giúp phát triển và khẳng định giá trị bản thân; với xã hội – tạo ra của cải, thúc đẩy kinh tế – xã hội phát triển.",
   r"<b>Lĩnh vực kĩ thuật, công nghệ</b> gồm các nghề dùng kiến thức khoa học, kĩ thuật để thiết kế, chế tạo, vận hành, bảo trì sản phẩm, hệ thống: kĩ sư cơ khí, kĩ sư điện, kĩ sư xây dựng, kĩ sư công nghệ thông tin; kĩ thuật viên; thợ điện, thợ hàn, thợ lắp đặt, sửa chữa…",
   r"<b>Đặc điểm chung</b>: môi trường làm việc ở nhà máy, công trường, phòng thí nghiệm, văn phòng thiết kế; sản phẩm là máy móc, công trình, thiết bị, phần mềm. Người lao động cần: hiểu biết kĩ thuật, đọc bản vẽ, khéo léo, cẩn thận, tuân thủ an toàn lao động, có tinh thần học hỏi vì công nghệ đổi mới nhanh.",
   r"<b>Lưu ý</b>: kĩ sư thường được đào tạo ở bậc đại học, thiên về thiết kế, tính toán, quản lí kĩ thuật; kĩ thuật viên, thợ lành nghề thường học ở trường trung cấp, cao đẳng, thiên về thực hiện, vận hành, sửa chữa.",
  ], S(380, 120, tree("Nghề kĩ thuật, công nghệ", [("Kĩ sư", "thiết kế, tính toán"), ("Kĩ thuật viên", "vận hành, kiểm tra"), ("Thợ lành nghề", "lắp đặt, sửa chữa")], W=380, w=116, rw=180), cap="Ba nhóm vị trí việc làm thường gặp"),
  [(r"Nhận diện nghề thuộc lĩnh vực kĩ thuật, công nghệ", r"Xem sản phẩm lao động có phải là máy móc, thiết bị, công trình, hệ thống kĩ thuật không; xem công việc có dùng kiến thức kĩ thuật để thiết kế, chế tạo, vận hành, sửa chữa không.",
    [(r"Trong các nghề: giáo viên, kĩ sư điện, thợ hàn, kế toán, kĩ thuật viên sửa chữa ô tô, bác sĩ – nghề nào thuộc lĩnh vực kĩ thuật, công nghệ?", [
      r"Kĩ sư điện: thiết kế, vận hành hệ thống điện – thuộc lĩnh vực kĩ thuật.",
      r"Thợ hàn: chế tạo, nối các chi tiết kim loại – thuộc lĩnh vực kĩ thuật.",
      r"Kĩ thuật viên sửa chữa ô tô: bảo dưỡng, sửa chữa máy móc – thuộc lĩnh vực kĩ thuật.",
      r"Giáo viên (giáo dục), kế toán (tài chính), bác sĩ (y tế) thuộc các lĩnh vực khác.",
      r"Vậy các nghề thuộc lĩnh vực kĩ thuật, công nghệ là kĩ sư điện, thợ hàn, kĩ thuật viên sửa chữa ô tô."])]),
   (r"Nêu yêu cầu đối với người lao động", r"Phân tích công việc cụ thể → suy ra kiến thức, kĩ năng, phẩm chất và sức khoẻ cần có.",
    [(r"Nêu những yêu cầu đối với người thợ điện dân dụng.", [
      r"Kiến thức: hiểu mạch điện, đọc sơ đồ điện, biết đặc điểm thiết bị điện.",
      r"Kĩ năng: sử dụng dụng cụ cơ khí và dụng cụ đo điện, lắp đặt, kiểm tra, sửa chữa.",
      r"Phẩm chất: cẩn thận, kiên nhẫn, trung thực, có ý thức tuyệt đối về an toàn điện.",
      r"Sức khoẻ: không sợ độ cao, không mắc bệnh về tim mạch, phân biệt rõ màu sắc dây dẫn.",
      r"Vậy thợ điện cần kiến thức điện cơ bản, kĩ năng thực hành tốt, cẩn thận và có sức khoẻ phù hợp."])]),
  ]),
 U(r"Bài 2. Cơ cấu hệ thống giáo dục quốc dân", [
   r"<b>Hệ thống giáo dục quốc dân</b> (theo Luật Giáo dục 2019) gồm giáo dục chính quy và giáo dục thường xuyên, với các cấp học, trình độ đào tạo: <b>giáo dục mầm non</b> (nhà trẻ, mẫu giáo); <b>giáo dục phổ thông</b> (tiểu học 5 năm, trung học cơ sở 4 năm, trung học phổ thông 3 năm); <b>giáo dục nghề nghiệp</b> (sơ cấp, trung cấp, cao đẳng); <b>giáo dục đại học</b> (đại học, thạc sĩ, tiến sĩ).",
   r"<b>Sau khi tốt nghiệp THCS</b>, học sinh có thể: học tiếp <b>trung học phổ thông</b> (ở trường THPT hoặc trung tâm giáo dục thường xuyên); học <b>trung cấp</b> hoặc <b>sơ cấp</b> nghề tại cơ sở giáo dục nghề nghiệp (có thể học văn hoá THPT song song); hoặc tham gia lao động.",
   r"<b>Sau khi tốt nghiệp THPT</b>: thi/xét tuyển vào đại học, cao đẳng; học trung cấp, sơ cấp; hoặc đi làm. Người học trung cấp có thể học liên thông lên cao đẳng, đại học.",
   r"<b>Phân luồng</b> sau THCS giúp mỗi học sinh chọn con đường phù hợp năng lực, sở thích, hoàn cảnh, góp phần cân đối cơ cấu nguồn nhân lực (tránh tình trạng “thừa thầy, thiếu thợ”).",
  ], S(380, 210,
     R(140, 8, 100, 28, "s f1", 6), T(190, 27, "Tốt nghiệp THCS", "t sm b"),
     Ar(190, 36, 60, 80), Ar(190, 36, 190, 80), Ar(190, 36, 320, 80),
     R(10, 82, 100, 40, "s f2", 6), T(60, 100, "THPT / GDTX", "t sm b"), T(60, 115, "3 năm", "t sm"),
     R(140, 82, 100, 40, "s f2", 6), T(190, 100, "Sơ cấp, trung cấp", "t sm b"), T(190, 115, "nghề nghiệp", "t sm"),
     R(270, 82, 100, 40, "s", 6), T(320, 100, "Tham gia", "t sm b"), T(320, 115, "lao động", "t sm"),
     Ar(60, 122, 60, 156), Ar(190, 122, 190, 156), Ar(110, 102, 138, 102, "s d"),
     R(10, 158, 100, 40, "s f1", 6), T(60, 176, "Đại học,", "t sm b"), T(60, 191, "cao đẳng", "t sm"),
     R(140, 158, 100, 40, "s f1", 6), T(190, 176, "Cao đẳng, ĐH", "t sm b"), T(190, 191, "(liên thông)", "t sm"),
     cap="Các hướng đi sau khi tốt nghiệp THCS"),
  [(r"Xác định cấp học, trình độ đào tạo", r"Nhớ bốn nhóm: mầm non – phổ thông (tiểu học, THCS, THPT) – nghề nghiệp (sơ cấp, trung cấp, cao đẳng) – đại học (đại học, thạc sĩ, tiến sĩ).",
    [(r"Trình độ cao đẳng thuộc giáo dục nghề nghiệp hay giáo dục đại học? Sau khi học xong lớp 9, học sinh có thể vào thẳng cao đẳng không?", [
      r"Theo Luật Giáo dục 2019, trình độ cao đẳng thuộc <b>giáo dục nghề nghiệp</b> (cùng với sơ cấp, trung cấp).",
      r"Sau lớp 9, học sinh học tiếp THPT hoặc học sơ cấp, trung cấp; muốn học cao đẳng cần có bằng THPT, hoặc bằng trung cấp kèm học đủ khối lượng văn hoá THPT theo quy định.",
      r"Vậy cao đẳng thuộc giáo dục nghề nghiệp và học sinh lớp 9 chưa thể vào thẳng cao đẳng."])]),
   (r"Tư vấn hướng đi sau THCS", r"Đối chiếu năng lực học tập, sở thích, hoàn cảnh gia đình và nhu cầu xã hội với từng hướng đi.",
    [(r"Bạn An học lực trung bình các môn văn hoá nhưng rất khéo tay, thích sửa chữa điện, gia đình muốn An sớm có nghề. An nên chọn hướng nào?", [
      r"Sở thích, năng lực: thiên về thực hành kĩ thuật điện.",
      r"Hoàn cảnh: gia đình mong sớm có nghề, có thu nhập.",
      r"Hướng phù hợp: học trung cấp nghề điện dân dụng hoặc điện công nghiệp, đồng thời học văn hoá THPT để có thể liên thông sau này.",
      r"Vậy An nên học trung cấp ngành điện kết hợp học văn hoá, sau đó có thể đi làm hoặc học lên cao đẳng."])]),
  ]),
 ]),
CH(r"Chương 2. Định hướng nghề nghiệp: thị trường lao động và lựa chọn nghề", [
  r"Thị trường lao động kĩ thuật, công nghệ tại Việt Nam: cung, cầu và xu hướng.",
  r"Lựa chọn nghề nghiệp dựa trên hiểu biết về bản thân và nghề (lí thuyết cây nghề nghiệp, lí thuyết mật mã Holland).",
 ], [
 U(r"Bài 3. Thị trường lao động kĩ thuật, công nghệ tại Việt Nam", [
   r"<b>Thị trường lao động</b> là nơi diễn ra việc mua bán sức lao động giữa người lao động (bên <b>cung</b>) và người sử dụng lao động (bên <b>cầu</b>); giá cả sức lao động thể hiện qua tiền lương.",
   r"<b>Vai trò</b>: giúp người học định hướng chọn ngành, nghề phù hợp với nhu cầu xã hội; giúp cơ sở đào tạo điều chỉnh ngành nghề; giúp doanh nghiệp tuyển được người phù hợp.",
   r"<b>Xu hướng</b>: lao động chuyển dần từ nông nghiệp sang công nghiệp, dịch vụ; tự động hoá, chuyển đổi số làm tăng nhu cầu lao động có trình độ kĩ thuật cao (điện – điện tử, cơ khí, công nghệ thông tin, tự động hoá…) và giảm nhu cầu lao động giản đơn.",
   r"<b>Thực trạng</b>: Việt Nam có lực lượng lao động đông, trẻ nhưng tỉ lệ lao động qua đào tạo có bằng cấp, chứng chỉ còn thấp; nhiều ngành kĩ thuật thiếu thợ lành nghề trong khi một số ngành lại thừa người tốt nghiệp.",
   r"<b>Lưu ý</b>: khi chọn nghề cần tìm hiểu thông tin thị trường lao động từ nguồn tin cậy (trung tâm dịch vụ việc làm, cơ quan thống kê, cơ sở đào tạo) và xu hướng trong 5–10 năm tới, không chỉ nhìn hiện tại.",
  ], S(380, 150,
     R(20, 40, 110, 60, "s f1", 8), T(75, 64, "CUNG", "t b"), T(75, 84, "người lao động", "t sm"),
     R(250, 40, 110, 60, "s f2", 8), T(305, 64, "CẦU", "t b"), T(305, 84, "người sử dụng LĐ", "t sm"),
     Ar(130, 58, 250, 58), T(190, 50, "sức lao động", "t sm"), Ar(250, 84, 130, 84), T(190, 102, "tiền lương", "t sm a"),
     T(190, 20, "Thị trường lao động", "t b a"), T(190, 135, "Cung – cầu cân đối khi đào tạo đúng nhu cầu", "t sm"),
     cap="Quan hệ cung – cầu trên thị trường lao động"),
  [(r"Phân tích thông tin thị trường lao động", r"Xác định ngành có nhu cầu cao (cầu lớn hơn cung) và yêu cầu trình độ; liên hệ với bản thân.",
    [(r"Một khu công nghiệp mới cần tuyển nhiều kĩ thuật viên điện, cơ khí và vận hành máy tự động nhưng khó tuyển đủ. Em rút ra nhận xét gì?", [
      r"Cầu về lao động kĩ thuật lớn hơn cung ⇒ cơ hội việc làm tốt cho người có tay nghề.",
      r"Yêu cầu: được đào tạo bài bản (trung cấp, cao đẳng, đại học kĩ thuật), có kĩ năng thực hành và vận hành thiết bị hiện đại.",
      r"Xu hướng tự động hoá làm nhu cầu này tiếp tục tăng.",
      r"Vậy các nghề điện, cơ khí, tự động hoá có triển vọng; học sinh yêu thích kĩ thuật nên cân nhắc các ngành này."])]),
  ]),
 U(r"Bài 4. Quy trình lựa chọn nghề nghiệp", [
   r"<b>Lí thuyết cây nghề nghiệp</b>: phần <b>rễ</b> là các yếu tố bên trong – <i>sở thích, khả năng, tính cách, giá trị nghề nghiệp</i> (quyết định sự phù hợp); phần <b>quả</b> là kết quả mong muốn – <i>lương cao, được tôn trọng, dễ xin việc, công việc nhàn hạ…</i> Chọn nghề phải dựa vào rễ, không chỉ chạy theo quả.",
   r"<b>Lí thuyết mật mã Holland</b> chia tính cách nghề thành 6 nhóm: <b>R</b> – Kĩ thuật (thích làm với máy móc, dụng cụ), <b>I</b> – Nghiên cứu, <b>A</b> – Nghệ thuật, <b>S</b> – Xã hội, <b>E</b> – Quản lí (kinh doanh, lãnh đạo), <b>C</b> – Nghiệp vụ (công việc theo quy trình, sổ sách). Người hợp nghề kĩ thuật thường có mã R hoặc I nổi trội.",
   r"<b>Các bước lựa chọn nghề</b>: (1) tìm hiểu bản thân; (2) tìm hiểu nghề và thị trường lao động; (3) đối chiếu, ra quyết định chọn nghề; (4) lập kế hoạch học tập, rèn luyện để theo nghề.",
   r"<b>Yếu tố ảnh hưởng</b>: chủ quan (sở thích, năng lực, tính cách, sức khoẻ) và khách quan (gia đình, bạn bè, nhu cầu xã hội, điều kiện kinh tế). Sai lầm hay gặp: chọn theo bạn bè, theo “mốt”, chỉ vì lương cao hoặc hoàn toàn theo ý cha mẹ.",
  ], S(380, 190,
     R(176, 70, 28, 66, "s f2"), E(190, 48, 110, 38, "s f1"),
     C(140, 32, 7, "s a"), C(190, 24, 7, "s a"), C(240, 32, 7, "s a"),
     T(190, 62, "QUẢ: lương, danh tiếng…", "t sm"),
     L(190, 136, 130, 160, "s"), L(190, 136, 160, 166, "s"), L(190, 136, 220, 166, "s"), L(190, 136, 250, 160, "s"),
     L(20, 140, 360, 140, "s g"),
     T(80, 172, "sở thích", "t sm"), T(150, 182, "khả năng", "t sm"), T(232, 182, "tính cách", "t sm"), T(300, 172, "giá trị", "t sm"),
     T(318, 120, "RỄ: quyết định", "t sm a"),
     cap="Cây nghề nghiệp: chọn nghề dựa vào rễ"),
  [(r"Vận dụng lí thuyết chọn nghề", r"Liệt kê sở thích, khả năng, tính cách, giá trị (rễ); xác định nhóm Holland; đối chiếu với yêu cầu nghề.",
    [(r"Bình thích tháo lắp đồ điện, học tốt Toán, Vật lí, tính cẩn thận, ít nói; Bình muốn làm nghề “dễ kiếm tiền” như bán hàng online. Hãy tư vấn.", [
      r"Rễ: thích máy móc, giỏi Toán – Vật lí, cẩn thận ⇒ thiên về nhóm R (Kĩ thuật) và I (Nghiên cứu).",
      r"Mong muốn “dễ kiếm tiền” chỉ là quả; bán hàng (nhóm E) cần giao tiếp nhiều, chưa hợp với tính ít nói.",
      r"Nghề phù hợp: kĩ thuật viên hoặc kĩ sư điện – điện tử, tự động hoá; các nghề này đang có nhu cầu cao.",
      r"Vậy Bình nên chọn nghề thuộc lĩnh vực kĩ thuật điện – điện tử, dựa trên rễ chứ không chỉ theo quả."])]),
  ]),
 ]),
# ===================== MÔ-ĐUN LẮP ĐẶT MẠNG ĐIỆN TRONG NHÀ =====================
CH(r"Chương 3. Mô-đun Lắp đặt mạng điện trong nhà: mạng điện và thiết bị", [
  r"Cấu trúc mạng điện trong nhà (điện áp 220 V, tần số 50 Hz).",
  r"Thiết bị đóng cắt, bảo vệ và lấy điện; dây dẫn điện, vật liệu và dụng cụ lắp đặt.",
 ], [
 U(r"Bài 5. Khái quát về mạng điện trong nhà", [
   r"<b>Mạng điện trong nhà</b> là mạng điện một pha, điện áp định mức <b>220 V</b>, tần số <b>50 Hz</b>, cung cấp điện cho các đồ dùng điện trong gia đình. Gồm hai dây: <b>dây pha</b> (dây nóng, có điện áp với đất) và <b>dây trung tính</b> (dây nguội).",
   r"<b>Cấu trúc</b>: lưới điện → <b>công tơ điện</b> (đo điện năng tiêu thụ) → <b>thiết bị đóng cắt, bảo vệ tổng</b> (aptomat tổng) → <b>mạch chính</b> → các <b>mạch nhánh</b> (mạch chiếu sáng, mạch ổ cắm, mạch cho thiết bị công suất lớn như bình nóng lạnh, điều hoà) → đồ dùng điện.",
   r"<b>Đặc điểm</b>: các đồ dùng điện mắc <b>song song</b> với nhau để cùng chịu điện áp 220 V và hoạt động độc lập; công tắc, cầu chì, aptomat mắc <b>nối tiếp</b> trên <b>dây pha</b> trước tải.",
   r"<b>Yêu cầu</b> của mạng điện trong nhà: đảm bảo cung cấp đủ điện, an toàn cho người và thiết bị, dễ kiểm tra, sửa chữa, sử dụng thuận tiện, có tính thẩm mĩ và tiết kiệm.",
  ], S(400, 150,
     R(8, 50, 56, 40, "s f1", 6), T(36, 68, "Công", "t sm b"), T(36, 83, "tơ", "t sm b"),
     Ar(64, 70, 92, 70, "s"),
     R(92, 50, 64, 40, "s f2", 6), T(124, 68, "Aptomat", "t sm b"), T(124, 83, "tổng", "t sm"),
     L(156, 70, 190, 70, "s"), L(190, 24, 190, 128, "s"),
     Ar(190, 28, 230, 28, "s"), Ar(190, 70, 230, 70, "s"), Ar(190, 124, 230, 124, "s"),
     R(230, 12, 160, 32, "s", 6), T(310, 33, "Mạch chiếu sáng", "t sm"),
     R(230, 54, 160, 32, "s", 6), T(310, 75, "Mạch ổ cắm", "t sm"),
     R(230, 108, 160, 32, "s", 6), T(310, 129, "Bình nóng lạnh, điều hoà", "t sm"),
     T(36, 30, "220 V", "t sm a"), T(36, 112, "50 Hz", "t sm a"), T(170, 145, "mạch chính", "t sm g"),
     cap="Cấu trúc mạng điện trong nhà"),
  [(r"Xác định cách mắc trong mạng điện", r"Đồ dùng điện mắc song song; thiết bị đóng cắt, bảo vệ mắc nối tiếp trên dây pha, trước đồ dùng điện.",
    [(r"Vì sao bóng đèn và quạt trong nhà được mắc song song mà không mắc nối tiếp?", [
      r"Mắc song song: mỗi đồ dùng đều được đặt vào điện áp 220 V đúng định mức.",
      r"Bật, tắt hoặc hỏng một thiết bị không ảnh hưởng thiết bị khác.",
      r"Nếu mắc nối tiếp, điện áp bị chia nhỏ, thiết bị không đủ điện áp; một thiết bị hỏng làm hở cả mạch.",
      r"Vậy đồ dùng điện trong nhà phải mắc song song để hoạt động đúng định mức và độc lập."])]),
   (r"Tính dòng điện của đồ dùng điện", r"Với đồ dùng điện trở thuần (đèn sợi đốt, bếp điện, bình nóng lạnh): $I = \dfrac{P}{U}$.",
    [(r"Bình nóng lạnh 2 500 W dùng ở mạng điện 220 V. Tính cường độ dòng điện qua bình.", [
      r"$I = \dfrac{P}{U} = \dfrac{2\,500}{220} \approx 11{,}4$ A.",
      r"Vậy dòng điện qua bình nóng lạnh khoảng 11,4 A, cần mạch nhánh riêng có dây và aptomat phù hợp."])]),
  ]),
 U(r"Bài 6. Thiết bị đóng cắt, bảo vệ và lấy điện", [
   r"<b>Thiết bị đóng cắt</b>: <b>công tắc</b> (đóng, cắt mạch đèn, quạt; loại 2 cực, 3 cực, công tắc cảm ứng…), <b>cầu dao</b> (đóng cắt mạch tổng, nay ít dùng).",
   r"<b>Thiết bị bảo vệ</b>: <b>cầu chì</b> – dây chảy nóng chảy khi dòng quá lớn (ngắn mạch, quá tải), dùng một lần; <b>aptomat</b> (CB/MCB) – tự động ngắt khi quá tải hoặc ngắn mạch, đóng lại được; <b>aptomat chống dòng rò</b> (RCBO, ELCB) – ngắt khi có dòng điện rò (người chạm vào điện), bảo vệ an toàn cho người.",
   r"<b>Thiết bị lấy điện</b>: <b>ổ cắm</b> (2 lỗ, 3 lỗ có cực nối đất) và <b>phích cắm</b> để nối đồ dùng điện với nguồn.",
   r"<b>Thông số kĩ thuật</b> ghi trên thiết bị: điện áp định mức (V) và dòng điện định mức (A), ví dụ ổ cắm 250 V – 16 A. Khi chọn: điện áp định mức ≥ 220 V; dòng định mức ≥ dòng điện lớn nhất qua thiết bị.",
   r"<b>Lưu ý</b>: cầu chì, công tắc phải lắp trên <b>dây pha</b>; nếu lắp trên dây trung tính thì khi tắt công tắc, đèn vẫn còn điện, sửa chữa dễ bị điện giật.",
  ], S(380, 130,
     L(20, 40, 360, 40, "s"), T(14, 44, "P", "t sm b", "end"), L(20, 100, 360, 100, "s"), T(14, 104, "N", "t sm b", "end"),
     fuse(80, 40), T(80, 26, "cầu chì", "t sm"),
     switch(160, 40), T(160, 26, "công tắc", "t sm"),
     L(220, 40, 220, 59, "s"), lamp(220, 70), L(220, 81, 220, 100, "s"), T(245, 74, "đèn", "t sm", "start"),
     L(310, 40, 310, 59, "s"), socket(310, 70), L(310, 81, 310, 100, "s"), T(310, 120, "ổ cắm", "t sm"),
     T(220, 120, "tải mắc song song", "t sm g"),
     cap="Cầu chì, công tắc lắp trên dây pha (P), trước tải"),
  [(r"Chọn thiết bị đóng cắt, bảo vệ", r"Tính dòng điện lớn nhất qua thiết bị $I = \dfrac{P}{U}$; chọn thiết bị có $U_{đm} \geq 220$ V và $I_{đm}$ lớn hơn và gần $I$ nhất trong dãy chuẩn (6, 10, 16, 20, 25, 32, 40… A).",
    [(r"Một ổ cắm cấp điện cho ấm siêu tốc 1 800 W. Nên chọn ổ cắm loại 10 A hay 16 A?", [
      r"$I = \dfrac{1\,800}{220} \approx 8{,}2$ A.",
      r"Ổ cắm 10 A dùng được nhưng gần sát giới hạn, dễ nóng khi dùng lâu; ổ 16 A có dự trữ an toàn.",
      r"Vậy nên chọn ổ cắm 250 V – 16 A cho ấm siêu tốc."])]),
   (r"Giải thích chức năng thiết bị bảo vệ", r"Phân biệt sự cố: quá tải/ngắn mạch (dòng rất lớn) → cầu chì, aptomat; dòng rò qua người → aptomat chống giật.",
    [(r"Nhà đã có aptomat thường. Vì sao vẫn nên lắp thêm aptomat chống dòng rò cho mạch bình nóng lạnh?", [
      r"Khi bình rò điện, dòng rò qua người chỉ vài chục mA – quá nhỏ để aptomat thường ngắt.",
      r"Dòng vài chục mA qua cơ thể đã có thể gây nguy hiểm tính mạng.",
      r"Aptomat chống dòng rò phát hiện chênh lệch dòng giữa dây pha và dây trung tính (thường từ 30 mA) và ngắt rất nhanh.",
      r"Vậy cần aptomat chống dòng rò để bảo vệ người khi thiết bị dùng nước như bình nóng lạnh bị rò điện."])]),
  ]),
 U(r"Bài 7. Dây dẫn, vật liệu và dụng cụ lắp đặt mạng điện", [
   r"<b>Dây dẫn điện</b> gồm lõi (đồng hoặc nhôm, một sợi hoặc nhiều sợi) và vỏ cách điện (PVC, cao su). Kí hiệu thường gặp ghi tiết diện lõi, ví dụ dây $2 \times 1{,}5$ mm² là dây đôi, mỗi lõi tiết diện $1{,}5$ mm².",
   r"<b>Chọn dây</b> theo dòng điện: tiết diện càng lớn, chịu dòng càng lớn. Trong nhà thường dùng: 1–1,5 mm² cho mạch chiếu sáng; 2,5 mm² cho mạch ổ cắm; 4–6 mm² cho mạch chính hoặc điều hoà, bình nóng lạnh công suất lớn. Có thể ước lượng $S = \dfrac{I}{J}$ với dây đồng lấy $J \approx 6$ A/mm².",
   r"<b>Vật liệu lắp đặt</b>: ống luồn dây, nẹp nhựa, băng dính cách điện, đế âm/đế nổi, hộp nối dây, vít, đinh vít nở. <b>Màu dây</b> nên phân biệt: dây pha màu đỏ (hoặc nâu), dây trung tính màu xanh (hoặc đen), dây nối đất màu vàng – xanh lá.",
   r"<b>Dụng cụ</b>: cơ khí (kìm điện, kìm tuốt dây, tua vít, khoan, thước, bút đánh dấu) và đo kiểm (bút thử điện, đồng hồ vạn năng). Dụng cụ phải có tay cầm cách điện tốt.",
   r"<b>Nối dây</b> phải chắc về cơ, tiếp xúc điện tốt, cách điện kín (bọc băng dính hoặc dùng đầu nối), không để lõi đồng lộ ra ngoài.",
  ], S(380, 130,
     R(30, 50, 150, 30, "s f2", 10), R(180, 57, 40, 16, "s f1"), L(220, 65, 270, 65, "s a"),
     T(105, 40, "vỏ cách điện (PVC)", "t sm"), T(200, 100, "lõi đồng", "t sm"), L(200, 88, 200, 74, "s thin"),
     T(190, 122, "Tiết diện lõi S (mm²) quyết định dòng điện cho phép", "t sm a"),
     cap="Cấu tạo dây dẫn điện"),
  [(r"Chọn tiết diện dây dẫn", r"Tính $I = \dfrac{P}{U}$ (tổng công suất mạch), rồi $S = \dfrac{I}{J}$ ($J \approx 6$ A/mm² với dây đồng); chọn tiết diện chuẩn lớn hơn gần nhất (1; 1,5; 2,5; 4; 6 mm²).",
    [(r"Mạch ổ cắm cấp cho các thiết bị có tổng công suất 3 080 W ở 220 V. Chọn tiết diện dây đồng.", [
      r"$I = \dfrac{3\,080}{220} = 14$ A.",
      r"$S = \dfrac{I}{J} = \dfrac{14}{6} \approx 2{,}33$ mm².",
      r"Tiết diện chuẩn lớn hơn gần nhất là 2,5 mm².",
      r"Vậy chọn dây đồng tiết diện 2,5 mm² cho mạch ổ cắm."])]),
  ]),
 ]),
CH(r"Chương 4. Mô-đun Lắp đặt mạng điện trong nhà: đo điện và thiết kế mạng điện", [
  r"Sử dụng dụng cụ đo điện cơ bản: bút thử điện, đồng hồ vạn năng, ampe kìm, công tơ điện.",
  r"Thiết kế mạng điện: sơ đồ nguyên lí, sơ đồ lắp đặt, lựa chọn thiết bị.",
 ], [
 U(r"Bài 8. Dụng cụ đo điện cơ bản", [
   r"<b>Bút thử điện</b>: kiểm tra vật có điện áp với đất hay không (phân biệt dây pha, dây trung tính, phát hiện vỏ thiết bị rò điện). Chạm đầu bút vào dây, tay chạm vào kẹp kim loại ở đuôi bút; đèn sáng ⇒ dây pha.",
   r"<b>Đồng hồ vạn năng</b> đo điện áp (V), cường độ dòng điện (A), điện trở (Ω). Đo <b>điện áp</b>: mắc <b>song song</b> với đoạn mạch; đo <b>dòng điện</b>: mắc <b>nối tiếp</b>; đo <b>điện trở</b>: <b>ngắt nguồn</b> trước khi đo. Luôn chọn thang đo lớn hơn giá trị cần đo, chưa biết thì chọn thang lớn nhất rồi giảm dần.",
   r"<b>Ampe kìm</b>: đo dòng điện xoay chiều mà không cần cắt mạch – kẹp hàm kìm quanh <b>một</b> dây dẫn (kẹp cả hai dây pha và trung tính thì số đo bằng 0).",
   r"<b>Công tơ điện</b> đo điện năng tiêu thụ, đơn vị kWh (1 kWh = 1 số điện). Điện năng tiêu thụ trong tháng = chỉ số cuối kì − chỉ số đầu kì.",
   r"<b>An toàn</b>: không chạm tay vào que đo khi đo điện áp; không đo dòng điện bằng thang đo điện áp và ngược lại; không chuyển thang đo khi đang đo.",
  ], S(380, 150,
     R(20, 20, 90, 110, "s f2", 10), R(32, 30, 66, 30, "s f1", 4), T(65, 50, "220,5 V", "t sm b"),
     C(65, 92, 18, "s"), L(65, 92, 76, 80, "s a"), T(65, 124, "V~", "t sm"),
     L(110, 60, 180, 60, "s a"), L(110, 105, 180, 115, "s"),
     L(180, 40, 360, 40, "s"), L(180, 120, 360, 120, "s"), T(370, 44, "P", "t sm b"), T(370, 124, "N", "t sm b"),
     D(180, 60), L(180, 60, 180, 40, "s a"), D(180, 115), L(180, 115, 180, 120, "s"),
     L(290, 40, 290, 69, "s"), lamp(290, 80), L(290, 91, 290, 120, "s"),
     T(235, 85, "mắc song song", "t sm a"),
     cap="Đo điện áp: mắc đồng hồ song song với đoạn mạch"),
  [(r"Đọc chỉ số công tơ, tính tiền điện", r"Điện năng $A$ = chỉ số cuối − chỉ số đầu (kWh); tiền điện = $A$ × đơn giá (nếu giá bậc thang thì tính từng bậc).",
    [(r"Đầu tháng công tơ chỉ 12 345 kWh, cuối tháng chỉ 12 525 kWh. Giả sử đơn giá trung bình 2 500 đồng/kWh, tính tiền điện.", [
      r"$A = 12\,525 - 12\,345 = 180$ kWh.",
      r"Tiền điện: $180 \cdot 2\,500 = 450\,000$ đồng.",
      r"Vậy gia đình dùng 180 kWh, phải trả khoảng 450 000 đồng."])]),
   (r"Chọn thang đo và cách mắc đồng hồ", r"Xác định đại lượng cần đo → cách mắc (song song/nối tiếp/ngắt nguồn) → thang đo lớn hơn giá trị dự kiến.",
    [(r"Đồng hồ có các thang điện áp xoay chiều 20 V, 200 V, 750 V. Đo điện áp ổ cắm trong nhà chọn thang nào, mắc thế nào?", [
      r"Điện áp ổ cắm khoảng 220 V.",
      r"Thang 200 V nhỏ hơn 220 V ⇒ không dùng được; thang 750 V lớn hơn ⇒ chọn.",
      r"Cắm hai que đo vào hai lỗ ổ cắm (mắc song song), tay không chạm phần kim loại.",
      r"Vậy chọn thang 750 V xoay chiều và mắc song song với ổ cắm."])]),
  ]),
 U(r"Bài 9. Thiết kế mạng điện trong nhà", [
   r"<b>Quy trình thiết kế</b>: (1) xác định nhu cầu sử dụng điện (số đèn, ổ cắm, thiết bị, vị trí); (2) vẽ <b>sơ đồ nguyên lí</b>; (3) vẽ <b>sơ đồ lắp đặt</b>; (4) lựa chọn dây dẫn, thiết bị, vật liệu và dự tính chi phí.",
   r"<b>Sơ đồ nguyên lí</b> chỉ nêu mối liên hệ điện giữa các phần tử (mắc nối tiếp hay song song), không thể hiện vị trí thực. Dùng để hiểu nguyên lí làm việc của mạch.",
   r"<b>Sơ đồ lắp đặt</b> thể hiện vị trí lắp đặt, cách bố trí, đường đi của dây dẫn và cách nối các phần tử trong thực tế. Dùng để dự trù vật liệu và thi công.",
   r"<b>Kí hiệu</b> quen dùng: dây pha (P), dây trung tính (N), cầu chì, aptomat, công tắc, ổ cắm, bóng đèn (vòng tròn có dấu ×), quạt; điểm nối dây (chấm đậm).",
   r"<b>Yêu cầu thiết kế</b>: đáp ứng nhu cầu, an toàn (có thiết bị bảo vệ, mạch riêng cho thiết bị công suất lớn), dễ sử dụng (công tắc đặt cạnh cửa ra vào, cao khoảng 1,2–1,5 m), tiết kiệm và thẩm mĩ.",
  ], S(400, 150,
     L(30, 35, 380, 35, "s"), L(30, 125, 380, 125, "s"), T(22, 39, "P", "t sm b", "end"), T(22, 129, "N", "t sm b", "end"),
     fuse(70, 35), D(110, 35), D(110, 125),
     L(150, 35, 150, 50, "s"), switch(150, 62), L(150, 50, 138, 62, "s thin"), L(162, 62, 162, 75, "s thin"), L(162, 75, 150, 75, "s thin"),
     L(150, 75, 150, 88, "s"), lamp(150, 99), L(150, 110, 150, 125, "s"),
     L(260, 35, 260, 50, "s"), switch(260, 62), L(260, 50, 248, 62, "s thin"), L(272, 62, 272, 75, "s thin"), L(272, 75, 260, 75, "s thin"),
     L(260, 75, 260, 88, "s"), lamp(260, 99), L(260, 110, 260, 125, "s"),
     L(345, 35, 345, 88, "s"), socket(345, 99), L(345, 110, 345, 125, "s"),
     T(70, 21, "cầu chì", "t sm"), T(185, 104, "Đ1", "t sm", "start"), T(295, 104, "Đ2", "t sm", "start"), T(345, 144, "ổ cắm", "t sm"),
     T(40, 145, "1 cầu chì, 2 công tắc, 2 đèn, 1 ổ cắm", "t sm g", "start"),
     cap="Sơ đồ nguyên lí mạch điện một phòng"),
  [(r"Đọc sơ đồ nguyên lí", r"Lần theo dây pha từ nguồn qua thiết bị bảo vệ → thiết bị đóng cắt → tải → về dây trung tính; xác định thiết bị nào điều khiển tải nào và cách mắc.",
    [(r"Mạch gồm 1 cầu chì, 2 công tắc, 2 đèn, 1 ổ cắm như hình. Nêu cách mắc các phần tử.", [
      r"Cầu chì mắc trên dây pha, trước toàn bộ mạch ⇒ bảo vệ cả mạch.",
      r"Mỗi công tắc mắc nối tiếp với một đèn (Đ1, Đ2) ⇒ điều khiển riêng từng đèn.",
      r"Các nhánh đèn và ổ cắm mắc song song giữa dây pha và dây trung tính.",
      r"Vậy cầu chì bảo vệ chung, mỗi công tắc điều khiển một đèn, các tải mắc song song."])]),
   (r"Chọn aptomat tổng", r"Cộng công suất các thiết bị có thể dùng đồng thời $P$; $I = \dfrac{P}{U}$; chọn aptomat có dòng định mức lớn hơn gần nhất (thường nhân thêm hệ số dự phòng 1,2–1,5).",
    [(r"Một căn hộ dùng đồng thời tối đa: điều hoà 1 200 W, bình nóng lạnh 2 500 W, các đèn 300 W, tủ lạnh 150 W, thiết bị khác 250 W. Chọn aptomat tổng.", [
      r"$P = 1\,200 + 2\,500 + 300 + 150 + 250 = 4\,400$ W.",
      r"$I = \dfrac{4\,400}{220} = 20$ A.",
      r"Có dự phòng: $20 \cdot 1{,}25 = 25$ A ⇒ chọn aptomat 25 A (hoặc 32 A nếu dự tính tăng thêm thiết bị).",
      r"Vậy nên chọn aptomat tổng 25 A, dây mạch chính có tiết diện khoảng 4 mm²."])]),
  ]),
 ]),
CH(r"Chương 5. Mô-đun Lắp đặt mạng điện trong nhà: lắp đặt, chi phí và nghề", [
  r"Quy trình lắp đặt mạng điện trong nhà và an toàn lao động.",
  r"Tính toán chi phí; ngành nghề trong lĩnh vực lắp đặt mạng điện.",
 ], [
 U(r"Bài 10. Lắp đặt mạng điện trong nhà", [
   r"<b>Quy trình lắp đặt</b> mạch điện (ví dụ mạch đèn có công tắc, ổ cắm): (1) <b>vạch dấu</b> vị trí thiết bị, đường dây; (2) <b>khoan lỗ</b>, lắp ống/nẹp, đế; (3) <b>luồn dây</b>, <b>nối dây</b> vào thiết bị; (4) lắp thiết bị lên đế; (5) <b>kiểm tra</b> mạch (bằng mắt, đồng hồ vạn năng) rồi mới <b>đóng điện</b> thử.",
   r"<b>Lắp đặt kiểu nổi</b>: dây đi trong nẹp, ống nhựa trên bề mặt tường – dễ sửa chữa, rẻ nhưng kém thẩm mĩ. <b>Kiểu ngầm</b>: dây luồn ống chôn trong tường, trần – đẹp, an toàn hơn nhưng khó sửa, phải làm khi xây dựng.",
   r"<b>Kiểm tra trước khi đóng điện</b>: dùng đồng hồ vạn năng (thang Ω) đo giữa hai đầu dây nguồn – công tắc mở: điện trở rất lớn; công tắc đóng: có giá trị điện trở của đèn; nếu gần 0 Ω là bị ngắn mạch.",
   r"<b>An toàn</b>: cắt aptomat/cầu dao và treo biển báo trước khi làm việc; dùng dụng cụ cách điện; kiểm tra bằng bút thử điện; làm việc trên cao phải có thang chắc chắn; không nối dây khi đang có điện.",
  ], S(400, 100, boxes([("Vạch dấu", "vị trí, dây"), ("Khoan, lắp", "ống, nẹp, đế"), ("Đi dây, nối", "vào thiết bị"), ("Kiểm tra", "đóng điện")], y=24, w=86, gap=14, W=400),
     cap="Quy trình lắp đặt mạch điện"),
  [(r"Kiểm tra mạch sau lắp đặt", r"Ngắt nguồn, đo điện trở giữa hai đầu dây nguồn của mạch ở hai trạng thái công tắc; so sánh với kết quả đúng.",
    [(r"Sau khi lắp mạch 1 công tắc – 1 đèn, đo điện trở giữa hai đầu dây nguồn thấy gần 0 Ω khi công tắc đóng. Mạch có vấn đề gì?", [
      r"Khi công tắc đóng, mạch đúng phải có điện trở bằng điện trở của đèn (khác 0 đáng kể).",
      r"Đo được gần 0 Ω nghĩa là dòng điện đi tắt, không qua đèn ⇒ <b>ngắn mạch</b> (chập dây hoặc đấu nhầm hai đầu dây vào cùng một chốt).",
      r"Phải kiểm tra lại các mối nối, chốt đèn, công tắc trước khi đóng điện.",
      r"Vậy mạch bị ngắn mạch, tuyệt đối chưa được đóng điện."])]),
  ]),
 U(r"Bài 11. Tính toán chi phí cho mạng điện trong nhà", [
   r"<b>Chi phí lắp đặt</b> gồm: chi phí <b>vật liệu, thiết bị</b> (dây, ống, nẹp, aptomat, công tắc, ổ cắm, đèn…) và chi phí <b>nhân công</b>.",
   r"<b>Các bước tính</b>: (1) từ sơ đồ lắp đặt, lập <b>bảng dự trù</b> vật liệu, thiết bị (tên, thông số, đơn vị, số lượng); (2) tra đơn giá; (3) thành tiền = số lượng × đơn giá; (4) cộng tất cả để được tổng chi phí.",
   r"<b>Ước lượng chiều dài dây</b>: đo theo đường đi thực tế của dây trên sơ đồ lắp đặt (cả đoạn lên xuống tường), cộng thêm khoảng 10–20% dự phòng cho mối nối, hao hụt.",
   r"<b>Lưu ý</b>: không nên chọn thiết bị quá rẻ, không rõ nguồn gốc vì dễ gây chập cháy; cân đối giữa chi phí và độ an toàn, độ bền.",
  ], S(400, 156, table(20, 10, [["Vật liệu", "Số lượng", "Đơn giá (đ)", "Thành tiền (đ)"], ["Dây 2×1,5 mm²", "20 m", "12 000", "240 000"], ["Công tắc", "2 cái", "25 000", "50 000"], ["Ổ cắm đôi", "1 cái", "45 000", "45 000"], ["Bóng LED", "2 bóng", "60 000", "120 000"]], [110, 70, 80, 100]),
     T(380, 150, "Tổng: 455 000 đ", "t sm b a", "end"),
     cap="Bảng dự trù vật liệu cho mạch điện một phòng (giá giả định)"),
  [(r"Lập bảng và tính tổng chi phí", r"Với mỗi dòng: thành tiền = số lượng × đơn giá; tổng chi phí = tổng thành tiền + nhân công.",
    [(r"Dùng bảng dự trù trong hình, thêm tiền nhân công 200 000 đồng. Tính tổng chi phí lắp mạch.", [
      r"Dây: $20 \cdot 12\,000 = 240\,000$; công tắc: $2 \cdot 25\,000 = 50\,000$.",
      r"Ổ cắm: $45\,000$; bóng LED: $2 \cdot 60\,000 = 120\,000$ (đồng).",
      r"Vật liệu: $240\,000 + 50\,000 + 45\,000 + 120\,000 = 455\,000$ đồng.",
      r"Tổng: $455\,000 + 200\,000 = 655\,000$ đồng.",
      r"Vậy tổng chi phí lắp mạch điện là 655 000 đồng."])]),
  ]),
 U(r"Bài 12. Ngành nghề trong lĩnh vực lắp đặt mạng điện trong nhà", [
   r"Các nghề tiêu biểu: <b>kĩ sư điện</b> (thiết kế, giám sát hệ thống điện công trình), <b>kĩ thuật viên điện</b> (lắp đặt, vận hành, kiểm tra), <b>thợ điện dân dụng</b> (lắp đặt, bảo trì, sửa chữa mạng điện, đồ dùng điện trong nhà).",
   r"<b>Nơi làm việc</b>: công ti xây dựng, công ti điện lực, các toà nhà, khu chung cư, nhà máy; hoặc làm dịch vụ tự do.",
   r"<b>Yêu cầu</b>: kiến thức về mạch điện, đọc được sơ đồ; thành thạo dụng cụ; sức khoẻ tốt, không sợ độ cao; cẩn thận, trung thực, tuân thủ nghiêm quy định an toàn điện.",
   r"<b>Đào tạo</b>: sơ cấp, trung cấp, cao đẳng nghề điện dân dụng, điện công nghiệp; đại học ngành kĩ thuật điện. Nhu cầu cao do xây dựng nhà ở, đô thị hoá và nhà thông minh phát triển.",
  ], S(380, 120, tree("Lắp đặt mạng điện", [("Kĩ sư điện", "thiết kế, giám sát"), ("Kĩ thuật viên", "lắp đặt, vận hành"), ("Thợ điện", "bảo trì, sửa chữa")], W=380, w=116, rw=160),
     cap="Nghề trong lĩnh vực lắp đặt mạng điện"),
  [(r"Đánh giá sự phù hợp với nghề", r"So sánh đặc điểm bản thân (sở thích, năng lực, sức khoẻ, tính cách) với yêu cầu của nghề.",
    [(r"Một bạn rất thích điện tử nhưng bị mù màu (khó phân biệt đỏ – xanh) và hay vội vàng. Bạn có phù hợp nghề thợ điện dân dụng không?", [
      r"Nghề yêu cầu phân biệt màu dây (pha, trung tính, nối đất) để đấu nối đúng.",
      r"Tính vội vàng dễ gây sai sót, mất an toàn điện.",
      r"Sở thích là điểm thuận lợi, nhưng hai hạn chế trên ảnh hưởng trực tiếp đến an toàn.",
      r"Vậy bạn chưa thật phù hợp với nghề thợ điện; có thể cân nhắc nghề khác trong lĩnh vực điện tử ít phụ thuộc màu sắc và rèn tính cẩn thận."])]),
  ]),
 ]),
# ===================== MÔ-ĐUN TRỒNG CÂY ĂN QUẢ =====================
CH(r"Chương 6. Mô-đun Trồng cây ăn quả: giới thiệu và nhân giống", [
  r"Giá trị, đặc điểm của cây ăn quả; yêu cầu ngoại cảnh.",
  r"Các phương pháp nhân giống cây ăn quả: gieo hạt, giâm cành, chiết cành, ghép, nuôi cấy mô.",
 ], [
 U(r"Bài 13. Giới thiệu chung về cây ăn quả", [
   r"<b>Giá trị</b>: quả cung cấp vitamin, chất khoáng, đường, chất xơ; là nguyên liệu chế biến (nước ép, mứt, đồ hộp); xuất khẩu đem lại thu nhập cao (thanh long, xoài, sầu riêng, vải, nhãn, chuối…); cây còn che phủ đất, bảo vệ môi trường.",
   r"<b>Phân loại theo vùng khí hậu</b>: cây ăn quả <b>nhiệt đới</b> (xoài, chuối, sầu riêng, thanh long, chôm chôm), <b>á nhiệt đới</b> (cam, quýt, bưởi, vải, nhãn), <b>ôn đới</b> (táo, lê, mận, đào – trồng ở vùng núi cao).",
   r"<b>Cấu tạo, đặc điểm</b>: rễ (rễ cọc ăn sâu, rễ con hút dinh dưỡng), thân, cành, lá, hoa (hoa đực, hoa cái, hoa lưỡng tính), quả. Đa số là cây lâu năm, cho thu hoạch nhiều năm.",
   r"<b>Yêu cầu ngoại cảnh</b>: nhiệt độ thích hợp tuỳ loài (nhiều loại nhiệt đới, á nhiệt đới ưa khoảng 22–30 °C); đủ ánh sáng; độ ẩm đất khoảng 60–80%; đất tơi xốp, thoát nước tốt, giàu dinh dưỡng, pH khoảng 5,5–6,5.",
  ], S(380, 120, tree("Cây ăn quả", [("Nhiệt đới", "xoài, chuối"), ("Á nhiệt đới", "cam, vải, nhãn"), ("Ôn đới", "táo, lê, đào")], W=380, w=116, rw=120),
     cap="Phân loại cây ăn quả theo vùng khí hậu"),
  [(r"Phân loại cây ăn quả", r"Xác định vùng khí hậu nguồn gốc/thích hợp của cây: nóng quanh năm (nhiệt đới), có mùa đông lạnh vừa (á nhiệt đới), lạnh (ôn đới).",
    [(r"Xếp các cây sau vào nhóm: thanh long, vải, mận, sầu riêng, bưởi, lê.", [
      r"Nhiệt đới: thanh long, sầu riêng.",
      r"Á nhiệt đới: vải, bưởi.",
      r"Ôn đới: mận, lê.",
      r"Vậy mỗi nhóm có hai cây như trên."])]),
  ]),
 U(r"Bài 14. Nhân giống cây ăn quả", [
   r"<b>Nhân giống hữu tính</b> (gieo hạt): dễ làm, cây sống lâu, rễ khoẻ nhưng lâu ra quả và cây con dễ không giữ đúng đặc tính của cây mẹ. Thường dùng để tạo <b>gốc ghép</b>.",
   r"<b>Nhân giống vô tính</b> giữ nguyên đặc tính tốt của cây mẹ, sớm ra quả: <b>giâm cành</b> (cắt đoạn cành cắm vào giá thể cho ra rễ), <b>chiết cành</b> (cho cành ra rễ ngay trên cây mẹ rồi cắt xuống), <b>ghép</b> (gắn mắt/cành của cây tốt lên gốc ghép), <b>nuôi cấy mô</b> (tạo nhiều cây sạch bệnh trong phòng thí nghiệm).",
   r"<b>Chiết cành</b>: chọn cành bánh tẻ, khoẻ, đường kính khoảng 1–2 cm; khoanh vỏ dài khoảng 1,5–2 lần đường kính cành, cạo sạch lớp tế bào (tầng phát sinh); bó bầu đất ẩm (trộn rơm mục, phân hoai), bọc nilon kín; sau khoảng 1–2 tháng rễ mọc thì cắt cành đem giâm/trồng.",
   r"<b>Ghép</b>: ghép mắt (chữ T, cửa sổ) và ghép cành (ghép nêm, ghép áp). Yêu cầu: dao ghép sắc, sạch; mắt/cành ghép và gốc ghép áp khít phần vỏ (tượng tầng), buộc chặt bằng dây nilon; thao tác nhanh.",
   r"<b>Lưu ý</b>: cam, quýt, bưởi, vải, nhãn thường chiết hoặc ghép; nho, thanh long thường giâm cành; chuối thường nhân bằng chồi (cây con) hoặc nuôi cấy mô.",
  ], S(380, 160,
     L(60, 150, 60, 10, "s"), L(60, 60, 330, 60, "s"), L(60, 61, 330, 61, "s thin"),
     R(130, 55, 50, 12, "s f1"), T(155, 44, "khoanh vỏ", "t sm a"),
     E(240, 61, 36, 24, "s f2"), T(240, 102, "bầu đất bọc nilon", "t sm"),
     L(204, 61, 196, 55, "s thin"), L(276, 61, 284, 55, "s thin"),
     T(130, 140, "Khoanh vỏ dài 1,5–2 lần đường kính cành", "t sm g", "start"),
     T(320, 50, "cành", "t sm"), T(40, 150, "thân", "t sm", "end"),
     cap="Chiết cành: khoanh vỏ, bó bầu đất"),
  [(r"Tính kích thước khoanh vỏ khi chiết", r"Chiều dài khoanh vỏ $\ell \approx (1{,}5$ đến $2) \cdot d$, với $d$ là đường kính cành.",
    [(r"Cành bưởi chọn chiết có đường kính 1,6 cm. Nên khoanh vỏ dài bao nhiêu?", [
      r"$\ell_{min} = 1{,}5 \cdot 1{,}6 = 2{,}4$ cm.",
      r"$\ell_{max} = 2 \cdot 1{,}6 = 3{,}2$ cm.",
      r"Vậy nên khoanh vỏ dài khoảng 2,4–3,2 cm (thường lấy khoảng 3 cm)."])]),
   (r"So sánh, chọn phương pháp nhân giống", r"Xét mục đích: giữ đặc tính cây mẹ, nhanh ra quả → vô tính; tạo gốc ghép, số lượng lớn rẻ → gieo hạt; cây sạch bệnh số lượng lớn → nuôi cấy mô.",
    [(r"Nhà vườn muốn nhân giống nhanh một cây cam ngon để trồng 20 cây, giữ đúng chất lượng quả. Nên chọn cách nào?", [
      r"Gieo hạt: lâu ra quả, cây con có thể khác cây mẹ ⇒ không phù hợp.",
      r"Chiết cành: giữ đặc tính cây mẹ, sớm ra quả, số lượng 20 cây vừa sức.",
      r"Ghép (mắt cam tốt lên gốc ghép khoẻ) cũng giữ đặc tính và cây có bộ rễ khoẻ.",
      r"Vậy nên chiết cành hoặc ghép từ cây cam mẹ tốt."])]),
  ]),
 ]),
CH(r"Chương 7. Mô-đun Trồng cây ăn quả: kĩ thuật trồng, chăm sóc và thu hoạch", [
  r"Quy trình trồng, chăm sóc một số cây ăn quả (ví dụ cây cam, cây nhãn).",
  r"Thu hoạch, bảo quản; ngành nghề trong trồng cây ăn quả.",
 ], [
 U(r"Bài 15. Kĩ thuật trồng cây ăn quả", [
   r"<b>Thời vụ</b>: miền Bắc thường trồng vụ xuân (tháng 2–4) hoặc vụ thu (tháng 8–10); miền Nam trồng đầu mùa mưa (tháng 4–5).",
   r"<b>Chuẩn bị đất và hố trồng</b>: làm sạch cỏ; đào hố kích thước khoảng 60×60×60 cm (đất xấu có thể 80×80×80 cm); bón lót phân chuồng hoai mục (khoảng 20–30 kg/hố), phân lân, vôi; trộn đều với đất mặt, lấp hố trước khi trồng khoảng 15–30 ngày.",
   r"<b>Khoảng cách, mật độ</b>: tuỳ loại cây, ví dụ cam khoảng 4×5 m, nhãn khoảng 6×7 m. Mật độ (cây/ha) $= \dfrac{10\,000}{a \cdot b}$, với $a, b$ là khoảng cách hàng và cây (m).",
   r"<b>Trồng cây</b>: đào lỗ giữa hố, xé bỏ túi bầu, đặt cây thẳng, mặt bầu ngang mặt đất (không lấp kín vết ghép), lấp đất, nén chặt xung quanh, tưới đẫm nước, cắm cọc giữ cây, phủ gốc bằng rơm rạ.",
  ], S(380, 150,
     L(20, 40, 360, 40, "s g"),
     P([(90, 40), (90, 120), (170, 120), (170, 40)], "s f2", False),
     T(130, 85, "phân hoai", "t sm"), T(130, 100, "+ đất mặt", "t sm"),
     Ar(185, 120, 185, 40, "s a"), Ar(185, 40, 185, 120, "s a"), T(192, 85, "60 cm", "t sm a", "start"),
     T(130, 140, "60 cm", "t sm a"),
     C(270, 60, 9, "s g"), C(330, 60, 9, "s g"), C(270, 115, 9, "s g"), C(330, 115, 9, "s g"),
     L(279, 60, 321, 60, "s d"), T(300, 52, "a", "t it"), L(330, 69, 330, 106, "s d"), T(340, 92, "b", "t it", "start"),
     T(300, 140, "khoảng cách trồng", "t sm"),
     cap="Hố trồng và khoảng cách trồng"),
  [(r"Tính mật độ và số cây cần trồng", r"Diện tích mỗi cây $= a \cdot b$ (m²); số cây $= \dfrac{\text{diện tích vườn}}{a \cdot b}$; 1 ha $= 10\,000$ m².",
    [(r"Trồng cam với khoảng cách 4 m × 5 m trên vườn 0,5 ha. Cần bao nhiêu cây giống?", [
      r"Diện tích mỗi cây: $4 \cdot 5 = 20$ m².",
      r"Diện tích vườn: $0{,}5$ ha $= 5\,000$ m².",
      r"Số cây: $\dfrac{5\,000}{20} = 250$ cây.",
      r"Vậy cần khoảng 250 cây giống (nên chuẩn bị thêm vài cây dự phòng để trồng dặm)."])]),
   (r"Tính lượng phân bón lót", r"Lượng phân = lượng cho mỗi hố × số hố.",
    [(r"Mỗi hố bón lót 25 kg phân chuồng hoai và 0,5 kg phân lân. Tính lượng phân cho 250 hố.", [
      r"Phân chuồng: $25 \cdot 250 = 6\,250$ kg $= 6{,}25$ tấn.",
      r"Phân lân: $0{,}5 \cdot 250 = 125$ kg.",
      r"Vậy cần 6,25 tấn phân chuồng hoai và 125 kg phân lân."])]),
  ]),
 U(r"Bài 16. Chăm sóc cây ăn quả", [
   r"<b>Làm cỏ, vun xới</b>: giữ sạch cỏ quanh gốc, xới nhẹ cho đất tơi xốp; tủ gốc bằng rơm rạ, cỏ khô để giữ ẩm.",
   r"<b>Tưới nước</b>: giữ đất đủ ẩm, đặc biệt thời kì cây con, ra hoa, nuôi quả; mùa mưa phải thoát nước, tránh úng làm thối rễ.",
   r"<b>Bón phân thúc</b>: bón theo giai đoạn (sau thu hoạch, trước ra hoa, sau đậu quả, nuôi quả) với phân đạm, lân, kali, hữu cơ; bón theo hình chiếu tán cây (rạch rãnh hoặc rải quanh mép tán), không bón sát gốc.",
   r"<b>Tỉa cành, tạo tán</b>: cắt bỏ cành sâu bệnh, cành vượt, cành yếu, cành mọc chen chúc giúp tán thông thoáng, đủ ánh sáng, giảm sâu bệnh.",
   r"<b>Phòng trừ sâu, bệnh</b> theo hướng <b>quản lí dịch hại tổng hợp (IPM)</b>: vệ sinh vườn, dùng giống sạch bệnh, bảo vệ thiên địch, bẫy, biện pháp sinh học; chỉ dùng thuốc hoá học khi cần, đúng thuốc, đúng liều, đúng lúc, đúng cách và đảm bảo <b>thời gian cách li</b> trước khi thu hoạch.",
  ], S(380, 160,
     L(20, 140, 360, 140, "s g"), R(184, 90, 12, 50, "s f2"), E(190, 62, 90, 40, "s f1"),
     L(100, 62, 100, 140, "s d"), L(280, 62, 280, 140, "s d"),
     R(84, 134, 32, 10, "s a"), R(264, 134, 32, 10, "s a"),
     T(330, 128, "bón phân", "t sm a"), T(330, 155, "theo mép tán", "t sm a"),
     T(190, 66, "tán cây", "t sm"), T(55, 128, "hình chiếu", "t sm g"), T(55, 155, "mép tán", "t sm g"),
     cap="Bón phân theo hình chiếu mép tán cây"),
  [(r"Xác định biện pháp chăm sóc phù hợp", r"Xác định giai đoạn sinh trưởng và hiện tượng quan sát được → chọn biện pháp (tưới, bón, tỉa, phòng trừ sâu bệnh).",
    [(r"Vườn cam sau thu hoạch có nhiều cành khô, cành vượt mọc dày, lá vàng. Cần chăm sóc thế nào?", [
      r"Tỉa bỏ cành khô, cành sâu bệnh, cành vượt để tán thông thoáng.",
      r"Bón phân phục hồi sau thu hoạch (phân hữu cơ kết hợp đạm, lân, kali) theo mép tán, tưới đủ ẩm.",
      r"Vệ sinh vườn, thu gom cành lá bệnh đem tiêu huỷ, theo dõi sâu bệnh.",
      r"Vậy cần tỉa cành, bón phân phục hồi, tưới nước và vệ sinh vườn để cây chuẩn bị ra hoa vụ sau."])]),
  ]),
 U(r"Bài 17. Thu hoạch, bảo quản quả và ngành nghề trồng cây ăn quả", [
   r"<b>Thu hoạch</b> đúng độ chín (theo màu vỏ, mùi, thời gian từ khi đậu quả), vào ngày khô ráo, sáng sớm hoặc chiều mát; dùng kéo cắt cả cuống, nhẹ tay tránh dập; bảo đảm đã qua <b>thời gian cách li</b> thuốc bảo vệ thực vật.",
   r"<b>Bảo quản</b>: phân loại, loại bỏ quả dập, sâu; làm sạch, để nơi thoáng mát; có thể bảo quản lạnh, bọc màng sáp sinh học, đóng gói hút chân không… để kéo dài thời gian sử dụng.",
   r"<b>Ngành nghề</b>: <b>kĩ sư trồng trọt</b> (nghiên cứu giống, quy trình canh tác), <b>kĩ thuật viên</b> (hướng dẫn kĩ thuật, kiểm tra), <b>người trồng cây ăn quả</b> (sản xuất, chăm sóc vườn), kĩ sư bảo vệ thực vật.",
   r"Xu hướng: canh tác theo tiêu chuẩn <b>VietGAP, GlobalGAP</b>, ứng dụng công nghệ (tưới nhỏ giọt tự động, cảm biến) để đáp ứng thị trường xuất khẩu.",
  ], S(400, 100, boxes([("Thu hái", "đúng độ chín"), ("Phân loại", "bỏ quả hỏng"), ("Làm sạch", "để ráo"), ("Bảo quản", "mát, lạnh")], y=24, w=86, gap=14, W=400),
     cap="Các bước sau thu hoạch"),
  [(r"Xử lí tình huống thu hoạch an toàn", r"So sánh thời gian từ lần phun thuốc cuối với thời gian cách li ghi trên nhãn thuốc.",
    [(r"Vườn xoài phun thuốc trừ sâu ngày 1/6, nhãn thuốc ghi thời gian cách li 14 ngày. Ngày 10/6 thương lái muốn thu mua ngay. Có nên thu hoạch không?", [
      r"Từ 1/6 đến 10/6 mới được 9 ngày &lt; 14 ngày.",
      r"Chưa hết thời gian cách li, dư lượng thuốc trong quả có thể vượt mức cho phép, gây hại người dùng.",
      r"Sớm nhất có thể thu hoạch từ ngày 15/6.",
      r"Vậy không nên thu hoạch ngày 10/6, phải chờ đủ 14 ngày cách li."])]),
  ]),
 ]),
# ===================== MÔ-ĐUN CHẾ BIẾN THỰC PHẨM =====================
CH(r"Chương 8. Mô-đun Chế biến thực phẩm: an toàn thực phẩm và bữa ăn", [
  r"Khái quát chế biến thực phẩm; vệ sinh, an toàn thực phẩm.",
  r"Xây dựng thực đơn, tính giá trị dinh dưỡng và chi phí bữa ăn.",
 ], [
 U(r"Bài 18. Khái quát về chế biến thực phẩm", [
   r"<b>Chế biến thực phẩm</b> là quá trình xử lí thực phẩm tươi sống (bằng nhiệt hoặc không dùng nhiệt) thành món ăn hoặc sản phẩm thực phẩm, giúp dễ tiêu hoá, ngon miệng, đa dạng và bảo quản được lâu hơn.",
   r"<b>Quy trình chung</b>: (1) <b>sơ chế</b> (nhặt, rửa, cắt thái, tẩm ướp); (2) <b>chế biến</b> (làm chín hoặc trộn, muối…); (3) <b>trình bày</b> món ăn.",
   r"<b>Vệ sinh an toàn thực phẩm</b>: chọn thực phẩm tươi, rõ nguồn gốc; giữ vệ sinh cá nhân, dụng cụ, nơi chế biến; để riêng thực phẩm sống và chín, dao thớt riêng; nấu chín kĩ; bảo quản đúng nhiệt độ; ăn ngay sau khi nấu.",
   r"<b>Nhiễm độc, nhiễm trùng thực phẩm</b>: do vi khuẩn, nấm mốc, chất độc tự nhiên (mầm khoai tây, cá nóc, nấm độc), hoá chất (thuốc trừ sâu, chất phụ gia cấm). Vi khuẩn phát triển mạnh ở khoảng 5–60 °C; dưới 5 °C phát triển chậm, đun sôi lâu thì phần lớn bị tiêu diệt.",
  ], S(380, 130,
     L(60, 15, 60, 115, "s"),
     R(52, 15, 16, 30, "s f1"), R(52, 45, 16, 40, "s a"), R(52, 85, 16, 30, "s f2"),
     L(80, 45, 100, 45, "s thin"), T(104, 49, "60 °C", "t sm", "start"), L(80, 85, 100, 85, "s thin"), T(104, 89, "5 °C", "t sm", "start"),
     T(160, 32, "trên 60 °C: đun lâu diệt phần lớn vi khuẩn", "t sm", "start"),
     T(160, 69, "5–60 °C: vùng nguy hiểm, vi khuẩn sinh sôi", "t sm a", "start"),
     T(160, 104, "dưới 5 °C: vi khuẩn phát triển chậm", "t sm", "start"),
     cap="Nhiệt độ và sự phát triển của vi khuẩn"),
  [(r"Nhận diện nguy cơ mất an toàn thực phẩm", r"Kiểm tra từng khâu: chọn mua – sơ chế – chế biến – bảo quản; chỉ ra việc làm sai và cách khắc phục.",
    [(r"Một bạn dùng cùng một thớt để thái thịt sống rồi thái luôn dưa chuột ăn sống, sau đó để đĩa thịt đã nấu ngoài bàn qua đêm. Hãy chỉ ra các sai sót.", [
      r"Dùng chung thớt cho thịt sống và rau ăn sống ⇒ vi khuẩn từ thịt sống nhiễm sang dưa chuột (nhiễm chéo).",
      r"Để thức ăn chín ở nhiệt độ phòng qua đêm (trong vùng 5–60 °C) ⇒ vi khuẩn sinh sôi.",
      r"Khắc phục: dùng thớt riêng sống/chín; thức ăn thừa để nguội rồi cho vào tủ lạnh, ăn lại phải đun sôi.",
      r"Vậy có hai sai sót: nhiễm chéo khi sơ chế và bảo quản thức ăn chín sai cách."])]),
  ]),
 U(r"Bài 19. Xây dựng thực đơn và tính chi phí bữa ăn", [
   r"<b>Thực đơn</b> là bảng ghi các món ăn dự định phục vụ trong một bữa (bữa thường ngày, bữa liên hoan, cỗ…). Thực đơn hợp lí cần đủ <b>4 nhóm chất</b> (tinh bột, chất đạm, chất béo, vitamin – khoáng), cân đối, đa dạng món, phù hợp đối tượng, mùa và điều kiện kinh tế.",
   r"Bữa ăn thường ngày ở gia đình thường có 3–4 món: món canh, món mặn (thịt, cá, trứng, đậu…), món rau (xào, luộc), kèm cơm; có thể thêm món tráng miệng (quả).",
   r"<b>Năng lượng</b> từ các chất: 1 g chất đạm ≈ 4 kcal, 1 g tinh bột (đường) ≈ 4 kcal, 1 g chất béo ≈ 9 kcal. Học sinh lớp 9 cần khoảng 2 000–2 500 kcal mỗi ngày tuỳ giới tính, mức hoạt động.",
   r"<b>Tính chi phí</b>: liệt kê nguyên liệu, khối lượng cần dùng; tra giá; thành tiền = khối lượng × đơn giá; cộng lại được tổng chi phí; chia cho số người để có chi phí bình quân.",
  ], S(380, 140, table(30, 14, [["Nguyên liệu", "Khối lượng", "Giá (đ/kg)", "Thành tiền (đ)"], ["Gạo", "0,8 kg", "20 000", "16 000"], ["Thịt lợn", "0,4 kg", "120 000", "48 000"], ["Rau muống", "1 kg", "15 000", "15 000"]], [90, 75, 80, 95]),
     T(370, 128, "Tổng: 79 000 đ", "t sm b a", "end"),
     cap="Tính chi phí bữa ăn (giá giả định)"),
  [(r"Tính chi phí bữa ăn", r"Thành tiền từng nguyên liệu = khối lượng (kg) × đơn giá (đồng/kg); tổng các thành tiền; chia số người.",
    [(r"Bữa cơm 4 người gồm 0,8 kg gạo (20 000 đ/kg), 0,4 kg thịt lợn (120 000 đ/kg), 1 kg rau muống (15 000 đ/kg) và gia vị 6 000 đ. Tính tổng chi phí và chi phí mỗi người.", [
      r"Gạo: $0{,}8 \cdot 20\,000 = 16\,000$ đ; thịt: $0{,}4 \cdot 120\,000 = 48\,000$ đ; rau: $15\,000$ đ.",
      r"Tổng: $16\,000 + 48\,000 + 15\,000 + 6\,000 = 85\,000$ đ.",
      r"Mỗi người: $85\,000 : 4 = 21\,250$ đ.",
      r"Vậy bữa ăn tốn 85 000 đồng, bình quân 21 250 đồng mỗi người."])]),
   (r"Tính năng lượng của món ăn", r"Năng lượng $= 4 \cdot m_{\text{đạm}} + 4 \cdot m_{\text{tinh bột}} + 9 \cdot m_{\text{béo}}$ (kcal, khối lượng tính bằng g).",
    [(r"Một suất ăn có 20 g chất đạm, 90 g tinh bột và 15 g chất béo. Tính năng lượng cung cấp.", [
      r"Đạm: $20 \cdot 4 = 80$ kcal; tinh bột: $90 \cdot 4 = 360$ kcal.",
      r"Béo: $15 \cdot 9 = 135$ kcal.",
      r"Tổng: $80 + 360 + 135 = 575$ kcal.",
      r"Vậy suất ăn cung cấp khoảng 575 kcal."])]),
  ]),
 ]),
CH(r"Chương 9. Mô-đun Chế biến thực phẩm: chế biến món ăn và ngành nghề", [
  r"Chế biến món ăn không sử dụng nhiệt (trộn dầu giấm, trộn hỗn hợp – nộm, muối chua).",
  r"Chế biến món ăn có sử dụng nhiệt (luộc, nấu, kho, hấp, nướng, rán, xào); ngành nghề chế biến thực phẩm.",
 ], [
 U(r"Bài 20. Chế biến món ăn không sử dụng nhiệt", [
   r"<b>Trộn dầu giấm</b> (salad): rau, củ, quả sơ chế sạch, trộn với hỗn hợp dầu ăn, giấm (chanh), đường, muối, tiêu ngay trước khi ăn để rau giòn, không bị nhũn. Món có vị chua dịu, béo nhẹ.",
   r"<b>Trộn hỗn hợp (nộm, gỏi)</b>: nguyên liệu thực vật (su hào, đu đủ, hoa chuối, rau răm…) sơ chế, có thể bóp muối cho ráo, kết hợp với thịt, tôm, lạc rang; trộn với nước trộn chua – cay – ngọt. Ví dụ: nộm su hào, gỏi ngó sen.",
   r"<b>Muối chua</b>: ngâm rau củ trong dung dịch nước muối (có thể thêm đường) để vi khuẩn lactic lên men, tạo vị chua; ví dụ dưa cải, cà muối, dưa góp (muối nhanh).",
   r"<b>Quy trình chung</b>: sơ chế nguyên liệu → pha nước trộn → trộn/ngâm → trình bày. Yêu cầu: nguyên liệu rất tươi, rửa sạch kĩ (ngâm nước muối loãng), dụng cụ sạch, vì món ăn không qua nhiệt nên không diệt được vi khuẩn.",
  ], S(400, 110, boxes([("Sơ chế", "rửa, thái"), ("Nước trộn", "chua, ngọt"), ("Trộn đều", "để ngấm"), ("Trình bày", "rắc lạc, rau")], y=28, w=86, gap=14, W=400),
     cap="Quy trình làm món nộm"),
  [(r"Mô tả quy trình làm món không dùng nhiệt", r"Nêu đủ ba khâu: sơ chế (nguyên liệu và cách xử lí), chế biến (pha nước trộn, trộn), trình bày; kèm yêu cầu cảm quan và an toàn.",
    [(r"Nêu cách làm món nộm su hào cà rốt.", [
      r"#Sơ chế",
      r"Su hào, cà rốt gọt vỏ, rửa sạch, thái sợi; bóp nhẹ với chút muối, vắt ráo. Rau thơm rửa sạch, thái nhỏ; lạc rang giã dập.",
      r"#Chế biến",
      r"Pha nước trộn từ giấm (chanh), đường, nước mắm, tỏi ớt; trộn đều với su hào, cà rốt, để khoảng 10–15 phút cho ngấm.",
      r"#Trình bày",
      r"Cho nộm ra đĩa, rắc rau thơm, lạc rang.",
      r"Vậy món nộm đạt yêu cầu khi rau giòn, ráo nước, vị chua ngọt hài hoà, màu sắc đẹp."])]),
  ]),
 U(r"Bài 21. Chế biến món ăn có sử dụng nhiệt", [
   r"<b>Làm chín bằng nước</b>: <b>luộc</b> (làm chín trong nhiều nước, ví dụ rau luộc, thịt luộc), <b>nấu</b> (phối hợp nguyên liệu động – thực vật, có gia vị, nhiều nước – canh, súp), <b>kho</b> (làm chín mềm trong ít nước, có vị mặn đậm – cá kho, thịt kho).",
   r"<b>Làm chín bằng hơi nước</b>: <b>hấp (đồ)</b> – giữ được nhiều chất dinh dưỡng, món mềm, ẩm (cá hấp, xôi, bánh bao).",
   r"<b>Làm chín bằng nhiệt trực tiếp</b>: <b>nướng</b> (thịt nướng, cá nướng) – thơm, vàng mặt nhưng tránh để cháy đen (sinh chất có hại).",
   r"<b>Làm chín bằng chất béo</b>: <b>rán (chiên)</b> trong nhiều dầu mỡ; <b>xào</b> với ít dầu mỡ, lửa to, đảo nhanh – rau còn xanh, giòn; <b>rang</b> với rất ít hoặc không có dầu.",
   r"<b>Lưu ý dinh dưỡng</b>: vitamin tan trong nước (B, C) dễ mất khi luộc lâu, ngâm lâu; luộc rau nên cho rau vào khi nước sôi, đun vừa chín. Hạn chế món rán nhiều dầu, không dùng lại dầu đã rán nhiều lần.",
  ], S(380, 140, tree("Món ăn dùng nhiệt", [("Nước", "luộc, nấu, kho"), ("Hơi nước", "hấp"), ("Trực tiếp", "nướng"), ("Chất béo", "rán, xào")], W=380, w=86, rw=160),
     cap="Các phương pháp làm chín thực phẩm"),
  [(r"Phân loại phương pháp chế biến", r"Xác định môi trường truyền nhiệt (nước, hơi nước, nhiệt trực tiếp, chất béo) và lượng nước/dầu.",
    [(r"Xếp các món sau vào phương pháp chế biến: rau muống xào tỏi, cá kho tộ, xôi gấc, gà nướng, canh chua, đậu rán.", [
      r"Dùng nước: cá kho tộ (kho), canh chua (nấu).",
      r"Hơi nước: xôi gấc (đồ, hấp).",
      r"Nhiệt trực tiếp: gà nướng.",
      r"Chất béo: rau muống xào tỏi (xào), đậu rán (rán).",
      r"Vậy sáu món thuộc bốn nhóm phương pháp như trên."])]),
   (r"Nêu quy trình một món có dùng nhiệt", r"Trình bày theo sơ chế – chế biến – trình bày, nêu yêu cầu thành phẩm.",
    [(r"Nêu cách làm món rau cải xào.", [
      r"#Sơ chế",
      r"Nhặt rau, rửa sạch, cắt khúc, để ráo; bóc tỏi, đập dập.",
      r"#Chế biến",
      r"Phi thơm tỏi với ít dầu, cho rau vào, đun lửa to, đảo nhanh, nêm gia vị vừa ăn, rau vừa chín tới thì tắt bếp.",
      r"#Trình bày",
      r"Cho rau ra đĩa, có thể rưới nước xốt.",
      r"Vậy rau xào đạt yêu cầu khi chín tới, xanh, giòn, không nát, đậm vị, không ngập dầu."])]),
  ]),
 U(r"Bài 22. Ngành nghề trong lĩnh vực chế biến thực phẩm", [
   r"Các nghề tiêu biểu: <b>đầu bếp</b> (chế biến món ăn ở nhà hàng, khách sạn, bếp ăn tập thể), <b>kĩ sư công nghệ thực phẩm</b> (nghiên cứu, sản xuất, quản lí chất lượng thực phẩm trong nhà máy), <b>kĩ thuật viên</b> kiểm nghiệm thực phẩm, chuyên gia dinh dưỡng.",
   r"<b>Yêu cầu</b>: kiến thức về dinh dưỡng, an toàn thực phẩm; kĩ năng chế biến, trình bày; sức khoẻ tốt (đứng lâu, chịu nóng), không mắc bệnh truyền nhiễm; nhạy cảm vị giác, khứu giác; sáng tạo, cẩn thận, giữ vệ sinh.",
   r"<b>Đào tạo</b>: sơ cấp, trung cấp, cao đẳng nghề kĩ thuật chế biến món ăn; đại học ngành công nghệ thực phẩm, dinh dưỡng.",
   r"<b>Triển vọng</b>: nhu cầu cao do du lịch, dịch vụ ăn uống và công nghiệp thực phẩm phát triển; việc làm đa dạng, có thể tự mở cơ sở kinh doanh.",
  ], S(380, 120, tree("Chế biến thực phẩm", [("Đầu bếp", "nhà hàng"), ("Kĩ sư CNTP", "nhà máy"), ("Kiểm nghiệm", "chất lượng")], W=380, w=116, rw=170),
     cap="Một số nghề trong lĩnh vực chế biến thực phẩm"),
  [(r"Đánh giá sự phù hợp với nghề", r"Đối chiếu sở thích, năng lực, sức khoẻ của bản thân với yêu cầu của nghề; xác định con đường đào tạo.",
    [(r"Bạn Hoa thích nấu ăn, khéo trình bày món, chịu khó nhưng chưa biết học ở đâu. Em hãy tư vấn con đường theo nghề đầu bếp.", [
      r"Sở thích nấu ăn, khéo léo, chịu khó ⇒ phù hợp yêu cầu nghề đầu bếp.",
      r"Sau THCS có thể học trung cấp/cao đẳng nghề kĩ thuật chế biến món ăn (kết hợp học văn hoá).",
      r"Trong khi học cần rèn kiến thức an toàn thực phẩm, dinh dưỡng, giữ sức khoẻ tốt và thực tập ở nhà hàng.",
      r"Vậy Hoa có thể theo học nghề chế biến món ăn ở trường trung cấp hoặc cao đẳng để trở thành đầu bếp."])]),
  ]),
 ]),
]

G = {"9": G9}
