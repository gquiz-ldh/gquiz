# Sổ tay Địa lí 11 (Kết nối tri thức với cuộc sống, GDPT 2018). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Địa lí"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def boxes(items, y=40, w=104, h=46, gap=14, W=360, cls=("s f1", "s f2")):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); tot = n * w + (n - 1) * gap; x = (W - tot) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, cls[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, y0=14, w=106, W=360, rw=160):
    """Sơ đồ cây 1 gốc – nhiều nhánh: kids là list (tiêu đề, dòng phụ)."""
    n = len(kids); out = R(W / 2 - rw / 2, y0, rw, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, (a, b) in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 58, "s") + R(cx - w / 2, y0 + 58, w, 44, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 76, a, "t b") + (T(cx, y0 + 93, b, "t sm") if b else "")
    return out

def hbars(x0, y0, wmax, rows, vmax, bh=18, gap=8, lw=110, unit=""):
    """Biểu đồ thanh ngang: rows là list (nhãn, giá trị); nhãn bên trái, giá trị cuối thanh."""
    out = L(x0 + lw, y0 - 4, x0 + lw, y0 + len(rows) * (bh + gap), "s")
    for i, (lab, v) in enumerate(rows):
        y = y0 + i * (bh + gap); w = wmax * v / vmax
        out += T(x0 + lw - 6, y + bh * 0.7, lab, "t sm", "end") + R(x0 + lw, y, w, bh, "s f1" if i % 2 == 0 else "s f2") + T(x0 + lw + w + 5, y + bh * 0.7, ("%g" % v).replace(".", ",") + unit, "t sm a", "start")
    return out

def lines2(x0, y0, w, h, years, s1, s2, vmax, n1, n2, step=None):
    """Hai đường biểu diễn theo năm (giá trị cùng đơn vị)."""
    out = L(x0, y0, x0 + w, y0, "s") + L(x0, y0, x0, y0 - h - 6, "s")
    step = step or vmax / 4; v = 0
    while v <= vmax + 1e-9:
        y = y0 - h * v / vmax; out += L(x0 - 4, y, x0, y, "s thin") + T(x0 - 7, y + 4, ("%g" % v).replace(".", ","), "t sm", "end"); v += step
    n = len(years); dx = w / (n - 1) if n > 1 else w
    p1 = [(x0 + i * dx, y0 - h * a / vmax) for i, a in enumerate(s1)]; p2 = [(x0 + i * dx, y0 - h * b / vmax) for i, b in enumerate(s2)]
    for i, yv in enumerate(years): out += T(x0 + i * dx, y0 + 15, yv, "t sm")
    out += P(p1, "s a", False) + "".join(D(a, b, "dot a") for a, b in p1) + P(p2, "s d", False) + "".join(D(a, b) for a, b in p2)
    return out, p1, p2

G11 = [
# ======================================================================
CH(r"Chương 1. Sự khác biệt về trình độ phát triển kinh tế – xã hội của các nhóm nước", [
  r"Các nước được chia thành nhóm nước phát triển và nhóm nước đang phát triển dựa vào GNI/người, cơ cấu kinh tế, chỉ số phát triển con người (HDI).",
  r"Hai nhóm nước khác biệt rõ về kinh tế (quy mô, tốc độ tăng trưởng, cơ cấu ngành) và xã hội (dân số, đô thị hoá, giáo dục, y tế, tuổi thọ).",
 ], [
 U(r"Bài 1. Sự khác biệt về trình độ phát triển kinh tế – xã hội của các nhóm nước", [
   r"<b>Tiêu chí phân chia nhóm nước</b>: (1) <b>tổng thu nhập quốc gia bình quân đầu người (GNI/người)</b>; (2) <b>cơ cấu kinh tế</b> theo ngành; (3) <b>chỉ số phát triển con người (HDI)</b>. Trên thế giới có hơn 200 quốc gia và vùng lãnh thổ, được xếp thành <b>nhóm nước phát triển</b> và <b>nhóm nước đang phát triển</b>.",
   r"<b>Ngân hàng Thế giới</b> (WB) chia các nước theo GNI/người (năm tài khoá 2025, dựa trên số liệu năm 2023, phương pháp Atlas, USD): <b>thu nhập thấp</b> ≤ 1 145; <b>trung bình thấp</b> 1 146 – 4 515; <b>trung bình cao</b> 4 516 – 14 005; <b>thu nhập cao</b> &gt; 14 005. Các ngưỡng được điều chỉnh hằng năm. Việt Nam thuộc nhóm <b>thu nhập trung bình thấp</b> (GNI/người năm 2023 khoảng 4 180 USD).",
   r"<b>HDI</b> (do UNDP công bố) tổng hợp ba mặt: <b>sức khoẻ</b> (tuổi thọ trung bình), <b>giáo dục</b> (số năm đi học), <b>thu nhập</b> (GNI/người theo sức mua). Giá trị từ 0 đến 1: <b>rất cao</b> ≥ 0,800; <b>cao</b> 0,700 – 0,799; <b>trung bình</b> 0,550 – 0,699; <b>thấp</b> &lt; 0,550. Năm 2022, HDI của Việt Nam là 0,726 (mức cao). Nước phát triển thường có HDI rất cao; nước đang phát triển có HDI từ thấp đến cao.",
   r"<b>Khác biệt về kinh tế</b>: nước phát triển có quy mô GDP lớn, GNI/người cao, tốc độ tăng trưởng thường chậm và ổn định; cơ cấu kinh tế <b>dịch vụ chiếm tỉ trọng rất cao</b> (thường trên 70% GDP), nông nghiệp rất nhỏ (dưới 2–3%); trình độ khoa học – công nghệ cao, đầu tư ra nước ngoài nhiều. Nước đang phát triển: GNI/người thấp hơn nhiều, tăng trưởng nhanh nhưng chưa ổn định; tỉ trọng nông nghiệp còn đáng kể, đang công nghiệp hoá; phụ thuộc vốn, công nghệ nước ngoài.",
   r"<b>Khác biệt về xã hội</b>: nước phát triển có tỉ lệ gia tăng dân số tự nhiên thấp, <b>dân số già</b>, tỉ lệ dân thành thị cao, tuổi thọ trung bình cao, chất lượng giáo dục – y tế tốt. Nước đang phát triển thường có <b>dân số trẻ</b> hoặc đang chuyển sang cơ cấu vàng, gia tăng dân số còn cao, đô thị hoá nhanh nhưng tự phát, còn nhiều vấn đề nghèo đói, bệnh tật, thất nghiệp. Lưu ý: GNI/người cao chưa chắc là nước phát triển (một số nước xuất khẩu dầu mỏ có GNI/người cao nhưng cơ cấu kinh tế, HDI chưa tương xứng).",
  ], S(420, 186, table(10, 10, [["Tiêu chí", "Nước phát triển", "Nước đang phát triển"], ["GNI/người", "cao", "thấp → trung bình cao"], ["Cơ cấu kinh tế", "dịch vụ &gt; 70%", "nông nghiệp còn lớn"], ["HDI", "rất cao", "thấp → cao"], ["Cơ cấu dân số", "già", "trẻ / đang già hoá"], ["Đô thị hoá", "cao, có kế hoạch", "nhanh, tự phát"]], [110, 140, 150], rh=27), cap="So sánh khái quát hai nhóm nước"),
  [(r"Xếp nhóm thu nhập theo GNI/người", r"So sánh GNI/người (USD, phương pháp Atlas) với các ngưỡng của Ngân hàng Thế giới đúng năm áp dụng: ≤ 1 145 thấp; 1 146 – 4 515 trung bình thấp; 4 516 – 14 005 trung bình cao; &gt; 14 005 cao (năm tài khoá 2025).",
    [(r"Năm 2023, GNI/người (USD) của một số nước: Na Uy khoảng 88 000; Bra-xin khoảng 9 070; Ấn Độ khoảng 2 540; Ê-ti-ô-pi-a khoảng 1 020. Xếp mỗi nước vào nhóm thu nhập theo ngưỡng của WB.", [
      r"Na Uy: 88 000 &gt; 14 005 ⇒ thu nhập cao.",
      r"Bra-xin: 4 516 ≤ 9 070 ≤ 14 005 ⇒ thu nhập trung bình cao.",
      r"Ấn Độ: 1 146 ≤ 2 540 ≤ 4 515 ⇒ thu nhập trung bình thấp.",
      r"Ê-ti-ô-pi-a: 1 020 ≤ 1 145 ⇒ thu nhập thấp.",
      r"Vậy Na Uy – cao; Bra-xin – trung bình cao; Ấn Độ – trung bình thấp; Ê-ti-ô-pi-a – thấp."])]),
   (r"Nhận xét cơ cấu GDP để xác định nhóm nước", r"Đọc tỉ trọng ba khu vực (nông – lâm – thuỷ sản; công nghiệp – xây dựng; dịch vụ). Dịch vụ rất cao, nông nghiệp rất thấp ⇒ đặc trưng nước phát triển; nông nghiệp còn cao, dịch vụ thấp hơn ⇒ nước đang phát triển.",
    [(r"Cơ cấu GDP năm 2022 (%) của nước A: nông nghiệp 1, công nghiệp 18, dịch vụ 81 (gần với Hoa Kỳ); nước B: nông nghiệp 17, công nghiệp 26, dịch vụ 57 (gần với Ấn Độ). Nhận xét.", [
      r"Nước A: dịch vụ chiếm hơn 4/5 GDP, nông nghiệp chỉ khoảng 1% ⇒ nền kinh tế hậu công nghiệp.",
      r"Nước B: nông nghiệp còn gần 1/5 GDP, công nghiệp và dịch vụ đang tăng ⇒ đang công nghiệp hoá.",
      r"Vậy A có cơ cấu đặc trưng của nước phát triển, B có cơ cấu đặc trưng của nước đang phát triển."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 2. Toàn cầu hoá, khu vực hoá kinh tế", [
  r"Toàn cầu hoá kinh tế là quá trình liên kết giữa các quốc gia về thương mại, đầu tư, tài chính, công nghệ… trên phạm vi toàn cầu.",
  r"Khu vực hoá kinh tế là sự liên kết kinh tế giữa các quốc gia trong một khu vực (EU, ASEAN, USMCA, MERCOSUR, APEC…).",
  r"Một số tổ chức quốc tế quan trọng: Liên hợp quốc (UN), Quỹ Tiền tệ Quốc tế (IMF), Tổ chức Thương mại Thế giới (WTO), Diễn đàn Hợp tác kinh tế châu Á – Thái Bình Dương (APEC).",
 ], [
 U(r"Bài 2. Toàn cầu hoá, khu vực hoá kinh tế", [
   r"<b>Toàn cầu hoá kinh tế</b> là quá trình liên kết, phụ thuộc lẫn nhau giữa các nền kinh tế trên thế giới. <b>Nguyên nhân</b>: sự phát triển mạnh của khoa học – công nghệ (đặc biệt giao thông vận tải, thông tin liên lạc, Internet); nhu cầu mở rộng thị trường, tìm nguồn vốn, nguyên liệu, lao động; vai trò của các công ty xuyên quốc gia và các tổ chức quốc tế.",
   r"<b>Biểu hiện</b>: thương mại thế giới phát triển mạnh, hàng rào thuế quan giảm; đầu tư nước ngoài (FDI) tăng nhanh; thị trường tài chính quốc tế mở rộng, liên kết toàn cầu; vai trò ngày càng lớn của các <b>công ty xuyên quốc gia</b>; sản xuất được chia nhỏ thành các công đoạn ở nhiều nước (<b>chuỗi giá trị toàn cầu</b>).",
   r"<b>Hệ quả</b> tích cực: thúc đẩy tăng trưởng, chuyển dịch cơ cấu kinh tế, chuyển giao công nghệ, mở rộng thị trường, tăng hợp tác quốc tế. Tiêu cực: gia tăng khoảng cách giàu – nghèo, cạnh tranh gay gắt, nguy cơ phụ thuộc, khủng hoảng lan nhanh (như khủng hoảng tài chính 2008), ô nhiễm môi trường, ảnh hưởng bản sắc văn hoá.",
   r"<b>Khu vực hoá kinh tế</b>: các nước trong một khu vực liên kết để tăng sức cạnh tranh, khai thác lợi thế gần gũi địa lí, văn hoá. Một số tổ chức: <b>EU</b> (Liên minh châu Âu, 27 thành viên); <b>ASEAN</b>; <b>USMCA</b> (Hiệp định Hoa Kỳ – Mê-hi-cô – Ca-na-đa, hiệu lực từ 1/7/2020, thay NAFTA); <b>MERCOSUR</b> (Thị trường chung Nam Mỹ, 1991); <b>APEC</b> (1989, 21 nền kinh tế).",
   r"<b>Hệ quả của khu vực hoá</b>: tăng trưởng và mở rộng thương mại trong khối, thúc đẩy tự do hoá thương mại – đầu tư, góp phần vào toàn cầu hoá; đồng thời đặt ra vấn đề tự chủ kinh tế, chủ quyền quốc gia. Đối với Việt Nam: toàn cầu hoá mở ra cơ hội thu hút vốn, công nghệ, xuất khẩu; thách thức là cạnh tranh, yêu cầu chất lượng nguồn nhân lực.",
  ], S(420, 170, tree("Toàn cầu hoá kinh tế", [("Thương mại", "tự do hoá"), ("Đầu tư", "FDI tăng"), ("Tài chính", "liên kết"), ("Công ty", "xuyên quốc gia")], w=94, W=420, rw=190), T(210, 160, "Nguyên nhân sâu xa: tiến bộ khoa học – công nghệ, nhu cầu mở rộng thị trường", "t sm g"), cap="Các biểu hiện chủ yếu của toàn cầu hoá kinh tế"),
  [(r"Phân biệt biểu hiện, hệ quả của toàn cầu hoá", r"Biểu hiện = hiện tượng đang diễn ra (thương mại, đầu tư, tài chính, công ty xuyên quốc gia). Hệ quả = tác động do quá trình đó gây ra, gồm tích cực và tiêu cực.",
    [(r"Cho các nhận định: (a) Một chiếc điện thoại được thiết kế ở Hoa Kỳ, linh kiện từ Hàn Quốc, Nhật Bản, lắp ráp ở Việt Nam; (b) Khoảng cách giàu nghèo giữa các nước tăng; (c) Khủng hoảng tài chính 2008 lan ra toàn thế giới. Xếp loại các nhận định.", [
      r"(a) mô tả việc sản xuất chia công đoạn ở nhiều nước ⇒ biểu hiện (chuỗi giá trị toàn cầu, vai trò công ty xuyên quốc gia).",
      r"(b) là tác động tiêu cực ⇒ hệ quả.",
      r"(c) cho thấy các nền kinh tế phụ thuộc lẫn nhau nên khủng hoảng lan nhanh ⇒ hệ quả tiêu cực.",
      r"Vậy (a) là biểu hiện; (b), (c) là hệ quả tiêu cực của toàn cầu hoá."])]),
  ]),
 U(r"Bài 3. Một số tổ chức khu vực và quốc tế. Thực hành tìm hiểu toàn cầu hoá, khu vực hoá", [
   r"<b>Liên hợp quốc (UN)</b>: thành lập ngày 24/10/1945, trụ sở ở Niu Oóc (Hoa Kỳ), có 193 quốc gia thành viên. Mục đích: duy trì hoà bình, an ninh quốc tế; phát triển quan hệ hữu nghị; hợp tác giải quyết các vấn đề kinh tế, xã hội, văn hoá, nhân đạo. Các cơ quan, tổ chức liên quan: UNESCO, UNICEF, WHO, FAO, UNDP… Việt Nam gia nhập năm 1977.",
   r"<b>Quỹ Tiền tệ Quốc tế (IMF)</b>: ra đời theo Hội nghị Bret-tơn Út (1944), hoạt động từ năm 1945, trụ sở ở Oa-sinh-tơn; có 190 thành viên (2024). Chức năng: giám sát hệ thống tiền tệ quốc tế, hỗ trợ tài chính cho các nước gặp khó khăn về cán cân thanh toán, hỗ trợ kĩ thuật. Việt Nam là thành viên (kế thừa ghế từ năm 1976).",
   r"<b>Tổ chức Thương mại Thế giới (WTO)</b>: thành lập ngày 1/1/1995 (kế tục GATT 1947), trụ sở ở Giơ-ne-vơ (Thuỵ Sĩ); 166 thành viên (2024). Chức năng: quản lí các hiệp định thương mại, là diễn đàn đàm phán, giải quyết tranh chấp thương mại, giám sát chính sách thương mại. Việt Nam là thành viên thứ 150 (ngày 11/1/2007).",
   r"<b>APEC</b> (Diễn đàn Hợp tác kinh tế châu Á – Thái Bình Dương): thành lập năm 1989, 21 nền kinh tế thành viên; Việt Nam gia nhập năm 1998, đăng cai năm 2006 và 2017 (tổ chức lại năm 2027). Mục tiêu: thúc đẩy tự do hoá thương mại, đầu tư, hợp tác kinh tế – kĩ thuật trong khu vực.",
   r"<b>Thực hành</b>: sưu tầm tài liệu, số liệu (tỉ trọng xuất khẩu trong GDP, vốn FDI, các hiệp định thương mại tự do) để chứng minh toàn cầu hoá, khu vực hoá. Ví dụ Việt Nam đã tham gia khoảng 16–17 hiệp định thương mại tự do (FTA), trong đó có CPTPP (2018), EVFTA (hiệu lực 2020), RCEP (2022).",
  ], S(420, 172, table(10, 10, [["Tổ chức", "Thành lập", "Thành viên", "Việt Nam"], ["Liên hợp quốc (UN)", "1945", "193", "1977"], ["IMF", "1945", "190", "1976"], ["WTO", "1995", "166", "2007"], ["APEC", "1989", "21", "1998"], ["ASEAN", "1967", "11", "1995"]], [130, 90, 90, 90], rh=26), cap="Một số tổ chức khu vực và quốc tế (số thành viên năm 2024–2025)"),
  [(r"Nêu tổ chức phù hợp với chức năng", r"Nhớ từ khoá: hoà bình – an ninh ⇒ UN; tiền tệ, cán cân thanh toán ⇒ IMF; thương mại, giải quyết tranh chấp thương mại ⇒ WTO; liên kết châu Á – Thái Bình Dương ⇒ APEC.",
    [(r"Tổ chức nào phù hợp: (1) xử lí tranh chấp về thuế chống bán phá giá giữa hai nước; (2) cho một nước vay khi khủng hoảng cán cân thanh toán; (3) triển khai lực lượng gìn giữ hoà bình?", [
      r"(1) Tranh chấp thương mại ⇒ cơ chế giải quyết tranh chấp của WTO.",
      r"(2) Hỗ trợ cán cân thanh toán ⇒ IMF.",
      r"(3) Gìn giữ hoà bình ⇒ Liên hợp quốc (Hội đồng Bảo an).",
      r"Vậy (1) WTO, (2) IMF, (3) UN."])]),
   (r"Tính tỉ lệ thể hiện mức độ hội nhập", r"Độ mở thương mại = (xuất khẩu + nhập khẩu) / GDP × 100%. Tỉ lệ càng cao, nền kinh tế càng hội nhập sâu (và càng chịu ảnh hưởng từ bên ngoài).",
    [(r"Năm 2023, Việt Nam có tổng kim ngạch xuất nhập khẩu khoảng 683 tỉ USD, GDP khoảng 430 tỉ USD. Tính độ mở thương mại và nhận xét.", [
      r"Độ mở = $\dfrac{683}{430} \times 100\% \approx 159\%$.",
      r"Tỉ lệ vượt 100% ⇒ thương mại quốc tế có vai trò rất lớn, nền kinh tế hội nhập sâu vào toàn cầu hoá.",
      r"Vậy độ mở thương mại khoảng 159%, cho thấy Việt Nam là nền kinh tế có độ mở rất cao."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 3. Một số vấn đề an ninh toàn cầu", [
  r"An ninh toàn cầu là sự bảo đảm trật tự, ổn định, an toàn cho toàn thế giới; gồm an ninh truyền thống (quân sự, chiến tranh) và an ninh phi truyền thống.",
  r"Các vấn đề nổi bật: an ninh lương thực, an ninh năng lượng, an ninh nguồn nước, an ninh mạng; bảo vệ hoà bình là nhiệm vụ của mọi quốc gia.",
 ], [
 U(r"Bài 5. Một số vấn đề an ninh toàn cầu", [
   r"<b>An ninh toàn cầu</b> là sự bảo đảm trật tự, ổn định, an toàn cho các quốc gia và toàn thế giới. <b>An ninh truyền thống</b> gắn với quân sự, chủ quyền lãnh thổ, chiến tranh. <b>An ninh phi truyền thống</b>: các mối đe doạ không do quân sự gây ra như biến đổi khí hậu, dịch bệnh, khủng bố, tội phạm xuyên quốc gia, an ninh lương thực, năng lượng, nguồn nước, an ninh mạng.",
   r"<b>An ninh lương thực</b>: mọi người ở mọi lúc đều tiếp cận được đủ lương thực an toàn, dinh dưỡng. Thách thức: dân số tăng (khoảng 8 tỉ người từ tháng 11/2022), biến đổi khí hậu, xung đột, giá lương thực biến động; năm 2023 có khoảng 733 triệu người bị đói (FAO). <b>An ninh năng lượng</b>: bảo đảm nguồn cung năng lượng đầy đủ, ổn định, giá hợp lí; thách thức là nhiên liệu hoá thạch cạn kiệt, phân bố không đều, xung đột làm giá dầu khí biến động.",
   r"<b>An ninh nguồn nước</b>: bảo đảm nước sạch cho sinh hoạt, sản xuất. Khoảng 2,2 tỉ người chưa được tiếp cận nước uống an toàn (WHO/UNICEF, 2022); tranh chấp nguồn nước trên các sông quốc tế (sông Nin, Mê Công…). <b>An ninh mạng</b>: bảo vệ hệ thống thông tin, dữ liệu trước tấn công mạng, lừa đảo, đánh cắp dữ liệu; ảnh hưởng đến kinh tế, quốc phòng.",
   r"<b>Bảo vệ hoà bình</b>: xung đột vũ trang, chạy đua vũ trang, khủng bố đe doạ an ninh thế giới. Giải pháp: tôn trọng luật pháp quốc tế, giải quyết tranh chấp bằng biện pháp hoà bình, hợp tác quốc tế qua Liên hợp quốc; mỗi quốc gia và mỗi cá nhân đều có trách nhiệm. Việt Nam tham gia lực lượng gìn giữ hoà bình của Liên hợp quốc từ năm 2014.",
  ], S(420, 160, tree("An ninh phi truyền thống", [("Lương thực", "đủ ăn, an toàn"), ("Năng lượng", "nguồn cung"), ("Nguồn nước", "nước sạch"), ("An ninh mạng", "dữ liệu, hạ tầng")], w=96, W=420, rw=190), T(210, 150, "+ biến đổi khí hậu, dịch bệnh, khủng bố, tội phạm xuyên quốc gia…", "t sm g"), cap="Một số vấn đề an ninh toàn cầu phi truyền thống"),
  [(r"Nhận diện vấn đề an ninh và đề xuất giải pháp", r"Xác định nguồn đe doạ (lương thực, năng lượng, nước, mạng, quân sự) ⇒ xếp loại truyền thống/phi truyền thống ⇒ nêu giải pháp ở cấp quốc gia và hợp tác quốc tế.",
    [(r"Xung đột ở một khu vực xuất khẩu lúa mì, dầu khí lớn khiến giá lương thực, năng lượng thế giới tăng mạnh (năm 2022). Đây là vấn đề an ninh gì? Nêu giải pháp cho các nước nhập khẩu.", [
      r"Nguồn cung lúa mì và dầu khí bị gián đoạn ⇒ ảnh hưởng an ninh lương thực và an ninh năng lượng (phi truyền thống), xuất phát từ xung đột (truyền thống).",
      r"Giải pháp: đa dạng hoá nguồn nhập khẩu, dự trữ chiến lược, tăng sản xuất trong nước, phát triển năng lượng tái tạo, tiết kiệm năng lượng.",
      r"Vậy đây là vấn đề an ninh lương thực và năng lượng; cần đa dạng nguồn cung, tự chủ sản xuất và hợp tác quốc tế."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 4. Nền kinh tế tri thức", [
  r"Kinh tế tri thức là nền kinh tế trong đó sản xuất, phổ biến và sử dụng tri thức giữ vai trò quyết định đối với tăng trưởng.",
  r"Đặc điểm: dịch vụ chiếm ưu thế, lao động tri thức đông, công nghệ cao và công nghệ thông tin phát triển, giáo dục giữ vai trò then chốt.",
 ], [
 U(r"Bài 6. Thực hành: Viết báo cáo về nền kinh tế tri thức", [
   r"<b>Nền kinh tế tri thức</b> là nền kinh tế trong đó <b>sự sản xuất, phổ biến và sử dụng tri thức</b> giữ vai trò quyết định nhất đối với sự phát triển kinh tế, tạo ra của cải và nâng cao chất lượng cuộc sống. Nó hình thành nhờ cuộc cách mạng khoa học – công nghệ hiện đại, đặc biệt là cách mạng công nghiệp lần thứ tư (trí tuệ nhân tạo, Internet vạn vật, dữ liệu lớn…).",
   r"<b>Đặc điểm</b>: (1) cơ cấu kinh tế: <b>dịch vụ là chủ yếu</b>, các ngành dựa vào tri thức, công nghệ cao (phần mềm, tài chính, viễn thông, công nghệ sinh học) chiếm tỉ trọng lớn; (2) lao động: <b>công nhân tri thức</b> chiếm đa số; (3) sản xuất: công nghệ cao, tự động hoá; (4) <b>giáo dục, nghiên cứu và phát triển (R&amp;D)</b> có vai trò rất lớn; (5) công nghệ thông tin được ứng dụng rộng khắp.",
   r"<b>So sánh</b>: kinh tế nông nghiệp dựa vào đất đai và sức lao động; kinh tế công nghiệp dựa vào máy móc, vốn, nguyên liệu; kinh tế tri thức dựa vào tri thức, thông tin, sáng tạo. Các nước có nền kinh tế tri thức phát triển: Hoa Kỳ, Thuỵ Điển, Phần Lan, Xin-ga-po, Hàn Quốc, Nhật Bản… (thường có chi tiêu R&amp;D trên 3% GDP).",
   r"<b>Cách viết báo cáo</b>: (1) tên báo cáo; (2) khái niệm nền kinh tế tri thức; (3) đặc điểm (cơ cấu kinh tế, lao động, công nghệ, giáo dục); (4) ví dụ một quốc gia tiêu biểu với số liệu; (5) liên hệ Việt Nam (chuyển đổi số, đổi mới sáng tạo); (6) nguồn tài liệu.",
  ], S(420, 120, boxes([("Nông nghiệp", "đất, sức người"), ("Công nghiệp", "máy móc, vốn"), ("Tri thức", "tri thức, R&amp;D")], y=24, w=118, h=50, gap=22, W=420), T(210, 102, "Yếu tố quyết định tăng trưởng thay đổi qua các nền kinh tế", "t sm g"), cap="Từ kinh tế nông nghiệp đến kinh tế tri thức"),
  [(r"Nhận biết dấu hiệu kinh tế tri thức", r"Đối chiếu các chỉ tiêu: tỉ trọng dịch vụ, tỉ lệ lao động tri thức, chi tiêu R&amp;D (% GDP), mức độ ứng dụng công nghệ thông tin, chất lượng giáo dục.",
    [(r"Nước X có dịch vụ chiếm 78% GDP, chi tiêu R&amp;D 3,4% GDP, phần lớn lao động có trình độ đại học, xuất khẩu chủ yếu phần mềm, thiết bị công nghệ cao. Nước Y có nông nghiệp chiếm 25% GDP, R&amp;D 0,3% GDP. Nước nào gần với nền kinh tế tri thức?", [
      r"Nước X: dịch vụ chiếm ưu thế, đầu tư R&amp;D cao (&gt; 3%), lao động tri thức đông, sản phẩm dựa vào công nghệ cao.",
      r"Nước Y: nông nghiệp còn lớn, đầu tư nghiên cứu rất thấp ⇒ còn ở giai đoạn kinh tế nông nghiệp – công nghiệp.",
      r"Vậy nước X mang các đặc điểm của nền kinh tế tri thức."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 5. Khu vực Mỹ La-tinh", [
  r"Mỹ La-tinh gồm Mê-hi-cô, eo đất Trung Mỹ, quần đảo Ca-ri-bê và Nam Mỹ; giàu tài nguyên khoáng sản, đất, rừng, nước.",
  r"Dân cư đa dạng nguồn gốc, đô thị hoá rất cao nhưng tự phát; kinh tế tăng trưởng không ổn định, chênh lệch giàu nghèo lớn.",
  r"Bra-xin là quốc gia lớn nhất, nền kinh tế lớn nhất khu vực.",
 ], [
 U(r"Bài 7. Vị trí địa lí, điều kiện tự nhiên, dân cư, xã hội và kinh tế khu vực Mỹ La-tinh", [
   r"<b>Vị trí, phạm vi</b>: Mỹ La-tinh nằm ở phía tây bán cầu, trải dài từ khoảng vĩ độ 32°B đến 56°N; giáp Thái Bình Dương, Đại Tây Dương, biển Ca-ri-bê; gồm 33 quốc gia và một số vùng lãnh thổ, diện tích khoảng 20 triệu km². Gọi là “La-tinh” vì phần lớn các nước từng là thuộc địa của Tây Ban Nha, Bồ Đào Nha, dùng ngôn ngữ gốc La-tinh.",
   r"<b>Tự nhiên</b>: phía tây là hệ thống núi trẻ <b>An-đét</b> cao, đồ sộ (đỉnh A-côn-ca-goa 6 961 m), giàu khoáng sản kim loại màu; ở giữa và phía đông là các đồng bằng rộng (<b>A-ma-dôn</b> – lớn nhất thế giới, La Pla-ta, Pam-pa) và các sơn nguyên (Bra-xin, Guy-a-na). Khí hậu chủ yếu xích đạo, nhiệt đới; sông A-ma-dôn có lưu lượng lớn nhất thế giới; rừng A-ma-dôn là “lá phổi xanh” của Trái Đất. Khoáng sản: đồng (Chi-lê, Pê-ru), quặng sắt (Bra-xin), dầu mỏ (Vê-nê-xu-ê-la, Mê-hi-cô), bạc, thiếc…",
   r"<b>Dân cư, xã hội</b>: dân số khoảng 660 triệu người (2023); gồm người bản địa (Anh-điêng), người gốc Âu, gốc Phi và đông nhất là người lai. Tỉ lệ dân thành thị rất cao, khoảng 81% (2022), nhưng <b>đô thị hoá tự phát</b>: dân nghèo nông thôn đổ vào thành phố, hình thành khu ổ chuột; có nhiều siêu đô thị (Mê-hi-cô Xi-ti, Xao Pao-lô, Bu-ê-nốt Ai-rét, Ri-ô đê Gia-nê-rô). <b>Bất bình đẳng thu nhập</b> thuộc loại cao nhất thế giới.",
   r"<b>Kinh tế</b>: tốc độ tăng trưởng <b>không ổn định</b>, nhiều thời kì khủng hoảng, nợ nước ngoài lớn, lạm phát cao ở một số nước. Nguyên nhân: tình hình chính trị thiếu ổn định, phụ thuộc vốn nước ngoài, xuất khẩu chủ yếu nguyên liệu thô (khoáng sản, nông sản) nên chịu tác động mạnh của giá thế giới. Nông sản nổi bật: cà phê, mía, chuối, đậu tương, thịt bò. Một số nước công nghiệp mới: Bra-xin, Mê-hi-cô, Ác-hen-ti-na.",
   r"Lưu ý: diện tích rừng A-ma-dôn bị thu hẹp do khai thác gỗ, mở rộng đồng cỏ, trồng đậu tương ⇒ ảnh hưởng khí hậu toàn cầu và đa dạng sinh học.",
  ], S(400, 252,
     P([(150, 20), (200, 16), (240, 30), (290, 48), (332, 72), (336, 96), (305, 138), (268, 168), (242, 186), (222, 206), (204, 236), (188, 244), (182, 205), (176, 152), (164, 112), (140, 86), (130, 56)], "s f1"),
     P([(152, 26), (142, 66), (168, 116), (180, 180), (190, 238)], "s a", False),
     T(74, 120, "Dãy An-đét", "t b", "middle"), Ar(104, 116, 158, 108, "s thin"),
     T(220, 66, "ĐB A-ma-dôn", "t sm b"), T(286, 116, "SN Bra-xin", "t sm b"), T(222, 182, "Pam-pa", "t sm b"),
     T(60, 40, "Thái Bình Dương", "t sm it"), T(345, 200, "Đại Tây Dương", "t sm it"),
     cap="Lược đồ đơn giản: địa hình Nam Mỹ (phần lớn diện tích Mỹ La-tinh)"),
  [(r"Giải thích đặc điểm kinh tế – xã hội Mỹ La-tinh", r"Kết nối nguyên nhân: lịch sử thuộc địa ⇒ ruộng đất tập trung trong tay đại điền chủ; xuất khẩu nguyên liệu thô ⇒ phụ thuộc giá thế giới; vay nợ ⇒ nợ lớn; chính trị bất ổn ⇒ tăng trưởng thất thường.",
    [(r"Vì sao Mỹ La-tinh có tỉ lệ dân thành thị rất cao (khoảng 81%) nhưng đời sống nhiều người dân đô thị vẫn khó khăn?", [
      r"Ở nông thôn, ruộng đất tập trung vào số ít đại điền chủ, nhiều nông dân không có đất ⇒ di cư ồ ạt vào thành phố.",
      r"Quá trình này diễn ra nhanh hơn tốc độ công nghiệp hoá ⇒ thiếu việc làm, nhà ở, hạ tầng ⇒ hình thành khu ổ chuột.",
      r"Vậy đô thị hoá ở Mỹ La-tinh là đô thị hoá tự phát, “đô thị hoá quá mức”, không gắn với phát triển kinh tế nên chất lượng sống đô thị thấp."])]),
  ]),
 U(r"Bài 8. Thực hành: Viết báo cáo về tình hình phát triển kinh tế – xã hội ở Cộng hoà Liên bang Bra-xin", [
   r"<b>Khái quát</b>: Bra-xin có diện tích khoảng 8,5 triệu km² (lớn thứ 5 thế giới), dân số khoảng 203 triệu người (điều tra năm 2022), thủ đô Bra-xi-li-a, ngôn ngữ chính thức tiếng Bồ Đào Nha. Phần lớn lãnh thổ thuộc vùng nhiệt đới, có rừng A-ma-dôn, sơn nguyên Bra-xin, nguồn thuỷ năng và quặng sắt rất lớn.",
   r"<b>Kinh tế</b>: GDP năm 2023 khoảng 2,17 nghìn tỉ USD, thuộc nhóm 10 nền kinh tế lớn nhất thế giới; là thành viên BRICS, MERCOSUR. Cơ cấu: dịch vụ chiếm gần 60% GDP. Nông nghiệp hiện đại, quy mô lớn: Bra-xin đứng <b>đầu thế giới về sản lượng và xuất khẩu cà phê, đậu tương, đường mía</b>, xuất khẩu thịt bò, thịt gà hàng đầu. Công nghiệp: khai thác quặng sắt, dầu mỏ ngoài khơi, luyện kim, ô tô, chế tạo máy bay, nhiên liệu sinh học (ethanol từ mía).",
   r"<b>Xã hội</b>: tỉ lệ dân thành thị khoảng 87%; chênh lệch giàu nghèo lớn, tội phạm, khu ổ chuột (favela) ở các thành phố lớn; chênh lệch vùng: Đông Nam (Xao Pao-lô, Ri-ô đê Gia-nê-rô) phát triển nhất, Đông Bắc và vùng A-ma-dôn còn khó khăn.",
   r"<b>Dàn ý báo cáo</b>: (1) giới thiệu chung; (2) tình hình kinh tế: quy mô, tốc độ tăng trưởng, cơ cấu, các ngành nổi bật (dùng bảng/biểu đồ); (3) tình hình xã hội: dân số, đô thị hoá, HDI, bất bình đẳng; (4) nhận xét – kết luận: thế mạnh và thách thức.",
  ], S(420, 176, table(10, 10, [["Chỉ tiêu (Bra-xin)", "Giá trị", "Năm"], ["Diện tích", "≈ 8,5 triệu km²", "–"], ["Dân số", "≈ 203 triệu người", "2022"], ["GDP", "≈ 2,17 nghìn tỉ USD", "2023"], ["Dân thành thị", "≈ 87%", "2022"], ["Thế mạnh", "cà phê, đậu tương, quặng sắt", "–"]], [130, 210, 60], rh=26), cap="Một số chỉ tiêu cơ bản của Bra-xin"),
  [(r"Lập dàn ý và nhận xét số liệu cho báo cáo quốc gia", r"Chọn chỉ tiêu ⇒ đọc xu hướng (tăng/giảm, nhanh/chậm, ổn định hay không) ⇒ giải thích bằng điều kiện tự nhiên, chính sách, thị trường thế giới ⇒ kết luận.",
    [(r"Tốc độ tăng GDP của Bra-xin (%): 2010: 7,5; 2015: −3,5; 2020: −3,3; 2021: 4,8; 2023: 2,9. Nhận xét.", [
      r"Tốc độ tăng trưởng dao động mạnh: có năm tăng cao (7,5%), có năm tăng trưởng âm (2015, 2020).",
      r"Nguyên nhân: phụ thuộc giá hàng hoá xuất khẩu (khoáng sản, nông sản), khủng hoảng chính trị (2015–2016), đại dịch COVID-19 (2020).",
      r"Vậy kinh tế Bra-xin tăng trưởng không ổn định – đặc điểm chung của nhiều nước Mỹ La-tinh."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 6. Liên minh châu Âu (EU)", [
  r"EU là liên kết kinh tế – chính trị khu vực lớn nhất thế giới, hiện có 27 thành viên; thị trường chung với bốn tự do lưu thông; đồng tiền chung ơ-rô.",
  r"EU là trung tâm kinh tế, thương mại hàng đầu thế giới; CHLB Đức là nền kinh tế lớn nhất EU.",
 ], [
 U(r"Bài 9. Liên minh châu Âu – một liên kết kinh tế khu vực lớn", [
   r"<b>Quá trình hình thành</b>: 1951 – Cộng đồng Than và Thép châu Âu; 1957 – Hiệp ước Rô-ma lập Cộng đồng Kinh tế châu Âu (EEC) với 6 nước sáng lập (Pháp, CHLB Đức, I-ta-li-a, Bỉ, Hà Lan, Lúc-xăm-bua); 1967 – hợp nhất thành Cộng đồng châu Âu (EC); Hiệp ước Ma-xtrích (kí 1992) có hiệu lực từ 1/11/1993, đổi tên thành <b>Liên minh châu Âu (EU)</b>. Các lần mở rộng: 1973, 1981, 1986, 1995, 2004 (thêm 10 nước), 2007, 2013 ⇒ 28 nước; Anh rời EU ngày 31/1/2020 ⇒ còn <b>27 thành viên</b>.",
   r"<b>Thị trường chung châu Âu</b> (từ 1/1/1993) với <b>bốn mặt tự do lưu thông</b>: <b>con người</b>, <b>hàng hoá</b>, <b>dịch vụ</b>, <b>tiền vốn</b>. Hiệp ước Sen-gen bỏ kiểm soát biên giới giữa các nước tham gia. <b>Đồng ơ-rô</b> (euro) đưa vào giao dịch từ 1/1/1999, tiền mặt lưu hành từ 1/1/2002; khu vực đồng ơ-rô có 20 nước (từ 2023), Bun-ga-ri gia nhập ngày 1/1/2026 thành nước thứ 21.",
   r"<b>Cơ quan chính</b>: Hội đồng châu Âu (nguyên thủ, người đứng đầu chính phủ – định hướng), Nghị viện châu Âu, Hội đồng Liên minh châu Âu (Hội đồng bộ trưởng), Uỷ ban châu Âu (cơ quan điều hành), Toà án Công lí châu Âu, Ngân hàng Trung ương châu Âu.",
   r"<b>Vị thế</b>: dân số khoảng 448 triệu người (2023), GDP khoảng 18,3 nghìn tỉ USD (2023) – một trong ba trung tâm kinh tế lớn nhất thế giới (cùng Hoa Kỳ, Trung Quốc); là khối thương mại hàng đầu, nhà đầu tư và nhà tài trợ viện trợ phát triển lớn. Quan hệ với Việt Nam: thiết lập quan hệ năm 1990; Hiệp định thương mại tự do Việt Nam – EU (EVFTA) có hiệu lực từ 1/8/2020; EU là một trong những thị trường xuất khẩu lớn nhất của Việt Nam.",
  ], S(420, 200, bars(30, 160, 380, 120, [6, 9, 10, 12, 15, 25, 27, 28, 27], ["1957", "1973", "1981", "1986", "1995", "2004", "2007", "2013", "2020"], vmax=28, gap=10), T(220, 192, "Số nước thành viên EEC/EC/EU qua các mốc", "t sm"), cap="Quá trình mở rộng của Liên minh châu Âu"),
  [(r"Nêu ví dụ về bốn mặt tự do lưu thông", r"Xác định đối tượng di chuyển: người (đi lại, cư trú, làm việc), hàng hoá (không thuế quan nội khối), dịch vụ (ngân hàng, bảo hiểm, vận tải hoạt động khắp EU), tiền vốn (chuyển tiền, đầu tư không hạn chế).",
    [(r"Xếp các ví dụ: (1) một kĩ sư Ba Lan sang Hà Lan làm việc; (2) ngân hàng Pháp mở chi nhánh ở Bồ Đào Nha; (3) rượu vang I-ta-li-a bán sang Đức không chịu thuế; (4) người Đức mua cổ phiếu công ty Tây Ban Nha.", [
      r"(1) tự do di chuyển của con người.",
      r"(2) tự do lưu thông dịch vụ.",
      r"(3) tự do lưu thông hàng hoá.",
      r"(4) tự do lưu thông tiền vốn.",
      r"Vậy (1) con người, (2) dịch vụ, (3) hàng hoá, (4) tiền vốn."])]),
  ]),
 U(r"Bài 10. Thực hành: Viết báo cáo về Cộng hoà Liên bang Đức", [
   r"<b>Khái quát</b>: Đức nằm ở trung tâm châu Âu, diện tích khoảng 357 600 km², dân số khoảng 84,5 triệu người (2023) – đông nhất EU; thủ đô Béc-lin; tái thống nhất ngày 3/10/1990. Dân số già, tỉ lệ sinh thấp, nhiều người nhập cư.",
   r"<b>Kinh tế</b>: GDP năm 2023 khoảng 4,5 nghìn tỉ USD – <b>lớn nhất EU</b>, thứ 3 thế giới (sau Hoa Kỳ, Trung Quốc). Dịch vụ chiếm gần 70% GDP; công nghiệp chế biến hiện đại, nổi tiếng về <b>ô tô, cơ khí chế tạo, hoá chất, điện – điện tử</b>; là một trong ba nước xuất khẩu hàng hoá lớn nhất thế giới. Nông nghiệp hiện đại, năng suất cao nhưng chỉ chiếm khoảng 1% GDP.",
   r"<b>Thách thức</b>: già hoá dân số, thiếu lao động; phụ thuộc nhập khẩu năng lượng; chuyển đổi năng lượng (đóng cửa nhà máy điện hạt nhân cuối cùng năm 2023, tăng điện gió, điện mặt trời).",
   r"<b>Dàn ý</b>: (1) giới thiệu; (2) vị thế kinh tế của Đức trong EU (so sánh GDP, xuất khẩu); (3) các ngành công nghiệp mũi nhọn; (4) quan hệ với Việt Nam (đối tác chiến lược từ năm 2011); (5) kết luận.",
  ], S(420, 176, hbars(10, 18, 220, [("Đức", 4.5), ("Pháp", 3.0), ("I-ta-li-a", 2.3), ("Tây Ban Nha", 1.6), ("Hà Lan", 1.1)], 4.5, bh=18, gap=8, lw=100), T(210, 168, "GDP năm 2023 (nghìn tỉ USD, làm tròn) – Ngân hàng Thế giới", "t sm"), cap="Năm nền kinh tế lớn nhất EU năm 2023"),
  [(r"Tính tỉ trọng của một nước trong EU", r"Tỉ trọng (%) = giá trị của nước / giá trị toàn khối × 100%.",
    [(r"Năm 2023, GDP của Đức khoảng 4,5 nghìn tỉ USD, của EU khoảng 18,3 nghìn tỉ USD. Tính tỉ trọng GDP của Đức trong EU.", [
      r"Tỉ trọng $= \dfrac{4{,}5}{18{,}3} \times 100\% \approx 24{,}6\%$.",
      r"Đức chỉ chiếm khoảng 19% dân số EU (84,5/448) nhưng tạo ra gần 1/4 GDP.",
      r"Vậy GDP của Đức chiếm khoảng 24,6% GDP EU – đầu tàu kinh tế của khối."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 7. Khu vực Đông Nam Á và Hiệp hội các quốc gia Đông Nam Á (ASEAN)", [
  r"Đông Nam Á gồm hai bộ phận: Đông Nam Á lục địa và Đông Nam Á hải đảo; vị trí cầu nối giữa Ấn Độ Dương và Thái Bình Dương, giữa lục địa Á – Âu và Ô-xtrây-li-a.",
  r"Dân số đông, trẻ, đa dân tộc, đa tôn giáo; kinh tế tăng trưởng khá nhanh, cơ cấu chuyển dịch theo hướng công nghiệp hoá.",
  r"ASEAN thành lập năm 1967, hướng tới Cộng đồng ASEAN với ba trụ cột: chính trị – an ninh, kinh tế, văn hoá – xã hội.",
 ], [
 U(r"Bài 11. Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội khu vực Đông Nam Á", [
   r"<b>Vị trí, phạm vi</b>: Đông Nam Á nằm ở phía đông nam châu Á, khoảng từ 28°B đến 10°N, diện tích khoảng 4,5 triệu km², gồm 11 quốc gia. <b>Đông Nam Á lục địa</b>: Việt Nam, Lào, Cam-pu-chia, Thái Lan, Mi-an-ma (và phần bán đảo của Ma-lai-xi-a). <b>Đông Nam Á hải đảo</b>: In-đô-nê-xi-a, Phi-líp-pin, Xin-ga-po, Bru-nây, Đông Ti-mo, Ma-lai-xi-a. Khu vực là cầu nối giữa Thái Bình Dương – Ấn Độ Dương, có eo biển Ma-lắc-ca – tuyến hàng hải quan trọng bậc nhất thế giới.",
   r"<b>Tự nhiên Đông Nam Á lục địa</b>: địa hình bị chia cắt, nhiều núi chạy hướng bắc – nam, tây bắc – đông nam; các đồng bằng phù sa màu mỡ ở hạ lưu sông lớn (Mê Công, Mê Nam, I-ra-oa-đi, Hồng). Khí hậu <b>nhiệt đới gió mùa</b>. <b>Đông Nam Á hải đảo</b>: nhiều đảo, quần đảo, núi lửa, động đất (nằm ở nơi tiếp giáp các mảng kiến tạo); khí hậu <b>xích đạo</b> và nhiệt đới gió mùa; đồng bằng nhỏ hẹp ven biển.",
   r"<b>Tài nguyên</b>: đất phù sa và đất đỏ badan thuận lợi trồng lúa, cây công nghiệp; rừng nhiệt đới, biển giàu hải sản; khoáng sản: dầu khí (In-đô-nê-xi-a, Ma-lai-xi-a, Bru-nây, Việt Nam), thiếc, than. Khó khăn: bão, lũ, động đất, sóng thần, núi lửa.",
   r"<b>Dân cư, xã hội</b>: dân số khoảng 685 triệu người (2023), đông nhất là In-đô-nê-xi-a (khoảng 278 triệu). Cơ cấu dân số trẻ đang chuyển sang già hoá (Thái Lan, Xin-ga-po đã già hoá). Nhiều dân tộc, nhiều tôn giáo: Phật giáo (Thái Lan, Mi-an-ma, Lào, Cam-pu-chia), Hồi giáo (In-đô-nê-xi-a – nước có số tín đồ Hồi giáo đông nhất thế giới, Ma-lai-xi-a, Bru-nây), Công giáo (Phi-líp-pin, Đông Ti-mo). Nền văn hoá có nhiều nét tương đồng (văn minh lúa nước) – cơ sở để hợp tác.",
  ], S(420, 160, tree("Đông Nam Á (11 quốc gia)", [("Lục địa", "nhiệt đới gió mùa"), ("Hải đảo", "xích đạo, núi lửa")], w=170, W=420, rw=210), T(105, 148, "VN, Lào, CPC, Thái Lan, Mi-an-ma", "t sm g"), T(315, 148, "In-đô, Phi-líp-pin, Xin-ga-po, ...", "t sm g"), cap="Hai bộ phận của khu vực Đông Nam Á"),
  [(r"So sánh tự nhiên hai bộ phận Đông Nam Á", r"So sánh lần lượt: địa hình, khí hậu, sông ngòi, khoáng sản, thiên tai; nêu thuận lợi – khó khăn cho kinh tế.",
    [(r"Vì sao Đông Nam Á hải đảo thường xảy ra động đất, núi lửa, còn Đông Nam Á lục địa ít hơn?", [
      r"Đông Nam Á hải đảo nằm ở nơi tiếp giáp các mảng kiến tạo (Ấn Độ – Ô-xtrây-li-a, Thái Bình Dương, Âu – Á, Phi-líp-pin), thuộc “vành đai lửa Thái Bình Dương”.",
      r"Đông Nam Á lục địa phần lớn nằm sâu trong mảng Âu – Á, xa ranh giới mảng hơn.",
      r"Vậy hải đảo có nhiều động đất, núi lửa, sóng thần do nằm ở vùng tiếp giáp mảng kiến tạo hoạt động mạnh."])]),
  ]),
 U(r"Bài 12. Kinh tế khu vực Đông Nam Á. Thực hành: hoạt động kinh tế đối ngoại", [
   r"<b>Khái quát</b>: GDP của ASEAN năm 2023 khoảng 3,8 nghìn tỉ USD; tốc độ tăng trưởng khá cao nhưng có lúc chững lại (khủng hoảng tài chính 1997, đại dịch 2020). Cơ cấu chuyển dịch: giảm tỉ trọng nông nghiệp, tăng công nghiệp, dịch vụ. Trình độ phát triển chênh lệch lớn: Xin-ga-po (thu nhập cao) so với Mi-an-ma, Lào, Cam-pu-chia.",
   r"<b>Nông nghiệp</b>: <b>lúa gạo</b> là cây lương thực chính; Thái Lan, Việt Nam là hai nước xuất khẩu gạo hàng đầu thế giới. Cây công nghiệp: cao su, cà phê, dầu cọ (In-đô-nê-xi-a và Ma-lai-xi-a chiếm khoảng 85% sản lượng dầu cọ thế giới), dừa, hồ tiêu. Chăn nuôi, đánh bắt và nuôi trồng thuỷ sản phát triển mạnh.",
   r"<b>Công nghiệp</b>: lắp ráp ô tô, điện tử (Ma-lai-xi-a, Thái Lan, Việt Nam, Xin-ga-po), dệt may, da giày, chế biến thực phẩm, khai thác dầu khí, than. <b>Dịch vụ</b>: giao thông vận tải biển (cảng Xin-ga-po thuộc nhóm cảng container lớn nhất thế giới), du lịch (Thái Lan, Ma-lai-xi-a, Xin-ga-po, Việt Nam), tài chính – ngân hàng (Xin-ga-po).",
   r"<b>Kinh tế đối ngoại</b> (thực hành): thương mại hàng hoá của ASEAN khoảng 3,5 nghìn tỉ USD (2023), nội khối chiếm khoảng 22%; đối tác thương mại lớn nhất là Trung Quốc, tiếp đến Hoa Kỳ, EU, Nhật Bản. Vốn FDI vào ASEAN năm 2023 khoảng 230 tỉ USD; Xin-ga-po, In-đô-nê-xi-a, Việt Nam thu hút nhiều nhất. ASEAN tham gia Hiệp định Đối tác kinh tế toàn diện khu vực (RCEP, hiệu lực 2022).",
  ], S(420, 176, table(10, 10, [["Ngành", "Sản phẩm nổi bật", "Nước tiêu biểu"], ["Nông nghiệp", "lúa gạo xuất khẩu", "Thái Lan, Việt Nam"], ["Cây công nghiệp", "dầu cọ, cao su", "In-đô-nê-xi-a, Ma-lai-xi-a"], ["Công nghiệp", "điện tử, ô tô", "Thái Lan, Ma-lai-xi-a"], ["Năng lượng", "dầu khí", "In-đô-nê-xi-a, Bru-nây"], ["Dịch vụ", "cảng biển, tài chính", "Xin-ga-po"]], [100, 150, 150], rh=26), cap="Một số ngành kinh tế nổi bật của Đông Nam Á"),
  [(r"Tính cán cân thương mại, cơ cấu xuất nhập khẩu", r"Cán cân thương mại = xuất khẩu − nhập khẩu (dương: xuất siêu, âm: nhập siêu). Tỉ trọng xuất khẩu (%) = XK / (XK + NK) × 100%.",
    [(r"Năm 2023, Việt Nam xuất khẩu khoảng 355 tỉ USD, nhập khẩu khoảng 327 tỉ USD. Tính cán cân thương mại và tỉ trọng xuất khẩu.", [
      r"Cán cân $= 355 - 327 = 28$ tỉ USD $> 0$ ⇒ xuất siêu.",
      r"Tỉ trọng xuất khẩu $= \dfrac{355}{355 + 327} \times 100\% \approx 52{,}1\%$.",
      r"Vậy năm 2023 Việt Nam xuất siêu khoảng 28 tỉ USD, xuất khẩu chiếm khoảng 52,1% tổng kim ngạch."])]),
  ]),
 U(r"Bài 13. Hiệp hội các quốc gia Đông Nam Á (ASEAN)", [
   r"<b>Thành lập</b>: ngày 8/8/1967 tại Băng Cốc (Thái Lan) với 5 nước: In-đô-nê-xi-a, Ma-lai-xi-a, Phi-líp-pin, Xin-ga-po, Thái Lan. Kết nạp thêm: Bru-nây (1984), <b>Việt Nam (28/7/1995)</b>, Lào và Mi-an-ma (1997), Cam-pu-chia (1999) ⇒ 10 nước; Đông Ti-mo được kết nạp tháng 10/2025, là thành viên thứ 11. Ban Thư kí đặt tại Gia-các-ta (In-đô-nê-xi-a).",
   r"<b>Mục tiêu</b>: thúc đẩy tăng trưởng kinh tế, tiến bộ xã hội, phát triển văn hoá; xây dựng khu vực hoà bình, ổn định, hợp tác; giải quyết các bất đồng bằng biện pháp hoà bình. <b>Cơ chế hợp tác</b>: hội nghị cấp cao, hội nghị bộ trưởng, diễn đàn (ARF), kí kết hiệp ước, hiệp định (Hiến chương ASEAN 2007, Khu vực Mậu dịch tự do ASEAN – AFTA 1992), các dự án, chương trình phát triển.",
   r"<b>Cộng đồng ASEAN</b> chính thức hình thành ngày 31/12/2015 với <b>ba trụ cột</b>: Cộng đồng Chính trị – An ninh (APSC), Cộng đồng Kinh tế (AEC), Cộng đồng Văn hoá – Xã hội (ASCC). Thành tựu: duy trì hoà bình khu vực, tăng trưởng kinh tế, thuế quan nội khối gần như bằng 0, vị thế quốc tế nâng cao. Thách thức: chênh lệch trình độ phát triển, tranh chấp chủ quyền biển đảo, khác biệt chính trị, thiên tai, biến đổi khí hậu.",
   r"<b>Việt Nam trong ASEAN</b>: tích cực, chủ động; đảm nhận vai trò Chủ tịch ASEAN năm 1998 (Hội nghị cấp cao lần thứ 6 ở Hà Nội), 2010 và 2020; thương mại với ASEAN chiếm tỉ trọng lớn; cùng giải quyết các vấn đề khu vực như biển Đông, phòng chống dịch bệnh.",
  ], S(420, 196, bars(30, 156, 370, 120, [5, 6, 7, 9, 10, 11], ["1967", "1984", "1995", "1997", "1999", "2025"], vmax=11, gap=22), T(215, 190, "Số nước thành viên ASEAN qua các mốc kết nạp", "t sm"), cap="Quá trình mở rộng ASEAN (năm 1995: Việt Nam gia nhập)"),
  [(r"Phân loại hoạt động theo trụ cột Cộng đồng ASEAN", r"Chính trị – an ninh: hoà bình, quốc phòng, chống khủng bố, biển Đông; Kinh tế: thương mại, đầu tư, thuế quan, kết nối; Văn hoá – xã hội: giáo dục, y tế, môi trường, thể thao, thiên tai.",
    [(r"Xếp trụ cột: (1) SEA Games; (2) cắt giảm thuế quan nội khối theo AFTA; (3) Tuyên bố về ứng xử của các bên ở biển Đông (DOC, 2002); (4) hợp tác ứng phó thiên tai, dịch bệnh.", [
      r"(1) thể thao ⇒ văn hoá – xã hội.",
      r"(2) thương mại, thuế quan ⇒ kinh tế.",
      r"(3) an ninh, hoà bình khu vực ⇒ chính trị – an ninh.",
      r"(4) y tế, môi trường ⇒ văn hoá – xã hội.",
      r"Vậy (1), (4) văn hoá – xã hội; (2) kinh tế; (3) chính trị – an ninh."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 8. Khu vực Tây Nam Á", [
  r"Tây Nam Á có vị trí chiến lược tiếp giáp ba châu lục Á – Âu – Phi; khí hậu khô hạn, nhiều hoang mạc; giàu dầu mỏ, khí tự nhiên bậc nhất thế giới.",
  r"Phần lớn dân cư theo đạo Hồi; khu vực thường xuyên mất ổn định do xung đột sắc tộc, tôn giáo, tranh chấp tài nguyên.",
 ], [
 U(r"Bài 15. Vị trí địa lí, điều kiện tự nhiên, dân cư, xã hội và kinh tế khu vực Tây Nam Á", [
   r"<b>Vị trí</b>: nằm ở tây nam châu Á, diện tích khoảng 7 triệu km², gồm khoảng 20 quốc gia và vùng lãnh thổ; tiếp giáp ba châu lục <b>Á, Âu, Phi</b>; giáp biển Địa Trung Hải, Biển Đen, biển Ca-xpi, Biển Đỏ, biển A-rap, vịnh Péc-xích. Có <b>kênh đào Xuy-ê</b> (Ai Cập) và các eo biển Hoóc-mút, Bô-xpho – tuyến vận tải dầu và hàng hoá chiến lược.",
   r"<b>Tự nhiên</b>: địa hình chủ yếu là núi, sơn nguyên (I-ran, A-na-tô-li) và bán đảo A-rap rộng lớn; khí hậu <b>nhiệt đới và cận nhiệt khô hạn</b>, nhiều hoang mạc (Rúp en Kha-li); sông ít, quan trọng nhất là Ti-grơ và Ơ-phrát (đồng bằng Lưỡng Hà). Thiếu nước ngọt là khó khăn lớn, nhiều nước phải lọc nước biển. <b>Dầu mỏ, khí tự nhiên</b> tập trung quanh vịnh Péc-xích, chiếm gần một nửa trữ lượng dầu đã xác minh của thế giới.",
   r"<b>Dân cư, xã hội</b>: dân cư tập trung ở ven biển, thung lũng sông, nơi có nước; phần lớn theo <b>đạo Hồi</b> (dòng Xun-ni và Si-a); Giê-ru-xa-lem là thánh địa của ba tôn giáo (Do Thái giáo, Cơ Đốc giáo, Hồi giáo). Đây là cái nôi của nhiều nền văn minh cổ (Lưỡng Hà). Khu vực thường xuyên bất ổn: xung đột I-xra-en – Pa-le-xtin, nội chiến Xi-ri, Y-ê-men; tranh chấp dầu mỏ, nguồn nước; khủng bố.",
   r"<b>Kinh tế</b>: phụ thuộc lớn vào <b>khai thác và xuất khẩu dầu khí</b> (A-rập Xê-út, I-ran, I-rắc, Cô-oét, Các Tiểu vương quốc A-rập Thống nhất, Ca-ta). Nhiều nước dùng nguồn thu dầu mỏ để đa dạng hoá kinh tế: tài chính, du lịch, hàng không, logistics (Đu-bai), năng lượng mặt trời. Nông nghiệp hạn chế; một số nước (I-xra-en) có nông nghiệp công nghệ cao, tưới nhỏ giọt.",
  ], S(420, 150, tree("Tây Nam Á", [("Vị trí", "giáp 3 châu lục"), ("Khí hậu", "khô hạn"), ("Tài nguyên", "dầu mỏ, khí"), ("Xã hội", "đạo Hồi, bất ổn")], w=100, W=420, rw=150), cap="Đặc điểm nổi bật của khu vực Tây Nam Á"),
  [(r"Giải thích sự bất ổn của Tây Nam Á", r"Xét các nhân tố: vị trí chiến lược ⇒ cạnh tranh ảnh hưởng của các cường quốc; dầu mỏ ⇒ tranh giành tài nguyên; đa sắc tộc, tôn giáo ⇒ mâu thuẫn; thiếu nước ⇒ tranh chấp nguồn nước.",
    [(r"Vì sao Tây Nam Á được coi là “điểm nóng” của thế giới?", [
      r"Vị trí cầu nối ba châu lục, có kênh Xuy-ê và eo Hoóc-mút ⇒ các cường quốc tranh giành ảnh hưởng.",
      r"Trữ lượng dầu mỏ lớn nhất thế giới ⇒ tranh chấp nguồn tài nguyên.",
      r"Mâu thuẫn sắc tộc, tôn giáo (giữa các dòng Hồi giáo, xung đột I-xra-en – Pa-le-xtin) và các lực lượng cực đoan.",
      r"Vậy sự bất ổn bắt nguồn từ vị trí chiến lược, nguồn dầu mỏ, mâu thuẫn sắc tộc – tôn giáo và sự can thiệp từ bên ngoài."])]),
  ]),
 U(r"Bài 16. Thực hành: Viết báo cáo về vấn đề dầu mỏ của khu vực Tây Nam Á", [
   r"<b>Trữ lượng</b>: khu vực Trung Đông (phần lớn là Tây Nam Á) có khoảng 48% trữ lượng dầu mỏ đã xác minh của thế giới (Energy Institute, 2020); các nước đứng đầu: A-rập Xê-út (khoảng 17%), I-ran, I-rắc, Cô-oét, Các Tiểu vương quốc A-rập Thống nhất.",
   r"<b>Sản lượng và xuất khẩu</b>: khu vực khai thác khoảng 1/3 sản lượng dầu thế giới, phần lớn để xuất khẩu sang châu Á (Trung Quốc, Ấn Độ, Nhật Bản, Hàn Quốc), châu Âu. <b>OPEC</b> (Tổ chức các nước xuất khẩu dầu mỏ) thành lập năm 1960 tại Bát-đa (I-rắc), nhiều thành viên thuộc Tây Nam Á, có vai trò lớn trong điều tiết sản lượng, giá dầu.",
   r"<b>Vai trò của dầu mỏ</b>: nguồn thu chính, giúp nhiều nước có GNI/người cao (Ca-ta, Cô-oét, UAE); nhưng kinh tế phụ thuộc giá dầu, dễ bị tổn thương. Dầu mỏ cũng là nguyên nhân của nhiều cuộc xung đột (chiến tranh vùng Vịnh 1990–1991). Xu hướng: đa dạng hoá kinh tế (kế hoạch “Tầm nhìn 2030” của A-rập Xê-út), đầu tư năng lượng tái tạo.",
   r"<b>Dàn ý báo cáo</b>: (1) trữ lượng, phân bố; (2) khai thác, xuất khẩu (có biểu đồ); (3) vai trò đối với kinh tế khu vực và thế giới; (4) vấn đề nảy sinh (phụ thuộc, xung đột, môi trường); (5) kết luận.",
  ], S(420, 176, hbars(10, 16, 220, [("Trung Đông", 48.3), ("Nam và Trung Mỹ", 18.7), ("Bắc Mỹ", 14.0), ("SNG", 8.4), ("Châu Phi", 7.2), ("Châu Á – TBD", 2.6)], 50, bh=17, gap=7, lw=118, unit="%"), T(210, 170, "Tỉ trọng trữ lượng dầu đã xác minh, năm 2020 (%)", "t sm"), cap="Trung Đông chiếm gần một nửa trữ lượng dầu mỏ thế giới"),
  [(r"Nhận xét bảng số liệu về dầu mỏ", r"So sánh khai thác với tiêu dùng: khai thác &gt; tiêu dùng ⇒ dư để xuất khẩu; tính tỉ lệ, xếp hạng các nước/khu vực; giải thích bằng trữ lượng, dân số, trình độ công nghiệp.",
    [(r"Một nước Tây Nam Á khai thác 10,0 triệu thùng/ngày, tiêu dùng 3,7 triệu thùng/ngày. Tính lượng dầu dư thừa và tỉ lệ có thể xuất khẩu.", [
      r"Lượng dư $= 10{,}0 - 3{,}7 = 6{,}3$ triệu thùng/ngày.",
      r"Tỉ lệ có thể xuất khẩu $= \dfrac{6{,}3}{10{,}0} \times 100\% = 63\%$.",
      r"Vậy nước này dư khoảng 6,3 triệu thùng/ngày, tức khoảng 63% sản lượng có thể xuất khẩu – kinh tế phụ thuộc lớn vào xuất khẩu dầu."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 9. Hoa Kỳ", [
  r"Hoa Kỳ có lãnh thổ rộng lớn ở trung tâm Bắc Mỹ, giữa hai đại dương; tài nguyên phong phú; dân số đông thứ ba thế giới, phần lớn là người nhập cư.",
  r"Hoa Kỳ là nền kinh tế lớn nhất thế giới, dịch vụ chiếm ưu thế; công nghiệp, nông nghiệp hiện đại; lãnh thổ sản xuất phân hoá rõ.",
 ], [
 U(r"Bài 17. Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Hoa Kỳ", [
   r"<b>Lãnh thổ, vị trí</b>: diện tích khoảng 9,8 triệu km², gồm <b>phần trung tâm Bắc Mỹ</b> (48 bang liền kề), bán đảo <b>A-la-xca</b> và quần đảo <b>Ha-oai</b>; tổng cộng 50 bang và đặc khu Côn-om-bi-a (thủ đô Oa-sinh-tơn). Nằm giữa Đại Tây Dương và Thái Bình Dương, giáp Ca-na-đa và Mê-hi-cô ⇒ thuận lợi giao lưu, ít chịu ảnh hưởng của chiến tranh thế giới.",
   r"<b>Tự nhiên phần trung tâm</b> (theo chiều tây – đông): <b>miền Tây</b> – hệ thống núi Coóc-đi-e cao, xen bồn địa, cao nguyên khô hạn, giàu kim loại màu, có rừng và thuỷ năng; <b>miền Trung</b> – đồng bằng rộng lớn (phía bắc gò đồi thấp, phía nam đồng bằng phù sa sông Mi-xi-xi-pi), đất màu mỡ, nhiều than, sắt, dầu khí; <b>miền Đông</b> – dãy A-pa-lát già, thấp, nhiều than đá, quặng sắt, và đồng bằng ven Đại Tây Dương. Khí hậu chủ yếu ôn đới và cận nhiệt; A-la-xca có khí hậu cận cực, Ha-oai nhiệt đới.",
   r"<b>Dân cư</b>: khoảng 335 triệu người (2023), đông thứ ba thế giới; dân số tăng chủ yếu nhờ <b>nhập cư</b> (đem lại nguồn lao động, vốn, tri thức). Thành phần đa dạng: gốc Âu chiếm đa số, gốc Mỹ La-tinh, gốc Phi, gốc Á tăng nhanh; người bản địa (Anh-điêng) rất ít. Dân số già hoá dần; tỉ lệ dân thành thị khoảng 83%.",
   r"<b>Phân bố dân cư</b>: tập trung ở vùng Đông Bắc, ven Đại Tây Dương, ven Thái Bình Dương, quanh Ngũ Hồ; thưa ở miền Tây nội địa và A-la-xca. Xu hướng dịch chuyển từ Đông Bắc xuống phía Nam và ven Thái Bình Dương (“Vành đai Mặt Trời”). Xã hội: chênh lệch giàu nghèo, vấn đề nhập cư, phân biệt chủng tộc.",
  ], S(420, 154, R(10, 14, 400, 92, "s", 6), P([(20, 100), (40, 40), (60, 70), (84, 30), (108, 64), (128, 40), (140, 100)], "s f2"), L(150, 98, 280, 98, "s"), P([(290, 100), (312, 60), (334, 52), (356, 62), (376, 100)], "s f1"), L(376, 100, 402, 100, "s"),
     T(80, 124, "Miền Tây", "t b"), T(80, 140, "núi Coóc-đi-e", "t sm"), T(215, 124, "Miền Trung", "t b"), T(215, 140, "đồng bằng Mi-xi-xi-pi", "t sm"), T(345, 124, "Miền Đông", "t b"), T(345, 140, "dãy A-pa-lát", "t sm"), T(215, 70, "Tây  →  Đông", "t sm g"), cap="Lát cắt địa hình phần trung tâm Bắc Mỹ của Hoa Kỳ (sơ đồ)"),
  [(r"Đánh giá ảnh hưởng của vị trí, tự nhiên, dân cư", r"Nêu đặc điểm ⇒ chỉ ra thuận lợi (nông nghiệp, công nghiệp, giao lưu) và khó khăn (thiên tai, khô hạn…) cho phát triển kinh tế.",
    [(r"Nhập cư có ảnh hưởng như thế nào đến kinh tế – xã hội Hoa Kỳ?", [
      r"Thuận lợi: bổ sung nguồn lao động dồi dào (cả lao động phổ thông và chuyên gia trình độ cao), mang theo vốn, kĩ thuật; làm dân số tăng, trẻ hoá cơ cấu dân số; tạo nền văn hoá đa dạng.",
      r"Khó khăn: khác biệt văn hoá, ngôn ngữ; vấn đề nhập cư bất hợp pháp, phân biệt chủng tộc, chênh lệch thu nhập.",
      r"Vậy nhập cư là động lực quan trọng cho kinh tế Hoa Kỳ nhưng cũng đặt ra nhiều thách thức xã hội."])]),
  ]),
 U(r"Bài 18. Kinh tế Hoa Kỳ. Thực hành: sự phân hoá lãnh thổ sản xuất", [
   r"<b>Quy mô</b>: GDP năm 2023 khoảng 27,4 nghìn tỉ USD – <b>lớn nhất thế giới</b> (khoảng 26% GDP toàn cầu); GNI/người rất cao. Nguyên nhân: tài nguyên phong phú, lao động đông và có trình độ (nhờ nhập cư), thị trường rộng, khoa học – công nghệ dẫn đầu, không bị chiến tranh tàn phá. Hoa Kỳ có nhiều công ty xuyên quốc gia lớn nhất; đồng đô la Mỹ là đồng tiền thanh toán quốc tế chủ yếu.",
   r"<b>Dịch vụ</b> chiếm khoảng 80% GDP: tài chính – ngân hàng (Niu Oóc là trung tâm tài chính hàng đầu), thương mại (kim ngạch ngoại thương lớn nhất thế giới, thường nhập siêu), giao thông vận tải hiện đại, du lịch, công nghệ thông tin. <b>Công nghiệp</b>: là nước sản xuất công nghiệp lớn thứ hai thế giới (sau Trung Quốc); ngành truyền thống (luyện kim, ô tô, đóng tàu, dệt) tập trung ở <b>Đông Bắc</b>; ngành hiện đại (hàng không – vũ trụ, điện tử, tin học, hoá dầu) phát triển mạnh ở <b>phía Nam và ven Thái Bình Dương</b>.",
   r"<b>Nông nghiệp</b> chỉ chiếm khoảng 1% GDP nhưng hiện đại, quy mô lớn, năng suất cao; Hoa Kỳ thuộc nhóm nước xuất khẩu nông sản lớn nhất (ngô, đậu tương, lúa mì, thịt). Hình thức chủ yếu là trang trại; sản xuất chuyên môn hoá theo vùng: phía bắc trồng lúa mì, ngô, chăn nuôi bò sữa; phía nam trồng bông, đậu tương, cây ăn quả cận nhiệt.",
   r"<b>Phân hoá lãnh thổ</b> (thực hành): <b>Đông Bắc</b> – công nghiệp lâu đời, đô thị lớn (Niu Oóc, Bô-xtơn, Si-ca-gô); <b>Trung tâm</b> – vựa nông nghiệp (lúa mì, ngô, đậu tương, bò); <b>phía Nam</b> – công nghiệp mới (hoá dầu, hàng không – vũ trụ), cây cận nhiệt; <b>phía Tây</b> – điện tử, phần mềm (Thung lũng Si-li-côn), hàng không, đô thị Lốt An-giơ-lét, Xan Phran-xi-xcô.",
  ], S(420, 176, table(10, 10, [["Vùng", "Công nghiệp", "Nông nghiệp"], ["Đông Bắc", "truyền thống, đa ngành", "rau, bò sữa"], ["Trung tâm", "chế biến nông sản", "lúa mì, ngô, đậu tương"], ["Phía Nam", "hoá dầu, hàng không", "bông, cây cận nhiệt"], ["Phía Tây", "điện tử, phần mềm", "cây ăn quả, chăn nuôi"]], [100, 150, 150], rh=30), cap="Sự phân hoá lãnh thổ sản xuất của Hoa Kỳ (khái quát)"),
  [(r"Tính tỉ trọng GDP so với thế giới", r"Tỉ trọng (%) = GDP của nước / GDP thế giới × 100%; so sánh với tỉ trọng dân số để thấy năng suất.",
    [(r"Năm 2023, GDP Hoa Kỳ khoảng 27,4 nghìn tỉ USD, GDP thế giới khoảng 105 nghìn tỉ USD; dân số Hoa Kỳ khoảng 335 triệu, thế giới khoảng 8,0 tỉ người. Tính tỉ trọng GDP và dân số của Hoa Kỳ.", [
      r"Tỉ trọng GDP $= \dfrac{27{,}4}{105} \times 100\% \approx 26\%$.",
      r"Tỉ trọng dân số $= \dfrac{0{,}335}{8{,}0} \times 100\% \approx 4{,}2\%$.",
      r"Vậy Hoa Kỳ chỉ chiếm khoảng 4,2% dân số nhưng tạo ra khoảng 26% GDP thế giới – năng suất lao động rất cao."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 10. Liên bang Nga", [
  r"LB Nga có diện tích lớn nhất thế giới, trải dài trên hai châu lục Âu – Á; tài nguyên thiên nhiên rất giàu có, đặc biệt dầu khí, than, rừng.",
  r"Dân số đông nhưng giảm, phân bố không đều; kinh tế phục hồi từ năm 2000, dựa nhiều vào năng lượng; là cường quốc công nghiệp vũ trụ, quốc phòng.",
 ], [
 U(r"Bài 20. Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Liên bang Nga", [
   r"<b>Vị trí, lãnh thổ</b>: diện tích khoảng 17,1 triệu km² – <b>lớn nhất thế giới</b>, nằm ở phần lớn đồng bằng Đông Âu và toàn bộ Bắc Á; giáp Bắc Băng Dương, Thái Bình Dương, biển Ban-tích, Biển Đen, biển Ca-xpi; giáp 14 quốc gia. Lãnh thổ trải dài trên <b>11 múi giờ</b>. Phần lớn nằm ở vĩ độ cao ⇒ khí hậu lạnh.",
   r"<b>Tự nhiên</b>: sông <b>Ê-nít-xây</b> chia lãnh thổ thành hai phần. <b>Phía tây</b>: đại bộ phận là đồng bằng (Đông Âu – màu mỡ, thuận lợi nông nghiệp; Tây Xi-bia – nhiều đầm lầy, giàu dầu khí), dãy U-ran (ranh giới Âu – Á, giàu khoáng sản). <b>Phía đông</b>: chủ yếu núi và cao nguyên (cao nguyên Trung Xi-bia), giàu khoáng sản, rừng, thuỷ năng nhưng khí hậu khắc nghiệt. Sông lớn: Vôn-ga, Ô-bi, Ê-nít-xây, Lê-na; hồ <b>Bai-can</b> sâu nhất thế giới (khoảng 1 642 m).",
   r"<b>Tài nguyên</b>: đứng hàng đầu thế giới về trữ lượng <b>khí tự nhiên</b>, trữ lượng lớn dầu mỏ, than, quặng sắt, kim cương, kim loại màu; diện tích rừng lớn nhất thế giới (chủ yếu rừng lá kim – taiga). Khó khăn: khí hậu lạnh, băng giá vĩnh cửu, tài nguyên phân bố ở vùng xa xôi, khó khai thác.",
   r"<b>Dân cư, xã hội</b>: dân số khoảng 146 triệu người (2023), có xu hướng giảm do tỉ suất sinh thấp; hơn 190 dân tộc, người Nga khoảng 72%. Mật độ thấp, dân cư tập trung ở phía tây (đồng bằng Đông Âu); tỉ lệ dân thành thị khoảng 75%, thành phố lớn: Mát-xcơ-va, Xanh Pê-téc-bua. Nga có tiềm lực khoa học, văn hoá lớn, trình độ học vấn cao.",
  ], S(420, 150, R(10, 14, 400, 82, "s", 6), L(214, 14, 214, 96, "s a"), T(214, 112, "sông Ê-nít-xây", "t sm a"), L(118, 14, 118, 96, "s d"), T(118, 112, "dãy U-ran", "t sm g"),
     T(64, 46, "ĐB Đông Âu", "t b"), T(64, 64, "nông nghiệp", "t sm"), T(166, 46, "ĐB Tây Xi-bia", "t b"), T(166, 64, "dầu khí", "t sm"), T(312, 46, "Núi, cao nguyên", "t b"), T(312, 64, "khoáng sản, rừng, thuỷ năng", "t sm"),
     T(110, 138, "Phía tây: đồng bằng", "t sm b"), T(312, 138, "Phía đông: núi, cao nguyên", "t sm b"), cap="Sơ đồ phân hoá tự nhiên lãnh thổ LB Nga"),
  [(r"So sánh hai phần lãnh thổ phía tây và phía đông", r"Lấy sông Ê-nít-xây làm ranh giới; so sánh địa hình, khí hậu, tài nguyên, dân cư và rút ra ý nghĩa kinh tế.",
    [(r"Vì sao dân cư và kinh tế Nga tập trung chủ yếu ở phần phía tây?", [
      r"Phía tây có đồng bằng rộng, đất màu mỡ, khí hậu ôn hoà hơn, là nơi lịch sử hình thành nước Nga.",
      r"Phía đông chủ yếu là núi, cao nguyên, khí hậu khắc nghiệt, băng giá, giao thông khó khăn.",
      r"Vậy điều kiện tự nhiên và lịch sử khai thác lãnh thổ thuận lợi khiến dân cư, kinh tế Nga tập trung ở phía tây."])]),
  ]),
 U(r"Bài 21. Kinh tế Liên bang Nga. Thực hành: công nghiệp khai thác dầu khí", [
   r"<b>Quá trình phát triển</b>: sau khi Liên Xô tan rã (1991), kinh tế Nga khủng hoảng trong thập niên 1990 (GDP giảm mạnh, lạm phát cao). Từ năm 2000, nhờ chính sách ổn định và giá dầu khí tăng, kinh tế phục hồi, tăng trưởng khá. GDP năm 2023 khoảng 2,0 nghìn tỉ USD. Từ năm 2014 và đặc biệt năm 2022, Nga chịu nhiều lệnh trừng phạt từ phương Tây, chuyển hướng thương mại sang châu Á.",
   r"<b>Công nghiệp</b> là ngành xương sống: khai thác <b>dầu khí</b> (mũi nhọn, đem lại nguồn thu ngân sách lớn), than, luyện kim, cơ khí, hoá chất, khai thác gỗ, sản xuất điện (kể cả điện hạt nhân); các ngành hiện đại: hàng không – vũ trụ, quốc phòng, điện tử. Các vùng công nghiệp: Trung ương (quanh Mát-xcơ-va), U-ran, Tây Xi-bia, Xanh Pê-téc-bua.",
   r"<b>Nông nghiệp</b>: đồng bằng Đông Âu và phía nam Tây Xi-bia trồng lúa mì, củ cải đường, hướng dương; Nga là <b>một trong những nước xuất khẩu lúa mì lớn nhất thế giới</b>. Dịch vụ: giao thông có đường sắt xuyên Xi-bia, tuyến đường biển phương Bắc; ngoại thương xuất khẩu chủ yếu dầu thô, khí đốt, kim loại, lúa mì, vũ khí.",
   r"<b>Dầu khí</b> (thực hành): Nga thuộc ba nước khai thác dầu lớn nhất thế giới (cùng Hoa Kỳ, A-rập Xê-út), khai thác khí tự nhiên lớn thứ hai (sau Hoa Kỳ). Vùng khai thác chính: <b>Tây Xi-bia</b>, U-ran – Vôn-ga, biển Ba-ren, Xa-kha-lin. Dầu khí được vận chuyển bằng hệ thống đường ống sang châu Âu, Trung Quốc và bằng tàu chở dầu, khí hoá lỏng.",
  ], S(420, 190, bars(40, 150, 360, 115, [0.2, 1.7, 2.3, 1.3, 2.0], ["1999", "2008", "2013", "2016", "2023"], vmax=2.5, gap=30), T(220, 182, "GDP của LB Nga (nghìn tỉ USD, giá hiện hành) – Ngân hàng Thế giới", "t sm"), cap="Biến động GDP của LB Nga"),
  [(r"Nhận xét sự biến động GDP", r"Chia giai đoạn theo xu hướng (giảm – tăng – giảm…), nêu số liệu dẫn chứng và giải thích bằng bối cảnh chính trị, giá năng lượng.",
    [(r"GDP của LB Nga (nghìn tỉ USD, giá hiện hành): 1999: 0,2; 2008: 1,7; 2013: 2,3; 2016: 1,3; 2023: 2,0. Nhận xét.", [
      r"1999 – 2013: GDP tăng hơn 11 lần nhờ ổn định chính trị, giá dầu khí tăng cao.",
      r"2013 – 2016: GDP giảm mạnh do giá dầu giảm, đồng rúp mất giá và lệnh trừng phạt.",
      r"2016 – 2023: phục hồi lên khoảng 2,0 nghìn tỉ USD.",
      r"Vậy kinh tế Nga tăng trưởng mạnh từ năm 2000 nhưng biến động theo giá dầu khí – cho thấy sự phụ thuộc lớn vào ngành năng lượng."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 11. Nhật Bản", [
  r"Nhật Bản là quốc gia quần đảo ở Đông Á, nhiều núi, nghèo khoáng sản, thường xuyên chịu động đất, núi lửa, sóng thần.",
  r"Dân số đông nhưng giảm, già hoá rất nhanh; người lao động cần cù, kỉ luật, trình độ cao.",
  r"Kinh tế phát triển thần kì sau Chiến tranh thế giới thứ hai, hiện là nền kinh tế lớn thứ tư thế giới; mạnh về công nghiệp chế tạo, công nghệ cao, kinh tế đối ngoại.",
 ], [
 U(r"Bài 23. Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Nhật Bản", [
   r"<b>Vị trí, lãnh thổ</b>: Nhật Bản là quốc gia quần đảo ở phía đông châu Á, trải dài theo hình vòng cung khoảng 3 800 km trên Thái Bình Dương; gồm <b>bốn đảo lớn</b> (từ bắc xuống nam): <b>Hô-cai-đô, Hôn-su</b> (lớn nhất), <b>Xi-cô-cư, Kiu-xiu</b> và hàng nghìn đảo nhỏ; diện tích khoảng 378 000 km². Không có biên giới trên đất liền ⇒ thuận lợi phát triển kinh tế biển, giao lưu bằng đường biển.",
   r"<b>Tự nhiên</b>: khoảng 3/4 diện tích là đồi núi, nhiều núi lửa (núi Phú Sĩ cao 3 776 m); đồng bằng nhỏ hẹp ven biển (lớn nhất là Can-tô). Khí hậu gió mùa, mưa nhiều; phía bắc ôn đới, phía nam cận nhiệt. Sông ngắn, dốc, giàu thuỷ năng; bờ biển khúc khuỷu, nhiều vịnh, nơi gặp gỡ dòng biển nóng – lạnh tạo ngư trường lớn. <b>Nghèo khoáng sản</b> (phải nhập khẩu phần lớn nhiên liệu, nguyên liệu). Thiên tai: động đất, sóng thần (thảm hoạ năm 2011), núi lửa, bão.",
   r"<b>Dân cư</b>: khoảng 124,5 triệu người (2023), giảm liên tục từ cuối thập niên 2000; <b>già hoá rất nhanh</b>: người từ 65 tuổi trở lên chiếm khoảng 29% dân số (2023) – cao nhất thế giới; tuổi thọ trung bình khoảng 84 tuổi. Hệ quả: thiếu lao động, chi phí phúc lợi xã hội lớn ⇒ Nhật Bản đẩy mạnh tự động hoá, robot, tiếp nhận lao động nước ngoài. Dân cư tập trung ở các đồng bằng ven biển, phía nam đảo Hôn-su; tỉ lệ dân thành thị khoảng 92%.",
   r"<b>Xã hội</b>: người lao động cần cù, có tính kỉ luật, tinh thần trách nhiệm và tính cộng đồng cao; rất coi trọng giáo dục; văn hoá truyền thống được giữ gìn kết hợp với hiện đại. Đây là nhân tố quan trọng giúp Nhật Bản phát triển dù nghèo tài nguyên.",
  ], S(420, 196, bars(40, 150, 360, 115, [12.0, 17.4, 23.0, 28.6, 29.1], ["1990", "2000", "2010", "2020", "2023"], vmax=32, gap=34), T(220, 186, "Tỉ lệ dân số từ 65 tuổi trở lên của Nhật Bản (%)", "t sm"), cap="Dân số Nhật Bản già hoá nhanh"),
  [(r"Phân tích tác động của già hoá dân số", r"Nêu biểu hiện (tỉ lệ người già tăng, dân số giảm) ⇒ hệ quả kinh tế (thiếu lao động, chi phí phúc lợi tăng, thị trường thu hẹp) và xã hội ⇒ giải pháp.",
    [(r"Tỉ lệ người từ 65 tuổi trở lên của Nhật Bản tăng từ 12,0% (1990) lên 29,1% (2023). Nêu hệ quả và giải pháp.", [
      r"Tỉ lệ người già tăng hơn 2,4 lần trong khoảng 33 năm ⇒ già hoá dân số rất nhanh.",
      r"Hệ quả: thiếu lao động, chi phí lương hưu, y tế tăng; nhiều vùng nông thôn suy giảm dân số.",
      r"Giải pháp: khuyến khích sinh con, kéo dài tuổi nghỉ hưu, tự động hoá – robot, tiếp nhận lao động nước ngoài.",
      r"Vậy già hoá dân số là thách thức lớn của Nhật Bản, đòi hỏi chính sách dân số, lao động và công nghệ đồng bộ."])]),
  ]),
 U(r"Bài 24. Kinh tế Nhật Bản. Thực hành: hoạt động kinh tế đối ngoại", [
   r"<b>Quá trình phát triển</b>: sau Chiến tranh thế giới thứ hai, kinh tế bị tàn phá nặng nề nhưng phục hồi nhanh; giai đoạn 1955 – 1973 tăng trưởng “thần kì” (bình quân khoảng 10%/năm). Nguyên nhân: chú trọng hiện đại hoá công nghiệp, áp dụng kĩ thuật mới, tập trung các ngành then chốt, duy trì cơ cấu kinh tế hai tầng (xí nghiệp lớn và nhỏ). Từ đầu thập niên 1990 tăng trưởng chậm lại (“thập kỉ mất mát” sau khủng hoảng bong bóng tài sản). GDP năm 2023 khoảng 4,2 nghìn tỉ USD, đứng thứ tư thế giới.",
   r"<b>Công nghiệp</b> chiếm khoảng 30% GDP, nổi tiếng về <b>ô tô, điện tử, robot, máy móc, đóng tàu, thép</b>; nhiều tập đoàn lớn đứng đầu thế giới. Các trung tâm công nghiệp tập trung ở phía nam đảo Hôn-su và đảo Kiu-xiu (Tô-ky-ô, Ô-xa-ca, Na-gôi-a, Cô-bê…). <b>Dịch vụ</b> chiếm khoảng 70% GDP: thương mại, tài chính, giao thông biển, du lịch. <b>Nông nghiệp</b> chỉ khoảng 1% GDP, diện tích ít, thâm canh cao, chủ yếu trồng lúa gạo; ngành thuỷ sản phát triển mạnh.",
   r"<b>Kinh tế đối ngoại</b> (thực hành): Nhật Bản là một trong những nước xuất khẩu lớn (khoảng 717 tỉ USD năm 2023), xuất khẩu ô tô, máy móc, linh kiện điện tử; nhập khẩu năng lượng, nguyên liệu, thực phẩm. Là nhà đầu tư ra nước ngoài (FDI) và cung cấp viện trợ phát triển chính thức (ODA) hàng đầu thế giới.",
   r"<b>Quan hệ với Việt Nam</b>: thiết lập quan hệ ngoại giao năm 1973; nâng lên Đối tác chiến lược toàn diện năm 2023. Nhật Bản là nhà tài trợ ODA song phương lớn nhất của Việt Nam (cầu Nhật Tân, nhà ga T2 Nội Bài, tuyến đường sắt đô thị số 1 TP. Hồ Chí Minh…), đồng thời là nhà đầu tư và đối tác thương mại quan trọng.",
  ], S(420, 196, bars(40, 150, 360, 115, [3.1, 5.0, 5.8, 5.1, 4.2], ["1990", "2000", "2010", "2020", "2023"], vmax=6, gap=34), T(220, 186, "GDP Nhật Bản (nghìn tỉ USD, giá hiện hành, làm tròn)", "t sm"), cap="GDP Nhật Bản tăng chậm, giảm theo đồng yên từ sau năm 2010"),
  [(r"Tính và nhận xét cán cân thương mại", r"Cán cân = XK − NK; so sánh qua các năm, giải thích bằng giá năng lượng nhập khẩu, tỉ giá, nhu cầu thế giới.",
    [(r"Năm 2023, Nhật Bản xuất khẩu hàng hoá khoảng 717 tỉ USD, nhập khẩu khoảng 786 tỉ USD. Tính cán cân thương mại và giải thích.", [
      r"Cán cân $= 717 - 786 = -69$ tỉ USD ⇒ nhập siêu.",
      r"Nguyên nhân chủ yếu: Nhật Bản nghèo tài nguyên, phải nhập khẩu lượng lớn dầu mỏ, khí đốt, than với giá cao; đồng yên mất giá làm hàng nhập khẩu đắt hơn.",
      r"Vậy năm 2023 Nhật Bản nhập siêu khoảng 69 tỉ USD do phụ thuộc nhập khẩu năng lượng, nguyên liệu."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 12. Cộng hoà Nhân dân Trung Hoa (Trung Quốc)", [
  r"Trung Quốc có lãnh thổ rộng lớn, tự nhiên phân hoá đông – tây rõ rệt; dân số đông thứ hai thế giới, 56 dân tộc.",
  r"Từ cải cách mở cửa năm 1978, kinh tế tăng trưởng nhanh, trở thành nền kinh tế lớn thứ hai thế giới, “công xưởng của thế giới”; vùng duyên hải phát triển mạnh nhất.",
 ], [
 U(r"Bài 26. Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Trung Quốc", [
   r"<b>Vị trí, lãnh thổ</b>: nằm ở phía đông châu Á, diện tích khoảng 9,6 triệu km² (đứng thứ tư thế giới); giáp 14 quốc gia trên đất liền (trong đó có Việt Nam), phía đông giáp Thái Bình Dương với đường bờ biển dài khoảng 18 000 km. Gồm 22 tỉnh, 5 khu tự trị, 4 thành phố trực thuộc trung ương và 2 đặc khu hành chính (Hồng Công, Ma Cao).",
   r"<b>Tự nhiên</b>: lấy kinh tuyến 105°Đ làm ranh giới tương đối. <b>Miền Đông</b>: các đồng bằng châu thổ rộng lớn (Đông Bắc, Hoa Bắc, Hoa Trung, Hoa Nam), đất phù sa màu mỡ; khí hậu gió mùa (ôn đới ở bắc, cận nhiệt ở nam); hạ lưu các sông lớn (Trường Giang, Hoàng Hà, Châu Giang); khoáng sản kim loại màu, than. <b>Miền Tây</b>: núi cao, sơn nguyên đồ sộ (Thanh Tạng), bồn địa (Ta-rim, Duy Ngô Nhĩ); khí hậu ôn đới lục địa khắc nghiệt, nhiều hoang mạc; là nơi bắt nguồn các sông lớn; giàu rừng, đồng cỏ, khoáng sản.",
   r"<b>Dân cư</b>: khoảng 1,41 tỉ người (cuối năm 2023), đông thứ hai thế giới (Ấn Độ vượt lên từ năm 2023); dân số bắt đầu giảm từ năm 2022. Có 56 dân tộc, người Hán chiếm hơn 91%. Chính sách dân số: mỗi gia đình một con (1979 – 2015), sau đó cho phép hai con (2016), ba con (2021) ⇒ hệ quả: mất cân bằng giới tính, già hoá nhanh. Dân cư tập trung ở miền Đông; tỉ lệ dân thành thị khoảng 66% (2023).",
   r"<b>Xã hội</b>: chú trọng đầu tư giáo dục, có nền văn minh lâu đời (chữ viết, giấy, la bàn, thuốc súng, kĩ thuật in), nhiều công trình nổi tiếng (Vạn Lí Trường Thành). Thách thức: chênh lệch thu nhập giữa thành thị – nông thôn, giữa miền Đông – miền Tây; già hoá dân số.",
  ], S(420, 160, R(10, 14, 400, 92, "s", 6), L(210, 14, 210, 106, "s a d"), T(210, 122, "kinh tuyến 105°Đ", "t sm a"),
     T(110, 42, "Miền Tây", "t b"), T(110, 62, "núi cao, sơn nguyên, bồn địa", "t sm"), T(110, 80, "khí hậu lục địa khô hạn", "t sm"),
     T(310, 42, "Miền Đông", "t b"), T(310, 62, "đồng bằng châu thổ rộng", "t sm"), T(310, 80, "khí hậu gió mùa, dân đông", "t sm"),
     T(110, 146, "rừng, đồng cỏ, khoáng sản", "t sm g"), T(310, 146, "nông nghiệp, công nghiệp phát triển", "t sm g"), cap="Sự khác biệt tự nhiên giữa miền Đông và miền Tây Trung Quốc"),
  [(r"Giải thích sự phân bố dân cư Trung Quốc", r"So sánh điều kiện tự nhiên (địa hình, khí hậu, nguồn nước) và kinh tế – lịch sử giữa miền Đông và miền Tây.",
    [(r"Vì sao dân cư Trung Quốc tập trung chủ yếu ở miền Đông?", [
      r"Miền Đông có đồng bằng rộng, đất phù sa màu mỡ, khí hậu gió mùa ẩm, nguồn nước dồi dào ⇒ thuận lợi sản xuất và cư trú.",
      r"Miền Đông có lịch sử khai thác lâu đời, kinh tế phát triển, nhiều đô thị lớn, giáp biển thuận lợi giao lưu.",
      r"Miền Tây núi cao, khí hậu khô hạn khắc nghiệt, giao thông khó khăn.",
      r"Vậy điều kiện tự nhiên thuận lợi và kinh tế phát triển khiến dân cư tập trung ở miền Đông."])]),
  ]),
 U(r"Bài 27. Kinh tế Trung Quốc. Thực hành: sự thay đổi kinh tế vùng duyên hải", [
   r"<b>Cải cách, mở cửa</b> từ năm 1978: chuyển sang kinh tế thị trường, thu hút vốn và công nghệ nước ngoài; lập các <b>đặc khu kinh tế</b> (năm 1980: Thâm Quyến, Chu Hải, Sán Đầu, Hạ Môn; năm 1988: Hải Nam), mở cửa các thành phố ven biển; gia nhập WTO năm 2001. Kết quả: GDP tăng bình quân gần 10%/năm trong khoảng 30 năm; năm 2010 vượt Nhật Bản trở thành nền kinh tế lớn thứ hai thế giới; GDP năm 2023 khoảng 17,8 nghìn tỉ USD.",
   r"<b>Công nghiệp</b>: Trung Quốc là nước sản xuất công nghiệp lớn nhất thế giới (“công xưởng của thế giới”), đứng đầu về sản lượng thép, xi măng, than, điện, ô tô, điện thoại, pin, tấm pin mặt trời; phát triển mạnh công nghệ cao (hàng không vũ trụ, điện tử, xe điện). Xuất khẩu hàng hoá lớn nhất thế giới (khoảng 3,38 nghìn tỉ USD năm 2023).",
   r"<b>Nông nghiệp</b>: chỉ khoảng 10% diện tích canh tác của thế giới nhưng nuôi gần 1/5 dân số thế giới; đứng đầu thế giới về sản lượng lúa gạo, lúa mì, thịt lợn, chè, bông. Phân bố: đồng bằng phía bắc trồng lúa mì, ngô, củ cải đường; phía nam trồng lúa gạo, chè, mía; miền Tây chăn nuôi gia súc.",
   r"<b>Vùng duyên hải</b> (thực hành): là nơi tập trung các đặc khu kinh tế, thành phố mở, khu công nghệ cao; đóng góp phần lớn GDP và xuất khẩu; các trung tâm lớn: Thượng Hải, Bắc Kinh, Thiên Tân, Quảng Châu, Thâm Quyến. Thâm Quyến từ một thị trấn nhỏ (năm 1980) đã trở thành đô thị hơn 17 triệu dân, trung tâm công nghệ cao. Vấn đề: chênh lệch với miền Tây ⇒ chính sách “Đại khai phát miền Tây” (từ năm 2000).",
  ], S(420, 196, bars(40, 150, 360, 115, [0.15, 0.36, 1.2, 6.1, 14.7, 17.8], ["1978", "1990", "2000", "2010", "2020", "2023"], vmax=18, gap=26), T(220, 186, "GDP Trung Quốc (nghìn tỉ USD, giá hiện hành) – Ngân hàng Thế giới", "t sm"), cap="GDP Trung Quốc tăng vọt sau cải cách mở cửa"),
  [(r"Tính tốc độ tăng trưởng và số lần tăng", r"Số lần tăng = giá trị năm sau / giá trị năm gốc. Tốc độ tăng (%) = (giá trị năm sau / năm gốc) × 100% (lấy năm gốc = 100%).",
    [(r"GDP Trung Quốc năm 2000 khoảng 1,2 nghìn tỉ USD, năm 2023 khoảng 17,8 nghìn tỉ USD. Tính số lần tăng và tốc độ tăng (lấy năm 2000 = 100%).", [
      r"Số lần tăng $= \dfrac{17{,}8}{1{,}2} \approx 14{,}8$ lần.",
      r"Tốc độ tăng $= \dfrac{17{,}8}{1{,}2} \times 100\% \approx 1\,483\%$.",
      r"Vậy sau 23 năm GDP Trung Quốc tăng gần 15 lần (đạt khoảng 1 483% so với năm 2000)."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 13. Ô-xtrây-li-a", [
  r"Ô-xtrây-li-a chiếm trọn một lục địa, giàu khoáng sản, đồng cỏ; dân số ít, tập trung ở ven biển đông nam, nhiều người nhập cư.",
  r"Nền kinh tế phát triển cao, dịch vụ chiếm ưu thế; xuất khẩu hàng đầu thế giới về quặng sắt, than, khí hoá lỏng, len.",
 ], [
 U(r"Bài 29. Thực hành: Đọc thông tin, phân tích số liệu và viết báo cáo về dân cư, kinh tế Ô-xtrây-li-a", [
   r"<b>Khái quát</b>: Ô-xtrây-li-a nằm ở bán cầu Nam, chiếm toàn bộ lục địa Ô-xtrây-li-a và đảo Ta-xma-ni-a; diện tích khoảng 7,7 triệu km² (thứ 6 thế giới); thủ đô Can-bê-ra. Phần lớn lãnh thổ là hoang mạc, bán hoang mạc khô hạn; vùng ven biển phía đông, đông nam và tây nam có khí hậu ôn hoà, mưa nhiều hơn. Giàu khoáng sản: quặng sắt, than, bô-xít, vàng, u-ra-ni-um, khí tự nhiên.",
   r"<b>Dân cư</b>: khoảng 26,6 triệu người (2023), mật độ rất thấp (khoảng 3–4 người/km²); hơn 85% sống ở đô thị, tập trung ở dải ven biển đông và đông nam (Xít-ni, Men-bơn, Bri-xbên). Khoảng 30% dân số sinh ra ở nước ngoài – một xã hội đa văn hoá; người bản địa (thổ dân A-bo-ri-gin và người đảo eo Tô-rét) chiếm khoảng 3,8% (điều tra 2021). Dân số tăng chủ yếu nhờ nhập cư; chất lượng cuộc sống, HDI rất cao.",
   r"<b>Kinh tế</b>: GDP năm 2023 khoảng 1,7 nghìn tỉ USD, GNI/người cao. <b>Dịch vụ</b> chiếm khoảng 70% GDP (giáo dục quốc tế, du lịch, tài chính). <b>Công nghiệp khai khoáng</b> là thế mạnh: Ô-xtrây-li-a là nước khai thác và xuất khẩu <b>quặng sắt</b> lớn nhất thế giới, xuất khẩu than, khí tự nhiên hoá lỏng (LNG) hàng đầu. <b>Nông nghiệp</b> hiện đại, quy mô trang trại lớn, chủ yếu xuất khẩu: lúa mì, thịt bò, <b>len cừu</b> (đứng đầu thế giới), sữa.",
   r"<b>Viết báo cáo</b>: (1) giới thiệu; (2) đặc điểm dân cư (quy mô, phân bố, nhập cư, đô thị hoá); (3) đặc điểm kinh tế (cơ cấu, ngành nổi bật, xuất khẩu chính, đối tác lớn: Trung Quốc, Nhật Bản, Hàn Quốc); (4) kết luận. Quan hệ với Việt Nam: Đối tác chiến lược toàn diện (2024).",
  ], S(420, 176, table(10, 10, [["Lĩnh vực", "Đặc điểm nổi bật (Ô-xtrây-li-a)"], ["Dân số", "≈ 26,6 triệu (2023), &gt; 85% đô thị"], ["Phân bố", "ven biển đông, đông nam"], ["Khai khoáng", "quặng sắt, than, LNG, vàng"], ["Nông nghiệp", "lúa mì, thịt bò, len cừu"], ["Dịch vụ", "≈ 70% GDP: giáo dục, du lịch"]], [110, 290], rh=26), cap="Tóm tắt dân cư và kinh tế Ô-xtrây-li-a"),
  [(r"Tính mật độ dân số và nhận xét", r"Mật độ dân số = số dân / diện tích (người/km²); so sánh với thế giới (khoảng 60 người/km²) để nhận xét.",
    [(r"Ô-xtrây-li-a có khoảng 26,6 triệu dân (2023), diện tích khoảng 7,69 triệu km². Tính mật độ dân số và nhận xét.", [
      r"Mật độ $= \dfrac{26{,}6 \text{ triệu}}{7{,}69 \text{ triệu km}^2} \approx 3{,}5$ người/km².",
      r"Rất thấp so với mức trung bình thế giới (khoảng 60 người/km²) vì phần lớn lãnh thổ là hoang mạc khô hạn.",
      r"Vậy mật độ dân số của Ô-xtrây-li-a khoảng 3,5 người/km², dân cư phân bố rất không đều, tập trung ở ven biển."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chương 14. Cộng hoà Nam Phi", [
  r"Cộng hoà Nam Phi nằm ở cực nam châu Phi, giáp hai đại dương; giàu khoáng sản (vàng, kim cương, bạch kim).",
  r"Xã hội đa chủng tộc, từng chịu chế độ A-pác-thai; là nền kinh tế công nghiệp phát triển nhất châu Phi, thành viên BRICS.",
 ], [
 U(r"Bài 30. Vị trí địa lí, điều kiện tự nhiên, dân cư và xã hội Cộng hoà Nam Phi", [
   r"<b>Vị trí, lãnh thổ</b>: nằm ở cực nam châu Phi, diện tích khoảng 1,22 triệu km²; giáp Đại Tây Dương (phía tây) và Ấn Độ Dương (phía đông, nam), có mũi Hảo Vọng nằm trên tuyến hàng hải nối hai đại dương; giáp Na-mi-bi-a, Bốt-xoa-na, Dim-ba-bu-ê, Mô-dăm-bích, E-xoa-ti-ni; bao quanh Lê-xô-thô. Có ba thủ đô: Prê-tô-ri-a (hành pháp), Kếp-tao (lập pháp), Blum-phôn-ten (tư pháp).",
   r"<b>Tự nhiên</b>: phần lớn là cao nguyên rộng lớn ở giữa, bao quanh bởi dãy núi Đrê-ken-bec (phía đông) và dải đồng bằng hẹp ven biển. Khí hậu nhiệt đới ở phần lớn lãnh thổ, phía tây khô hạn (hoang mạc Ca-la-ha-ri, Na-míp ở lân cận), tây nam cận nhiệt địa trung hải. <b>Khoáng sản rất giàu</b>: vàng, kim cương, <b>bạch kim (đứng đầu thế giới, khoảng 70% sản lượng)</b>, crôm, man-gan, than, quặng sắt.",
   r"<b>Dân cư</b>: khoảng 62 triệu người (điều tra năm 2022); xã hội đa chủng tộc: người da đen khoảng 81%, người lai khoảng 8%, người da trắng khoảng 7%, người gốc Á khoảng 3%; có 12 ngôn ngữ chính thức. Tỉ lệ dân thành thị khoảng 68%; thành phố lớn: Giô-han-ne-xbớc, Kếp-tao, Đuốc-ban.",
   r"<b>Xã hội</b>: chế độ phân biệt chủng tộc <b>A-pác-thai</b> tồn tại từ năm 1948, bị xoá bỏ đầu thập niên 1990; năm 1994 tổng tuyển cử đa sắc tộc đầu tiên, Nen-xơn Man-đê-la trở thành tổng thống da đen đầu tiên. Hiện còn nhiều thách thức: bất bình đẳng thu nhập thuộc loại cao nhất thế giới, thất nghiệp cao (khoảng 32%, 2023), tội phạm, HIV/AIDS.",
  ], S(420, 186, bars(50, 140, 340, 105, [81.4, 8.2, 7.3, 2.7], ["Da đen", "Người lai", "Da trắng", "Gốc Á"], vmax=90, gap=34), T(220, 176, "Cơ cấu dân số Cộng hoà Nam Phi theo chủng tộc, năm 2022 (%)", "t sm"), cap="Nam Phi là quốc gia đa chủng tộc"),
  [(r"Đánh giá điều kiện tự nhiên đối với phát triển kinh tế", r"Nêu từng yếu tố (vị trí, địa hình, khí hậu, khoáng sản, biển) ⇒ thuận lợi cho ngành nào; khó khăn (khô hạn, thiếu nước).",
    [(r"Vì sao Cộng hoà Nam Phi phát triển mạnh công nghiệp khai khoáng?", [
      r"Nam Phi có trữ lượng lớn vàng, kim cương, bạch kim, crôm, man-gan, than – nhiều loại đứng hàng đầu thế giới.",
      r"Có lịch sử khai thác lâu đời (từ cuối thế kỉ XIX), vốn đầu tư nước ngoài, hệ thống cảng biển thuận lợi xuất khẩu.",
      r"Vậy nguồn khoáng sản phong phú cùng điều kiện khai thác, xuất khẩu thuận lợi giúp khai khoáng trở thành ngành thế mạnh của Nam Phi."])]),
  ]),
 U(r"Bài 31. Kinh tế Cộng hoà Nam Phi", [
   r"<b>Khái quát</b>: Nam Phi là nền kinh tế công nghiệp hoá cao nhất châu Phi, một trong ba nền kinh tế lớn nhất châu lục; GDP năm 2023 khoảng 380 tỉ USD; thuộc nhóm thu nhập trung bình cao; thành viên nhóm BRICS (từ năm 2010) và G20. Tăng trưởng những năm gần đây chậm (thường dưới 2%/năm) do thiếu điện, hạ tầng xuống cấp, thất nghiệp cao.",
   r"<b>Công nghiệp</b>: <b>khai khoáng</b> (vàng, bạch kim, kim cương, than, crôm) là ngành truyền thống, đem lại nguồn xuất khẩu lớn; công nghiệp chế biến: luyện kim, cơ khí, ô tô, hoá chất, chế biến thực phẩm. Điện năng chủ yếu từ than (khoảng 80%). Trung tâm công nghiệp lớn nhất là vùng Gau-teng (Giô-han-ne-xbớc – Prê-tô-ri-a).",
   r"<b>Dịch vụ</b> chiếm khoảng 63% GDP: tài chính – ngân hàng (sở giao dịch chứng khoán Giô-han-ne-xbớc lớn nhất châu Phi), du lịch (khu bảo tồn thiên nhiên, mũi Hảo Vọng), giao thông vận tải biển (cảng Đuốc-ban, Kếp-tao). <b>Nông nghiệp</b> chiếm khoảng 2–3% GDP: trồng ngô, lúa mì, mía, cây ăn quả, nho (rượu vang); chăn nuôi cừu, bò ở các cao nguyên khô hạn.",
   r"<b>Đối ngoại</b>: xuất khẩu kim loại quý, khoáng sản, ô tô, nông sản; đối tác lớn: Trung Quốc, Hoa Kỳ, EU. Quan hệ với Việt Nam: thiết lập quan hệ ngoại giao năm 1993; Nam Phi là đối tác thương mại lớn của Việt Nam ở châu Phi.",
  ], S(420, 150, tree("Kinh tế Cộng hoà Nam Phi", [("Công nghiệp", "khai khoáng, ô tô"), ("Dịch vụ", "≈ 63% GDP"), ("Nông nghiệp", "ngô, nho, cừu")], w=118, W=420, rw=210), T(210, 140, "Thành viên BRICS, G20 – nền kinh tế công nghiệp hoá cao nhất châu Phi", "t sm g"), cap="Cơ cấu và đặc điểm kinh tế Cộng hoà Nam Phi"),
  [(r"Vẽ và nhận xét biểu đồ cơ cấu kinh tế", r"Cơ cấu (tỉ trọng các ngành, tổng 100%) ⇒ chọn biểu đồ tròn (1–2 năm) hoặc miền (nhiều năm); nhận xét ngành chiếm tỉ trọng lớn nhất, xu hướng thay đổi.",
    [(r"Cơ cấu GDP Nam Phi năm 2023 (%, số liệu làm tròn): nông nghiệp 2,6; công nghiệp 24,5; dịch vụ 62,7; thuế sản phẩm 10,2. Chọn biểu đồ thích hợp và nhận xét.", [
      r"Tổng $= 2{,}6 + 24{,}5 + 62{,}7 + 10{,}2 = 100\%$; một năm, thể hiện cơ cấu ⇒ biểu đồ tròn.",
      r"Dịch vụ chiếm tỉ trọng lớn nhất (gần 2/3), công nghiệp gần 1/4, nông nghiệp rất nhỏ.",
      r"Vậy nên vẽ biểu đồ tròn; cơ cấu kinh tế Nam Phi mang đặc điểm của nước công nghiệp hoá, dịch vụ chiếm ưu thế."])]),
  ]),
 ]),
]
G = {"11": G11}
