# Sổ tay Tin học 10 (Kết nối tri thức với cuộc sống, GDPT 2018 – phần chung). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
import textwrap
SUBJ = "Tin học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

_PY = []   # các đoạn mã Python trong sổ tay (dùng để tự kiểm chạy đúng)

def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def py(src, inp=(), err=False):
    """Đoạn mã Python hiển thị: <br> xuống dòng, &nbsp; thụt lề, bọc trong <code>."""
    src = textwrap.dedent(src).strip("\n")
    _PY.append((src, tuple(inp), err))
    out = []
    for l in src.split("\n"):
        n = len(l) - len(l.lstrip(" "))
        out.append("&nbsp;" * n + _esc(l.lstrip(" ")))
    return "<code>" + "<br>".join(out) + "</code>"

def codefig(lines, x=20, y=22, dy=18, W=360, cw=6.5):
    """Khung mã nguồn trong hình: thụt lề theo số dấu cách đầu dòng."""
    n = len(lines); out = R(x - 10, y - 16, W - 2 * (x - 10), n * dy + 8, "s thin", 6)
    for i, l in enumerate(lines):
        k = len(l) - len(l.lstrip(" "))
        out += T(x + k * cw, y + i * dy, _esc(l.lstrip(" ")), "t sm", "start")
    return out

def boxes(items, y=30, w=104, h=46, gap=16, W=360):
    """Hàng hộp nối bằng mũi tên: items là list (tiêu đề, dòng phụ)."""
    n = len(items); x = (W - (n * w + (n - 1) * gap)) / 2; out = ""
    for i, (a, b) in enumerate(items):
        out += R(x, y, w, h, ("s f1", "s f2")[i % 2], 8) + T(x + w / 2, y + 20, a, "t b") + (T(x + w / 2, y + 37, b, "t sm") if b else "")
        if i < n - 1: out += Ar(x + w, y + h / 2, x + w + gap, y + h / 2)
        x += w + gap
    return out

def tree(root, kids, W=400, w=90, y0=10):
    """Sơ đồ cây: một gốc, nhiều nhánh (mỗi nhánh: tiêu đề, dòng phụ...)."""
    n = len(kids); out = R(W / 2 - 80, y0, 160, 30, "s f1", 8) + T(W / 2, y0 + 20, root, "t b")
    step = W / n
    for i, kid in enumerate(kids):
        cx = step * i + step / 2
        out += L(W / 2, y0 + 30, cx, y0 + 60, "s") + R(cx - w / 2, y0 + 60, w, 62, "s f2" if i % 2 else "s", 8) + T(cx, y0 + 80, kid[0], "t b")
        for j, sub in enumerate(kid[1:]): out += T(cx, y0 + 98 + 16 * j, sub, "t sm")
    return out

def flow(items, x=105, y0=6, w=150, h=24, gap=12):
    """Sơ đồ khối dọc: 'o' bắt đầu/kết thúc, 'r' xử lí, 'io' nhập/xuất, 'd' điều kiện."""
    out = ""; y = y0
    for i, (k, t) in enumerate(items):
        cx = x + w / 2
        if k == "o": out += E(cx, y + h / 2, w / 2, h / 2, "s f1")
        elif k == "io": out += P([(x + 10, y), (x + w + 10, y), (x + w - 10, y + h), (x - 10, y + h)], "s f2")
        elif k == "d": out += P([(cx, y - 3), (x + w + 10, y + h / 2), (cx, y + h + 3), (x - 10, y + h / 2)], "s f2")
        else: out += R(x, y, w, h, "s", 4)
        out += T(cx, y + h * 0.68, t, "t sm")
        if i < len(items) - 1: out += Ar(cx, y + h + (3 if k == "d" else 0), cx, y + h + gap)
        y += h + gap
    return out

def cells(x0, y, vals, w=40, h=28, top=None, bot=None, hi=()):
    """Dãy ô (danh sách / xâu) kèm chỉ số phía trên và phía dưới."""
    out = ""
    for i, v in enumerate(vals):
        x = x0 + i * w
        out += R(x, y, w, h, "s f1" if i in hi else "s", 0) + T(x + w / 2, y + h * 0.66, _esc(v), "t")
        if top: out += T(x + w / 2, y - 6, top[i], "t sm a")
        if bot: out += T(x + w / 2, y + h + 15, bot[i], "t sm g")
    return out

G10 = [
# ======================================================================
CH(r"Chủ đề 1. Máy tính và xã hội tri thức", [
  r"Thông tin, dữ liệu, xử lí thông tin; đơn vị đo lượng thông tin.",
  r"Thiết bị thông minh, vai trò của tin học trong xã hội tri thức; các thế hệ máy tính.",
  r"Biểu diễn dữ liệu trong máy tính: văn bản (ASCII, Unicode), số nguyên (hệ nhị phân), dữ liệu lôgic, âm thanh và hình ảnh.",
  r"Sử dụng thiết bị số thông dụng.",
 ], [
 U(r"Bài 1. Thông tin và xử lí thông tin", [
   r"<b>Dữ liệu</b> là những gì được ghi lại (chữ, số, hình ảnh, âm thanh, tín hiệu…). <b>Thông tin</b> là ý nghĩa, hiểu biết mà con người thu được khi tiếp nhận và xử lí dữ liệu. Cùng một dữ liệu có thể mang lại thông tin khác nhau cho những người khác nhau; dữ liệu là “vật liệu”, thông tin là “sản phẩm”.",
   r"<b>Xử lí thông tin</b> gồm bốn hoạt động: <b>thu nhận</b> (qua thiết bị vào: bàn phím, cảm biến, camera…) → <b>xử lí</b> (bộ xử lí CPU) → <b>lưu trữ</b> (bộ nhớ trong RAM, bộ nhớ ngoài: ổ cứng, USB…) → <b>truyền/đưa ra</b> (màn hình, loa, mạng). Máy tính xử lí <b>dữ liệu</b>; con người diễn giải để có thông tin.",
   r"Trong máy tính, dữ liệu được biểu diễn bằng dãy <b>bit</b> (0 hoặc 1). Đơn vị: $1$ byte $= 8$ bit; $1$ KB $= 2^{10} = 1024$ byte; $1$ MB $= 1024$ KB; $1$ GB $= 1024$ MB; $1$ TB $= 1024$ GB; $1$ PB $= 1024$ TB.",
   r"Ưu thế của máy tính khi xử lí thông tin: tốc độ rất cao, chính xác, lưu trữ khổng lồ với chi phí thấp, làm việc liên tục, kết nối toàn cầu. Tuy vậy máy tính chỉ làm theo chương trình do con người tạo ra.",
  ], S(400, 110, boxes([("Thu nhận", "thiết bị vào"), ("Xử lí", "CPU"), ("Lưu trữ", "bộ nhớ"), ("Truyền", "thiết bị ra, mạng")], y=24, w=86, gap=14, W=400), cap="Bốn hoạt động của quá trình xử lí thông tin"),
  [(r"Phân biệt dữ liệu và thông tin", r"Dữ liệu là cái được ghi lại, đo được; thông tin là điều ta hiểu ra từ dữ liệu và dùng để ra quyết định.",
    [(r"Ứng dụng thời tiết hiển thị: “Hà Nội, 15 giờ, xác suất mưa 90%”. Chỉ ra dữ liệu, thông tin và quyết định hợp lí.", [
      r"Dữ liệu: các con số và chữ hiển thị (địa điểm, giờ, 90%).",
      r"Thông tin: chiều nay ở Hà Nội rất có khả năng mưa.",
      r"Quyết định: mang áo mưa khi ra ngoài buổi chiều.",
      r"Vậy dữ liệu là các con số được ghi lại, thông tin là ý nghĩa rút ra và giúp ta quyết định mang áo mưa."])]),
   (r"Đổi đơn vị đo lượng thông tin", r"Sang đơn vị nhỏ hơn thì nhân 1024 (byte → bit nhân 8); sang đơn vị lớn hơn thì chia.",
    [(r"Một ổ USB 32 GB chứa được tối đa bao nhiêu tệp video, mỗi tệp 800 MB?", [
      r"Đổi $32$ GB $= 32 \times 1024 = 32768$ MB.",
      r"Số tệp: $32768 : 800 = 40{,}96$, lấy phần nguyên là 40.",
      r"Vậy ổ USB chứa được tối đa 40 tệp video (bỏ qua dung lượng hệ thống chiếm dụng)."])]),
  ]),
 U(r"Bài 2. Vai trò của thiết bị thông minh và tin học đối với xã hội", [
   r"<b>Thiết bị thông minh</b> là thiết bị điện tử có thể hoạt động tự chủ ở mức độ nhất định, kết nối mạng và tương tác với người dùng hay thiết bị khác: điện thoại thông minh, đồng hồ thông minh, camera AI, robot hút bụi, khoá cửa vân tay… Nhiều thiết bị thông minh kết nối với nhau tạo thành <b>Internet vạn vật (IoT)</b>.",
   r"Các <b>thế hệ máy tính</b> phân theo linh kiện chính: (I) đèn điện tử chân không (ENIAC, 1945); (II) bóng bán dẫn; (III) mạch tích hợp IC; (IV) vi mạch cỡ rất lớn VLSI, bộ vi xử lí – máy tính cá nhân; (V) đang phát triển theo hướng trí tuệ nhân tạo, xử lí song song. Máy tính ngày càng nhỏ, nhanh, rẻ và tiết kiệm điện.",
   r"Thiết bị thông minh là thành phần cốt lõi của <b>cách mạng công nghiệp lần thứ tư</b> (4.0): tự động hoá, IoT, dữ liệu lớn, trí tuệ nhân tạo, điện toán đám mây.",
   r"<b>Xã hội tri thức</b>: tri thức là nguồn lực chính; <b>kinh tế tri thức</b> là nền kinh tế dựa trên việc tạo ra, phổ biến, sử dụng tri thức. Tin học giúp thay đổi cách học tập (học trực tuyến), làm việc (làm việc từ xa), y tế, giao thông, quản lí nhà nước (chính phủ điện tử)…",
  ], S(360, 140, table(15, 10, [["Thế hệ", "Linh kiện chính", "Khoảng thời gian"], ["I", "Đèn điện tử chân không", "1945 – 1955"], ["II", "Bóng bán dẫn", "1955 – 1965"], ["III", "Mạch tích hợp (IC)", "1965 – 1974"], ["IV", "Vi mạch cỡ rất lớn (VLSI)", "1974 – nay"]], [60, 170, 100]), cap="Các thế hệ máy tính điện tử"),
  [(r"Nhận biết thiết bị thông minh", r"Thiết bị thông minh phải có bộ xử lí, hoạt động tự chủ theo chương trình và thường kết nối mạng, tương tác được.",
    [(r"Thiết bị nào là thiết bị thông minh: (1) quạt điện cơ có hẹn giờ vặn tay; (2) đồng hồ đeo tay đếm bước chân, đồng bộ với điện thoại; (3) camera tự nhận dạng người lạ và gửi cảnh báo.", [
      r"(1) Hẹn giờ cơ khí, không có bộ xử lí, không kết nối ⇒ không phải thiết bị thông minh.",
      r"(2) Có bộ xử lí, cảm biến, kết nối và đồng bộ dữ liệu ⇒ thiết bị thông minh.",
      r"(3) Tự phân tích hình ảnh, tự gửi cảnh báo qua mạng ⇒ thiết bị thông minh.",
      r"Vậy (2) và (3) là thiết bị thông minh."])]),
   (r"Nêu vai trò của tin học trong một lĩnh vực", r"Chọn lĩnh vực, nêu công việc cụ thể mà tin học hỗ trợ và lợi ích mang lại (nhanh hơn, chính xác hơn, tiết kiệm hơn).",
    [(r"Nêu ba ứng dụng của tin học trong y tế.", [
      r"Hồ sơ bệnh án điện tử: tra cứu tiền sử bệnh nhanh, tránh thất lạc.",
      r"Khám chữa bệnh từ xa: bác sĩ tuyến trên hội chẩn qua mạng.",
      r"Máy chụp cắt lớp, phần mềm AI hỗ trợ đọc ảnh X-quang phát hiện bệnh sớm.",
      r"Vậy tin học giúp ngành y tế lưu trữ, chẩn đoán và điều trị nhanh, chính xác hơn."])]),
  ]),
 U(r"Bài 3. Một số kiểu dữ liệu và dữ liệu văn bản", [
   r"Các kiểu dữ liệu thường gặp: <b>số</b> (số nguyên, số thực), <b>văn bản</b> (kí tự, xâu kí tự), <b>lôgic</b> (đúng/sai), <b>âm thanh</b>, <b>hình ảnh</b>, video. Mọi kiểu dữ liệu trong máy tính đều được <b>mã hoá</b> thành dãy bit.",
   r"<b>Bộ mã ASCII</b>: mỗi kí tự dùng 7 bit (128 kí tự: chữ Latinh không dấu, chữ số, dấu câu, kí tự điều khiển); bảng ASCII mở rộng dùng 8 bit (256 kí tự). Ví dụ: 'A' = 65, 'a' = 97, '0' = 48, dấu cách = 32. Chữ hoa và chữ thường tương ứng lệch nhau 32.",
   r"<b>Bộ mã Unicode</b> mã hoá được kí tự của hầu hết các ngôn ngữ trên thế giới, trong đó có tiếng Việt có dấu. Cách lưu phổ biến là <b>UTF-8</b>: kí tự ASCII chiếm 1 byte, các kí tự khác chiếm 2–4 byte (chữ tiếng Việt có dấu thường chiếm 2 hoặc 3 byte, ví dụ “ệ” chiếm 3 byte).",
   r"Trước khi có Unicode, tiếng Việt dùng nhiều bảng mã riêng (TCVN3, VNI…) không tương thích nhau, gây lỗi phông. Năm 2001, Việt Nam quy định dùng Unicode (TCVN 6909:2001) cho văn bản điện tử.",
  ], S(380, 100, table(15, 12, [["Kí tự", "A", "a", "0", "dấu cách"], ["Mã thập phân", "65", "97", "48", "32"], ["Mã nhị phân", "01000001", "01100001", "00110000", "00100000"]], [90, 66, 66, 66, 66]), cap="Một số kí tự trong bảng mã ASCII"),
  [(r"Mã hoá xâu kí tự bằng ASCII", r"Tra mã thập phân của từng kí tự, đổi sang nhị phân 8 bit; số byte bằng số kí tự.",
    [(r"Biết 'T' = 84, 'i' = 105, 'n' = 110. Viết dãy bit mã hoá xâu “Tin” và cho biết xâu chiếm bao nhiêu byte.", [
      r"$84 = 64 + 16 + 4$ ⇒ 01010100.",
      r"$105 = 64 + 32 + 8 + 1$ ⇒ 01101001.",
      r"$110 = 64 + 32 + 8 + 4 + 2$ ⇒ 01101110.",
      r"Vậy “Tin” được mã hoá là 01010100 01101001 01101110 và chiếm 3 byte."])]),
   (r"Tính dung lượng văn bản UTF-8", r"Đếm số kí tự ASCII (1 byte mỗi kí tự) và số kí tự có dấu (2 hoặc 3 byte), cộng lại.",
    [(r"Từ “Việt” mã hoá UTF-8 chiếm bao nhiêu byte, biết “ệ” chiếm 3 byte?", [
      r"Các kí tự V, i, t là kí tự ASCII: $3 \times 1 = 3$ byte.",
      r"Kí tự “ệ”: 3 byte.",
      r"Vậy từ “Việt” chiếm $3 + 3 = 6$ byte, nhiều hơn số kí tự (4 kí tự)."])]),
  ]),
 U(r"Bài 4. Hệ nhị phân và dữ liệu số nguyên", [
   r"<b>Hệ nhị phân</b> (cơ số 2) chỉ dùng hai chữ số 0 và 1; giá trị của chữ số phụ thuộc vị trí: $1101_2 = 1\cdot 2^3 + 1\cdot 2^2 + 0\cdot 2^1 + 1\cdot 2^0 = 13$.",
   r"<b>Đổi thập phân → nhị phân</b>: chia liên tiếp cho 2, ghi các số dư; viết các số dư theo thứ tự <b>ngược</b> (từ số dư cuối lên số dư đầu). <b>Đổi nhị phân → thập phân</b>: cộng các luỹ thừa của 2 ứng với vị trí có chữ số 1.",
   r"<b>Phép toán nhị phân</b>: cộng $0+0=0$, $0+1=1$, $1+1=10$ (viết 0 nhớ 1), $1+1+1=11$; nhân như thập phân với $0 \times 1 = 0$, $1 \times 1 = 1$. Ví dụ $1011_2 + 110_2 = 10001_2$ ($11 + 6 = 17$).",
   r"<b>Biểu diễn số nguyên</b>: với $n$ bit biểu diễn được các số nguyên không âm từ $0$ đến $2^n - 1$; 1 byte biểu diễn từ 0 đến 255. Số nguyên có dấu thường dùng 1 bit cho dấu (ví dụ 1 byte có dấu: $-128$ đến $127$).",
  ], S(360, 140, *[T(60, 24 + 22 * i, a, "t", "end") + T(70, 24 + 22 * i, ": 2 =", "t", "start") + T(130, 24 + 22 * i, q, "t", "start") + T(170, 24 + 22 * i, "dư", "t sm g", "start") + T(200, 24 + 22 * i, r_, "t b a", "start") for i, (a, q, r_) in enumerate([("13", "6", "1"), ("6", "3", "0"), ("3", "1", "1"), ("1", "0", "1")])], Ar(220, 88, 220, 14), T(240, 50, "đọc ngược", "t sm a", "start"), T(240, 66, "từ dưới lên", "t sm a", "start"), R(70, 106, 220, 26, "s f1", 6), T(180, 124, "13 = 1101 (cơ số 2)", "t b"), cap="Đổi 13 sang hệ nhị phân bằng cách chia liên tiếp cho 2"),
  [(r"Chuyển đổi giữa hệ thập phân và hệ nhị phân", r"Thập phân → nhị phân: chia liên tiếp cho 2, đọc số dư từ dưới lên. Nhị phân → thập phân: $\sum a_i \cdot 2^i$.",
    [(r"Đổi $45$ sang hệ nhị phân rồi kiểm tra lại.", [
      r"$45:2 = 22$ dư 1; $22:2 = 11$ dư 0; $11:2 = 5$ dư 1; $5:2 = 2$ dư 1; $2:2 = 1$ dư 0; $1:2 = 0$ dư 1.",
      r"Đọc số dư từ dưới lên: $101101_2$.",
      r"Kiểm tra: $32 + 8 + 4 + 1 = 45$ ✓.",
      r"Vậy $45 = 101101_2$."])]),
   (r"Cộng, nhân hai số nhị phân", r"Đặt thẳng cột từ phải sang; cộng từng cột, $1+1$ viết 0 nhớ 1. Nhân: nhân từng chữ số rồi cộng các tích riêng dịch trái.",
    [(r"Tính $101_2 \times 11_2$ và kiểm tra bằng hệ thập phân.", [
      r"Tích riêng thứ nhất: $101 \times 1 = 101$.",
      r"Tích riêng thứ hai dịch trái một cột: $1010$.",
      r"Cộng: $101 + 1010 = 1111_2$.",
      r"Kiểm tra: $5 \times 3 = 15 = 1111_2$ ✓.",
      r"Vậy $101_2 \times 11_2 = 1111_2$."])]),
  ]),
 U(r"Bài 5. Dữ liệu lôgic", [
   r"<b>Dữ liệu lôgic</b> chỉ nhận một trong hai giá trị: <b>Đúng</b> (True, 1) hoặc <b>Sai</b> (False, 0); chỉ cần 1 bit để biểu diễn. Mệnh đề “$5 > 3$” có giá trị Đúng, “$2 > 4$” có giá trị Sai.",
   r"Các phép toán lôgic cơ bản: <b>AND</b> (và, phép hội) – chỉ đúng khi cả hai đúng; <b>OR</b> (hoặc, phép tuyển) – chỉ sai khi cả hai sai; <b>NOT</b> (phủ định) – đảo giá trị; <b>XOR</b> (hoặc loại trừ) – đúng khi hai giá trị khác nhau.",
   r"Thứ tự ưu tiên thường dùng: NOT trước, rồi AND, cuối cùng OR; dùng ngoặc để rõ ràng. Phép lôgic là cơ sở của mạch điện tử (cổng lôgic), câu lệnh điều kiện trong lập trình và tìm kiếm nâng cao.",
  ], S(380, 140, table(20, 10, [["p", "q", "p AND q", "p OR q", "p XOR q", "NOT p"], ["0", "0", "0", "0", "0", "1"], ["0", "1", "0", "1", "1", "1"], ["1", "0", "0", "1", "1", "0"], ["1", "1", "1", "1", "0", "0"]], [40, 40, 70, 70, 70, 50]), cap="Bảng chân trị của các phép toán lôgic (1: Đúng, 0: Sai)"),
  [(r"Tính giá trị biểu thức lôgic", r"Tính giá trị từng mệnh đề đơn, thay vào rồi áp dụng bảng chân trị theo thứ tự ưu tiên.",
    [(r"Tính giá trị: $(5 > 3)$ AND NOT $(2 > 4)$.", [
      r"$5 > 3$ là Đúng; $2 > 4$ là Sai nên NOT $(2 > 4)$ là Đúng.",
      r"Đúng AND Đúng = Đúng.",
      r"Vậy biểu thức có giá trị Đúng (True)."])]),
   (r"Diễn đạt điều kiện bằng biểu thức lôgic", r"Tách điều kiện thành các mệnh đề đơn, nối bằng AND (đồng thời), OR (ít nhất một), NOT (không).",
    [(r"Học sinh được khen nếu điểm trung bình $\ge 8$ và không có môn nào dưới 6,5. Viết biểu thức với $tb$ là điểm trung bình, $m$ là điểm thấp nhất.", [
      r"Mệnh đề 1: $tb \ge 8$.",
      r"Mệnh đề 2: “không có môn dưới 6,5” tương đương $m \ge 6{,}5$, hay NOT $(m < 6{,}5)$.",
      r"Hai điều kiện phải đồng thời đúng nên dùng AND.",
      r"Vậy biểu thức là $(tb \ge 8)$ AND $(m \ge 6{,}5)$."])]),
  ]),
 U(r"Bài 6. Dữ liệu âm thanh và hình ảnh", [
   r"<b>Số hoá âm thanh</b>: âm thanh là sóng liên tục; máy tính <b>lấy mẫu</b> biên độ sau những khoảng thời gian bằng nhau (số mẫu mỗi giây là <b>tần số lấy mẫu</b>, đơn vị Hz) rồi <b>lượng tử hoá</b> mỗi mẫu thành số nguyên dùng $k$ bit (<b>độ sâu bit</b>). Tần số lấy mẫu và độ sâu bit càng cao thì âm thanh càng trung thực nhưng tệp càng lớn.",
   r"Dung lượng âm thanh chưa nén: $V = f \times k \times c \times t$ (bit), với $f$ tần số lấy mẫu, $k$ độ sâu bit, $c$ số kênh (1: mono, 2: stereo), $t$ thời gian (giây). Âm thanh CD: $44\,100$ Hz, 16 bit, 2 kênh.",
   r"<b>Ảnh bitmap</b> (ảnh điểm) là lưới các <b>điểm ảnh</b> (pixel); mỗi điểm lưu một màu. Hệ màu <b>RGB</b> trộn đỏ – lục – lam, mỗi màu 8 bit (0–255) ⇒ 24 bit/điểm, khoảng 16,7 triệu màu. Dung lượng ảnh chưa nén: rộng × cao × số bit mỗi điểm.",
   r"<b>Ảnh vectơ</b> lưu hình bằng các đối tượng hình học (đường, đa giác, đường cong) nên phóng to không bị vỡ hạt. Các định dạng nén phổ biến: âm thanh MP3, AAC; ảnh JPEG, PNG; video MP4.",
  ], S(380, 140, L(20, 70, 360, 70, "s g"), P([(20 + i * 4, 70 - 45 * math.sin(i * 4 / 340 * 2 * math.pi * 1.5)) for i in range(86)], "s", False), *[L(20 + j * 20, 70, 20 + j * 20, 70 - 45 * math.sin(j * 20 / 340 * 2 * math.pi * 1.5), "s a") + D(20 + j * 20, 70 - 45 * math.sin(j * 20 / 340 * 2 * math.pi * 1.5)) for j in range(1, 17)], T(190, 132, "mỗi vạch đỏ là một mẫu – khoảng cách giữa hai mẫu = 1/f", "t sm"), cap="Lấy mẫu sóng âm: đo biên độ sau những khoảng thời gian bằng nhau"),
  [(r"Tính dung lượng tệp âm thanh", r"$V = f \times k \times c \times t$ (bit), chia 8 ra byte, chia tiếp 1024 ra KB, MB.",
    [(r"Một bản thu âm 1 phút chất lượng CD (44 100 Hz, 16 bit, stereo) chưa nén có dung lượng bao nhiêu?", [
      r"Mỗi giây: $44100 \times 16 \times 2 = 1\,411\,200$ bit $= 176\,400$ byte.",
      r"Một phút: $176\,400 \times 60 = 10\,584\,000$ byte.",
      r"Đổi: $10\,584\,000 : 1024^2 \approx 10{,}09$ MB.",
      r"Vậy tệp có dung lượng khoảng 10,09 MB."])]),
   (r"Tính dung lượng ảnh bitmap", r"Số điểm ảnh $=$ rộng $\times$ cao; dung lượng $=$ số điểm $\times$ số bit mỗi điểm $: 8$ (byte).",
    [(r"Ảnh $1024 \times 768$ điểm, màu 24 bit, chưa nén chiếm bao nhiêu MB?", [
      r"Số điểm ảnh: $1024 \times 768 = 786\,432$.",
      r"Mỗi điểm 24 bit = 3 byte ⇒ $786\,432 \times 3 = 2\,359\,296$ byte.",
      r"Đổi: $2\,359\,296 : 1\,048\,576 = 2{,}25$ MB.",
      r"Vậy ảnh chiếm 2,25 MB."])]),
  ]),
 U(r"Bài 7. Thực hành sử dụng thiết bị số thông dụng", [
   r"Thiết bị số thông dụng: điện thoại thông minh, máy tính bảng, máy tính xách tay, đồng hồ thông minh. Chúng có hệ điều hành (Android, iOS, Windows…), màn hình cảm ứng, cảm biến (vân tay, gia tốc, định vị GPS), kết nối Wi-Fi, Bluetooth, 4G/5G.",
   r"Thao tác cơ bản: cài đặt/gỡ ứng dụng từ kho chính thức (CH Play, App Store); cấp quyền cho ứng dụng có chọn lọc (vị trí, camera, danh bạ); kết nối và chia sẻ dữ liệu (Bluetooth, chia sẻ Wi-Fi, đồng bộ đám mây); cập nhật hệ điều hành.",
   r"Bảo vệ thiết bị và dữ liệu: đặt khoá màn hình (mật mã, vân tay, khuôn mặt), sao lưu dữ liệu định kì, bật tính năng tìm thiết bị khi bị mất, không cài ứng dụng từ nguồn lạ.",
   r"Dùng thiết bị số để học tập: từ điển, ghi chú, lịch nhắc việc, quét tài liệu thành PDF, học trực tuyến; tránh dùng quá lâu ảnh hưởng mắt và giấc ngủ.",
  ], S(400, 140, tree("Thiết bị số thông dụng", [("Điện thoại", "gọi, ứng dụng", "camera, GPS"), ("Máy tính bảng", "học tập", "đọc sách"), ("Laptop", "soạn thảo", "lập trình"), ("Đồng hồ TM", "sức khoẻ", "thông báo")], W=400, w=90), cap="Một số thiết bị số thông dụng và công dụng chính"),
  [(r"Cấp quyền cho ứng dụng hợp lí", r"Chỉ cấp những quyền cần cho chức năng chính của ứng dụng; từ chối quyền không liên quan.",
    [(r"Một ứng dụng đèn pin xin quyền: camera (dùng đèn flash), danh bạ, vị trí. Em nên cấp quyền nào?", [
      r"Đèn flash gắn với camera nên quyền camera là cần thiết.",
      r"Đèn pin không cần danh bạ hay vị trí ⇒ đây là dấu hiệu ứng dụng thu thập dữ liệu trái mục đích.",
      r"Vậy chỉ cấp quyền camera, từ chối danh bạ và vị trí (tốt nhất nên dùng đèn pin có sẵn của máy)."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 2. Mạng máy tính và Internet", [
  r"Mạng máy tính, Internet vạn vật (IoT), điện toán đám mây.",
  r"Các nguy cơ trên không gian mạng và cách phòng tránh; phần mềm độc hại.",
  r"Khai thác tài nguyên Internet: tìm kiếm nâng cao, thư điện tử, lưu trữ đám mây.",
 ], [
 U(r"Bài 8. Mạng máy tính trong cuộc sống hiện đại", [
   r"<b>Mạng máy tính</b> là hệ thống các máy tính và thiết bị kết nối với nhau để trao đổi dữ liệu và dùng chung tài nguyên. Theo phạm vi: <b>LAN</b> (mạng cục bộ – trong gia đình, trường học, toà nhà) và <b>WAN</b> (mạng diện rộng – nối các LAN ở xa); <b>Internet</b> là mạng toàn cầu kết nối hàng tỉ thiết bị.",
   r"<b>Internet vạn vật (IoT)</b>: các vật dụng gắn cảm biến, bộ xử lí, kết nối Internet để tự thu thập, trao đổi dữ liệu và điều khiển từ xa – nhà thông minh, nông nghiệp thông minh (tưới tự động theo độ ẩm), giao thông thông minh.",
   r"<b>Điện toán đám mây</b> (cloud computing): cung cấp tài nguyên tin học (lưu trữ, phần mềm, máy chủ) qua Internet, dùng theo nhu cầu. Ví dụ: Google Drive, OneDrive (lưu trữ), Google Docs (phần mềm), máy chủ thuê. Lợi ích: truy cập mọi nơi, chia sẻ, không cần mua thiết bị đắt tiền; hạn chế: phụ thuộc mạng, rủi ro lộ dữ liệu.",
  ], S(380, 150, E(190, 40, 90, 30, "s f1"), T(190, 36, "Đám mây", "t b"), T(190, 54, "lưu trữ · phần mềm · máy chủ", "t sm"), *[R(x - 42, 108, 84, 30, "s f2", 6) + T(x, 128, n, "t sm") + L(x, 108, 190 + (x - 190) * 0.4, 66, "s thin") for x, n in [(60, "Máy tính"), (190, "Điện thoại"), (320, "Cảm biến IoT")]], cap="Các thiết bị dùng dịch vụ đám mây qua Internet"),
  [(r"Nhận biết dịch vụ đám mây và ứng dụng IoT", r"Dịch vụ đám mây: dữ liệu/phần mềm nằm trên máy chủ, dùng qua Internet. IoT: vật dụng có cảm biến tự gửi dữ liệu và được điều khiển qua mạng.",
    [(r"Phân loại: (1) soạn bài trên Google Docs; (2) vườn rau tự tưới khi cảm biến báo đất khô và gửi thông báo về điện thoại; (3) lưu ảnh lên OneDrive.", [
      r"(1) Phần mềm chạy trên máy chủ, dùng qua trình duyệt ⇒ dịch vụ đám mây (phần mềm).",
      r"(2) Cảm biến độ ẩm, bộ điều khiển kết nối mạng ⇒ ứng dụng IoT.",
      r"(3) Dữ liệu lưu trên máy chủ từ xa ⇒ dịch vụ đám mây (lưu trữ).",
      r"Vậy (1), (3) là dịch vụ đám mây, (2) là ứng dụng IoT."])]),
  ]),
 U(r"Bài 9. An toàn trên không gian mạng", [
   r"Nguy cơ trên không gian mạng: lộ thông tin cá nhân, lừa đảo trực tuyến (tin nhắn trúng thưởng, giả danh người quen, trang web giả mạo để đánh cắp mật khẩu), bắt nạt qua mạng, tin giả, nghiện mạng, bị tấn công bằng <b>phần mềm độc hại</b>.",
   r"<b>Phần mềm độc hại</b> (malware): <b>virus</b> – đoạn mã bám vào tệp khác, lây khi tệp được chạy; <b>sâu máy tính</b> (worm) – tự nhân bản và lây qua mạng, không cần bám tệp; <b>Trojan</b> (ngựa thành Tơ-roa) – giả dạng phần mềm hữu ích để mở cửa hậu; <b>phần mềm tống tiền</b> (ransomware) – mã hoá dữ liệu đòi tiền chuộc; phần mềm gián điệp (spyware).",
   r"Phòng tránh: mật khẩu mạnh, khác nhau cho từng tài khoản; bật <b>xác thực hai yếu tố</b>; cập nhật hệ điều hành; cài phần mềm diệt virus; không mở tệp đính kèm, đường link lạ; kiểm tra địa chỉ trang web (https, đúng tên miền); hạn chế chia sẻ thông tin cá nhân; sao lưu dữ liệu.",
   r"Khi gặp sự cố (bị lừa, bị đe doạ, bị chiếm tài khoản): giữ bằng chứng, đổi mật khẩu, báo cho người lớn, nhà trường hoặc cơ quan công an.",
  ], S(400, 110, table(10, 10, [["Loại", "Cách lây lan", "Tác hại tiêu biểu"], ["Virus", "bám vào tệp, lây khi chạy tệp", "phá hỏng tệp, hệ thống"], ["Sâu (worm)", "tự nhân bản qua mạng", "làm nghẽn mạng"], ["Trojan", "giả dạng phần mềm có ích", "mở cửa hậu, đánh cắp"]], [90, 160, 130]), cap="So sánh một số loại phần mềm độc hại"),
  [(r"Nhận diện tình huống lừa đảo trực tuyến", r"Dấu hiệu: hứa hẹn lợi ích bất thường, giục giã gấp, đường link lạ, đòi mã OTP/mật khẩu/chuyển tiền. Cách xử lí: không làm theo, kiểm tra qua kênh chính thức, báo người lớn.",
    [(r"Em nhận tin nhắn: “Chúc mừng bạn trúng thưởng điện thoại! Bấm vào link bit.ly/... và nhập mã OTP để nhận quà trong 10 phút”. Em xử lí thế nào?", [
      r"Dấu hiệu lừa đảo: trúng thưởng bất ngờ, giục trong 10 phút, link rút gọn lạ, đòi mã OTP.",
      r"Mã OTP dùng để xác nhận giao dịch, đưa cho người khác là mất tài khoản.",
      r"Không bấm link, không cung cấp OTP; xoá tin nhắn, báo cho bố mẹ, có thể báo cáo tin nhắn rác cho nhà mạng.",
      r"Vậy đây là tin nhắn lừa đảo, cần bỏ qua và cảnh báo người thân."])]),
   (r"Phân loại phần mềm độc hại", r"Dựa vào cách lây: bám tệp ⇒ virus; tự lây qua mạng ⇒ sâu; giả dạng phần mềm có ích ⇒ Trojan; mã hoá dữ liệu đòi tiền ⇒ ransomware.",
    [(r"Một chương trình “bẻ khoá trò chơi” tải từ trang lạ, sau khi cài đặt âm thầm gửi mật khẩu đã lưu cho kẻ xấu. Đây là loại gì?", [
      r"Chương trình giả dạng phần mềm có ích (bẻ khoá trò chơi).",
      r"Không tự lây lan, mà âm thầm đánh cắp thông tin.",
      r"Vậy đây là Trojan (có chức năng gián điệp)."])]),
  ]),
 U(r"Bài 10. Thực hành khai thác tài nguyên trên Internet", [
   r"<b>Tìm kiếm nâng cao</b> với máy tìm kiếm: đặt cụm từ trong ngoặc kép “…” để tìm đúng cụm; dấu trừ <i>-từ</i> để loại trang chứa từ đó; <i>site:tên_miền</i> giới hạn trong một website; <i>filetype:pdf</i> tìm theo loại tệp; OR để tìm một trong hai từ.",
   r"Đánh giá thông tin: ưu tiên nguồn chính thống (cơ quan nhà nước .gov.vn, trường học .edu.vn, báo chí chính thức), kiểm tra tác giả, ngày đăng, đối chiếu nhiều nguồn.",
   r"<b>Thư điện tử</b>: To (người nhận chính), Cc (đồng gửi – mọi người thấy), Bcc (gửi ẩn – người nhận khác không thấy địa chỉ này); đính kèm tệp; trả lời (Reply), trả lời tất cả (Reply all), chuyển tiếp (Forward).",
   r"<b>Lưu trữ đám mây</b>: tải tệp lên, tạo thư mục, chia sẻ bằng đường link với quyền <i>xem</i>, <i>nhận xét</i> hoặc <i>chỉnh sửa</i>; đồng bộ giữa các thiết bị.",
  ], S(380, 140, table(10, 10, [["Cú pháp", "Ý nghĩa", "Ví dụ"], ["\"…\"", "đúng cả cụm từ", "\"Bạch Đằng 938\""], ["-từ", "loại trang có từ đó", "python -rắn"], ["site:", "chỉ trong một website", "site:moet.gov.vn"], ["filetype:", "theo loại tệp", "filetype:pdf"]], [70, 150, 140]), cap="Một số cú pháp tìm kiếm nâng cao"),
  [(r"Viết câu truy vấn tìm kiếm nâng cao", r"Xác định từ khoá chính; cụm từ cố định đặt trong ngoặc kép; thêm site:, filetype:, dấu trừ theo yêu cầu.",
    [(r"Tìm tài liệu PDF về “ngôn ngữ lập trình Python” trên các trang có tên miền .edu.vn.", [
      r"Cụm từ cố định: \"ngôn ngữ lập trình Python\".",
      r"Giới hạn tên miền: site:edu.vn.",
      r"Loại tệp: filetype:pdf.",
      r"Vậy câu truy vấn là: \"ngôn ngữ lập trình Python\" site:edu.vn filetype:pdf."])]),
   (r"Chọn To, Cc, Bcc khi gửi thư", r"Người cần xử lí công việc đặt ở To; người cần biết đặt ở Cc; khi gửi cho nhiều người không quen nhau, đặt ở Bcc để bảo vệ địa chỉ.",
    [(r"Lớp trưởng gửi thông báo cho 40 phụ huynh (không quen nhau) và muốn cô chủ nhiệm biết. Điền các ô thế nào?", [
      r"Cô chủ nhiệm cần biết, có thể để ở To hoặc Cc.",
      r"40 phụ huynh không nên thấy địa chỉ của nhau ⇒ đặt ở Bcc.",
      r"Vậy To: cô chủ nhiệm, Bcc: 40 phụ huynh, không để địa chỉ phụ huynh ở To hay Cc."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 3. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Ứng xử có văn hoá trên mạng; các hành vi vi phạm pháp luật trên không gian mạng.",
  r"Quyền tác giả, nghĩa vụ tôn trọng bản quyền đối với sản phẩm số.",
 ], [
 U(r"Bài 11. Ứng xử trên môi trường số. Nghĩa vụ tôn trọng bản quyền", [
   r"<b>Ứng xử văn minh</b> trên mạng: dùng ngôn từ lịch sự, tôn trọng người khác, không xúc phạm, bôi nhọ, bắt nạt; không đăng, chia sẻ tin chưa kiểm chứng; không đưa thông tin cá nhân của người khác lên mạng khi chưa được đồng ý; chịu trách nhiệm với nội dung mình đăng.",
   r"Văn bản pháp luật liên quan: <b>Luật An ninh mạng</b> (2018) cấm đăng tải thông tin sai sự thật, xúc phạm danh dự người khác, lừa đảo, xâm nhập trái phép hệ thống; <b>Luật Sở hữu trí tuệ</b> bảo vệ quyền tác giả; Nghị định về xử phạt vi phạm hành chính trong lĩnh vực thông tin, mạng.",
   r"<b>Quyền tác giả</b> phát sinh ngay khi tác phẩm được tạo ra (không bắt buộc đăng kí), gồm quyền nhân thân (đứng tên, bảo vệ sự toàn vẹn tác phẩm) và quyền tài sản (sao chép, phân phối, đưa lên mạng…). Sản phẩm số (phần mềm, ảnh, nhạc, video, bài viết) đều được bảo hộ.",
   r"Tôn trọng bản quyền: mua phần mềm có giấy phép hoặc dùng <b>phần mềm nguồn mở</b>/miễn phí; xin phép tác giả khi dùng tác phẩm; trích dẫn nguồn; dùng tài nguyên có giấy phép mở (Creative Commons) đúng điều kiện. Sao chép, phát tán, bẻ khoá phần mềm trái phép là vi phạm pháp luật.",
  ], S(380, 110, boxes([("Tác phẩm số", "ảnh, nhạc, phần mềm"), ("Muốn sử dụng", "xem giấy phép"), ("Hợp pháp", "xin phép, ghi nguồn")], y=26, w=110, gap=20, W=380), cap="Quy trình sử dụng sản phẩm số đúng bản quyền"),
  [(r"Đánh giá hành vi trên môi trường số", r"Đối chiếu hành vi với các yêu cầu: tôn trọng người khác, thông tin đúng sự thật, tôn trọng quyền riêng tư và quyền tác giả.",
    [(r"Hành vi nào vi phạm: (1) dùng ảnh trên mạng làm hình nền bài thuyết trình ở lớp, có ghi nguồn; (2) tải phần mềm bẻ khoá rồi chia sẻ lên nhóm; (3) chia sẻ ảnh chế giễu một bạn cùng lớp.", [
      r"(1) Dùng cho học tập, có ghi nguồn, không vì mục đích thương mại ⇒ thường được chấp nhận (nên ưu tiên ảnh có giấy phép mở).",
      r"(2) Bẻ khoá và phát tán phần mềm ⇒ vi phạm quyền tác giả.",
      r"(3) Chế giễu, xúc phạm người khác ⇒ bắt nạt qua mạng, vi phạm đạo đức và có thể vi phạm pháp luật.",
      r"Vậy hành vi (2) và (3) là vi phạm."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 4. Ứng dụng tin học – Thiết kế đồ hoạ với Inkscape", [
  r"Đồ hoạ vectơ và đồ hoạ điểm ảnh; phần mềm Inkscape, định dạng SVG.",
  r"Các đối tượng hình khối, tô màu, nét vẽ; nhóm, sắp xếp, căn chỉnh và các phép toán trên đối tượng.",
  r"Đối tượng đường (path), văn bản; hoàn thiện và xuất ảnh.",
 ], [
 U(r"Bài 12. Phần mềm thiết kế đồ hoạ", [
   r"<b>Đồ hoạ điểm ảnh</b> (bitmap/raster): ảnh là lưới điểm ảnh, phóng to bị vỡ hạt (răng cưa); phù hợp ảnh chụp. Phần mềm: Paint, GIMP, Photoshop; định dạng BMP, JPEG, PNG.",
   r"<b>Đồ hoạ vectơ</b>: hình được mô tả bằng các đối tượng hình học và công thức (đường thẳng, đường cong, đa giác) nên phóng to bao nhiêu cũng sắc nét, tệp thường nhỏ; phù hợp logo, biểu tượng, poster, bản vẽ. Phần mềm: <b>Inkscape</b> (miễn phí, nguồn mở), Illustrator, CorelDRAW; định dạng <b>SVG</b>.",
   r"Giao diện Inkscape: thanh lệnh (menu), hộp công cụ (bên trái), vùng vẽ (trang giấy), bảng màu (phía dưới), thanh trạng thái; hộp thoại <b>Fill and Stroke</b> (Shift+Ctrl+F) đặt màu tô (Fill), màu và kiểu nét (Stroke paint, Stroke style).",
   r"Vẽ hình cơ bản: hình chữ nhật (R), elip (E), đa giác/ngôi sao (*); giữ <b>Ctrl</b> khi vẽ để được hình vuông, hình tròn. Công cụ chọn (S) để di chuyển, co giãn, xoay (nháy hai lần để hiện mũi tên xoay).",
  ], S(380, 140, *[R(30 + 12 * i, 22 + 12 * j, 12, 12, "s f1") for i in range(10) for j in range(10) if (i - 4.5) ** 2 + (j - 4.5) ** 2 <= 22], C(275, 82, 60, "s f2"), T(90, 158 - 18, "Bitmap: vỡ hạt khi phóng to", "t sm"), T(275, 140, "Vectơ: luôn sắc nét", "t sm"), cap="Hình tròn dạng điểm ảnh (trái) và dạng vectơ (phải)"),
  [(r"Chọn loại đồ hoạ phù hợp", r"Cần phóng to/thu nhỏ nhiều lần, hình đơn giản, màu khối ⇒ vectơ; ảnh chụp nhiều chi tiết, chuyển màu phức tạp ⇒ điểm ảnh.",
    [(r"Câu lạc bộ cần thiết kế logo in lên áo, băng rôn khổ lớn và hình đại diện trên mạng. Nên dùng loại đồ hoạ và phần mềm nào?", [
      r"Logo được dùng ở nhiều kích thước khác nhau, phóng to lên băng rôn mà không được vỡ hạt.",
      r"Logo gồm các hình và chữ đơn giản ⇒ đồ hoạ vectơ phù hợp.",
      r"Vậy nên thiết kế bằng phần mềm đồ hoạ vectơ như Inkscape, lưu định dạng SVG, khi cần thì xuất ra PNG."])]),
  ]),
 U(r"Bài 13. Bổ sung các đối tượng đồ hoạ", [
   r"<b>Thứ tự lớp</b>: đối tượng vẽ sau nằm trên. Đưa lên trên cùng: Home; xuống dưới cùng: End; lên/xuống một lớp: Page Up/Page Down.",
   r"<b>Nhóm</b> đối tượng: chọn nhiều đối tượng (giữ Shift hoặc kéo khung) rồi Ctrl+G; bỏ nhóm Shift+Ctrl+G. <b>Căn chỉnh và phân phối</b>: hộp thoại Align and Distribute (Shift+Ctrl+A).",
   r"<b>Phép toán trên đối tượng</b> (menu Path), tạo hình mới từ các hình có sẵn: Union (hợp), Difference (hiệu – hình dưới trừ hình trên), Intersection (giao – phần chung), Exclusion (loại trừ phần chung), Division (chia hình dưới theo hình trên).",
   r"Ví dụ: vẽ mặt trăng khuyết bằng hai hình tròn chồng lệch nhau rồi dùng Difference; vẽ đám mây bằng nhiều elip rồi Union.",
  ], S(380, 140, table(10, 10, [["Phép toán", "Phím tắt", "Kết quả"], ["Union", "Ctrl + +", "hợp thành một hình"], ["Difference", "Ctrl + -", "hình dưới trừ hình trên"], ["Intersection", "Ctrl + *", "giữ phần chung"], ["Exclusion", "Ctrl + ^", "bỏ phần chung"]], [100, 90, 170]), cap="Các phép toán trên đối tượng trong Inkscape"),
  [(r"Chọn phép toán để tạo hình", r"Hình cần gộp ⇒ Union; khoét bỏ một phần ⇒ Difference; chỉ giữ phần chồng nhau ⇒ Intersection.",
    [(r"Vẽ hình mặt trăng khuyết từ hai hình tròn như thế nào?", [
      r"Vẽ hình tròn thứ nhất (giữ Ctrl khi kéo công cụ elip), tô màu vàng.",
      r"Vẽ hình tròn thứ hai cùng cỡ, đặt lệch sang phải và nằm trên hình thứ nhất.",
      r"Chọn cả hai, chọn Path → Difference (Ctrl + -): hình trên bị trừ khỏi hình dưới.",
      r"Vậy dùng phép Difference thu được hình mặt trăng khuyết."])]),
  ]),
 U(r"Bài 14 – 15. Đối tượng đường, văn bản và hoàn thiện hình ảnh đồ hoạ", [
   r"<b>Đường</b> (path) gồm các <b>nút</b> (node) nối bởi đoạn thẳng hoặc đường cong; mỗi nút có thể có <b>tay nắm</b> điều chỉnh độ cong. Vẽ bằng công cụ <b>Bezier</b> (B): nháy để tạo nút thẳng, kéo để tạo nút cong; nhấn Enter để kết thúc. Chỉnh nút bằng công cụ Edit paths by nodes (N): nút góc, nút trơn, thêm/xoá nút.",
   r"Mọi hình cơ bản có thể chuyển thành đường: Path → Object to Path (Shift+Ctrl+C) để chỉnh sửa tự do.",
   r"<b>Văn bản</b>: công cụ Text (T), chọn phông, cỡ, màu; đặt chữ chạy theo đường: chọn chữ và đường → Text → Put on Path.",
   r"<b>Hoàn thiện</b>: kết hợp đối tượng, chỉnh màu (có thể dùng dải màu chuyển – gradient), lưu tệp <b>.svg</b> để sửa sau, <b>xuất ảnh PNG</b> (File → Export, Shift+Ctrl+E) để dùng trên web, in ấn.",
  ], S(380, 140, '<path class="s" d="M40 110 C 90 20, 170 20, 200 80 S 300 140, 340 50" fill="none"/>', L(40, 110, 90, 20, "s d"), L(200, 80, 170, 20, "s d"), L(200, 80, 230, 140, "s d"), D(90, 20, "dot"), D(170, 20, "dot"), D(230, 140, "dot"), R(35, 105, 10, 10, "s f1"), R(195, 75, 10, 10, "s f1"), R(335, 45, 10, 10, "s f1"), T(40, 132, "nút", "t sm"), T(214, 100, "nút trơn", "t sm", "start"), T(110, 16, "tay nắm", "t sm a", "start"), cap="Đường Bezier: các nút (ô vuông) và tay nắm điều chỉnh độ cong"),
  [(r"Thiết kế một sản phẩm đồ hoạ đơn giản", r"Phác thảo ý tưởng → vẽ các hình cơ bản → biến đổi, dùng phép toán, vẽ đường → thêm chữ → căn chỉnh, nhóm → lưu SVG, xuất PNG.",
    [(r"Nêu các bước thiết kế logo “CLB Tin học” gồm hình tròn, chữ chạy cong theo nửa đường tròn phía trên.", [
      r"Vẽ hình tròn (giữ Ctrl), tô màu nền, đặt nét viền.",
      r"Vẽ một hình tròn nhỏ hơn đồng tâm, chuyển thành đường (Object to Path) để làm đường dẫn cho chữ.",
      r"Gõ chữ “CLB Tin học”, chọn chữ và đường, dùng Text → Put on Path; chỉnh vị trí, ẩn nét của đường dẫn.",
      r"Căn giữa các đối tượng (Shift+Ctrl+A), nhóm lại (Ctrl+G), lưu tệp .svg và xuất ảnh PNG.",
      r"Vậy logo được tạo từ hình tròn, đường dẫn và chữ đặt theo đường, rồi lưu SVG và xuất PNG."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5 (phần 1). Lập trình Python: mở đầu, biến, vào – ra", [
  r"Ngôn ngữ lập trình bậc cao, chương trình dịch; làm quen Python.",
  r"Biến, lệnh gán, các kiểu dữ liệu cơ bản: int, float, str, bool; phép toán số học.",
  r"Lệnh vào ra: input(), print(); chuyển đổi kiểu dữ liệu.",
 ], [
 U(r"Bài 16. Ngôn ngữ lập trình bậc cao và Python", [
   r"<b>Ngôn ngữ máy</b> gồm các dãy bit máy hiểu trực tiếp; <b>hợp ngữ</b> dùng các từ viết tắt (ADD, MOV…); <b>ngôn ngữ bậc cao</b> (Python, C++, Java, Pascal…) gần ngôn ngữ tự nhiên, dễ đọc, dễ viết, không phụ thuộc loại máy.",
   r"Chương trình viết bằng ngôn ngữ bậc cao phải được <b>chương trình dịch</b> chuyển sang ngôn ngữ máy: <b>biên dịch</b> (dịch toàn bộ thành tệp chạy được rồi mới chạy, như C++) hoặc <b>thông dịch</b> (dịch và thực hiện từng câu lệnh, như Python).",
   r"<b>Python</b> do Guido van Rossum công bố năm 1991; cú pháp ngắn gọn, dùng <b>thụt lề</b> để xác định khối lệnh, có thư viện phong phú (khoa học dữ liệu, trí tuệ nhân tạo, web). Hai chế độ: <b>gõ lệnh trực tiếp</b> (dấu nhắc &gt;&gt;&gt;) và <b>soạn thảo chương trình</b> (tệp .py, chạy bằng F5 trong IDLE).",
   r"Phép toán số học: <code>+ - *</code>, <code>/</code> (chia, kết quả số thực), <code>//</code> (chia lấy phần nguyên), <code>%</code> (chia lấy dư), <code>**</code> (luỹ thừa). Thứ tự: <code>**</code> → <code>* / // %</code> → <code>+ -</code>; dùng ngoặc tròn để thay đổi thứ tự. Ví dụ: " + py("print(7 / 2, 7 // 2, 7 % 2, 2 ** 3)") + r" in ra <code>3.5 3 1 8</code>.",
  ], S(380, 150, table(15, 10, [["Phép toán", "Ý nghĩa", "Ví dụ", "Kết quả"], ["/", "chia", "7 / 2", "3.5"], ["//", "chia lấy phần nguyên", "7 // 2", "3"], ["%", "chia lấy dư", "7 % 2", "1"], ["**", "luỹ thừa", "2 ** 3", "8"], ["* +", "nhân trước, cộng sau", "2 + 3 * 4", "14"]], [70, 140, 80, 60]), cap="Các phép toán số học trong Python"),
  [(r"Tính giá trị biểu thức Python", r"Thực hiện theo thứ tự ưu tiên: ngoặc → <code>**</code> → <code>* / // %</code> (từ trái sang) → <code>+ -</code>. Phép <code>/</code> luôn cho số thực.",
    [(r"Tính giá trị của " + py("(17 // 5) * 2 + 17 % 5 ** 2 - 9 / 3") + r".", [
      r"Trong ngoặc: $17 // 5 = 3$.",
      r"Luỹ thừa: $5^2 = 25$; nên $17 \,\%\, 25 = 17$.",
      r"Nhân, chia: $3 \times 2 = 6$; $9 / 3 = 3.0$.",
      r"Cộng trừ: $6 + 17 - 3.0 = 20.0$.",
      r"Vậy biểu thức có giá trị <code>20.0</code> (số thực vì có phép chia /)."])]),
   (r"Viết biểu thức toán học bằng Python", r"Thay dấu nhân bằng <code>*</code>, phân số bằng <code>/</code> kèm ngoặc cho tử và mẫu, luỹ thừa bằng <code>**</code>.",
    [(r"Viết bằng Python: $\dfrac{a + b}{2} + c^3$ và $\dfrac{1}{x\,y}$.", [
      r"$\dfrac{a+b}{2}$ phải có ngoặc ở tử: <code>(a + b) / 2</code>.",
      r"$c^3$ viết <code>c ** 3</code>; $\dfrac{1}{xy}$ viết <code>1 / (x * y)</code> (không viết 1 / x * y vì sẽ thành $\dfrac{1}{x} \cdot y$).",
      r"Vậy hai biểu thức là <code>(a + b) / 2 + c ** 3</code> và <code>1 / (x * y)</code>."])]),
  ]),
 U(r"Bài 17. Biến và lệnh gán", [
   r"<b>Biến</b> là tên dùng để lưu trữ và tham chiếu đến một giá trị trong bộ nhớ. Quy tắc đặt tên: chỉ gồm chữ cái, chữ số, dấu gạch dưới <code>_</code>; không bắt đầu bằng chữ số; phân biệt chữ hoa, thường (<code>Tong</code> khác <code>tong</code>); không trùng <b>từ khoá</b> (if, for, while, def, True…).",
   r"<b>Lệnh gán</b>: <code>tên_biến = biểu thức</code> – tính biểu thức bên phải rồi gán kết quả cho biến bên trái. Dấu = là gán, không phải “bằng nhau”: <code>x = x + 1</code> nghĩa là tăng x thêm 1. Gán nhiều biến: <code>a, b = 3, 5</code>; đổi chỗ hai biến: <code>a, b = b, a</code>.",
   r"Python tự xác định <b>kiểu dữ liệu</b> theo giá trị gán: <code>int</code> (số nguyên, ví dụ 10), <code>float</code> (số thực, ví dụ 2.5), <code>str</code> (xâu, ví dụ \"Hà Nội\"), <code>bool</code> (True/False). Hàm <code>type()</code> cho biết kiểu.",
   r"Lưu ý hay nhầm: dùng biến chưa được gán sẽ gây lỗi NameError; số thực viết bằng dấu chấm (2.5) chứ không dùng dấu phẩy.",
  ], S(380, 150, codefig(["a, b = 3, 5", "a, b = b, a", "c = a * 2 + b"], x=24, y=24, W=190), *[R(240, 16 + 42 * i, 50, 30, "s f1" if i < 2 else "s f2", 4) + T(225, 36 + 42 * i, n, "t b") + T(265, 36 + 42 * i, v, "t") for i, (n, v) in enumerate([("a", "5"), ("b", "3"), ("c", "13")])], T(300, 36, "(trước: 3)", "t sm g", "start"), T(300, 78, "(trước: 5)", "t sm g", "start"), cap="Giá trị các biến sau khi thực hiện ba lệnh gán"),
  [(r"Kiểm tra tên biến hợp lệ", r"Kiểm tra lần lượt: chỉ có chữ, số, <code>_</code>; kí tự đầu không phải số; không có dấu cách; không trùng từ khoá.",
    [(r"Tên nào hợp lệ: <code>diem_tb</code>, <code>2x</code>, <code>so luong</code>, <code>_dem</code>, <code>for</code>, <code>Tong1</code>?", [
      r"<code>diem_tb</code>, <code>_dem</code>, <code>Tong1</code>: chỉ gồm chữ, số, gạch dưới, không bắt đầu bằng số ⇒ hợp lệ.",
      r"<code>2x</code> bắt đầu bằng chữ số; <code>so luong</code> có dấu cách; <code>for</code> là từ khoá ⇒ không hợp lệ.",
      r"Vậy có 3 tên hợp lệ: <code>diem_tb</code>, <code>_dem</code>, <code>Tong1</code>."])]),
   (r"Theo dõi giá trị biến sau dãy lệnh gán", r"Thực hiện từng lệnh từ trên xuống, ghi lại giá trị mới của biến sau mỗi lệnh; vế phải dùng giá trị hiện tại.",
    [(r"Sau đoạn lệnh sau, x và y bằng bao nhiêu? " + py("""
x = 4
y = x * 3
x = x + y
y = x - y
x = x - y
print(x, y)
"""), [
      r"$x = 4$; $y = 12$.",
      r"$x = 4 + 12 = 16$; $y = 16 - 12 = 4$.",
      r"$x = 16 - 4 = 12$.",
      r"Vậy chương trình in <code>12 4</code>: giá trị hai biến đã được đổi chỗ."])]),
  ]),
 U(r"Bài 18. Các lệnh vào ra đơn giản", [
   r"<b>Lệnh xuất</b> <code>print(giá_trị_1, giá_trị_2, …)</code> in các giá trị cách nhau một dấu cách rồi xuống dòng. Tham số <code>sep</code> thay kí tự ngăn cách, <code>end</code> thay kí tự kết thúc. Ví dụ " + py('print("Tổng là", 5 + 3, sep=": ")') + r" in <code>Tổng là: 8</code>.",
   r"<b>Lệnh nhập</b> <code>input(lời_nhắc)</code> đọc một dòng từ bàn phím và luôn trả về <b>xâu</b> (str). Muốn tính toán phải chuyển kiểu: <code>int(input())</code>, <code>float(input())</code>.",
   r"Hàm chuyển kiểu: <code>int()</code> (về số nguyên, <code>int(3.9)</code> = 3), <code>float()</code>, <code>str()</code>, <code>bool()</code>. Lỗi hay gặp: quên chuyển kiểu, khi nhập 2 và 3 thì <code>a + b</code> cho xâu \"23\" chứ không phải 5.",
   r"Cấu trúc chương trình đơn giản: <b>nhập</b> dữ liệu → <b>xử lí</b> → <b>xuất</b> kết quả.",
  ], S(380, 150, codefig(['r = float(input("Bán kính: "))', "S = 3.14 * r * r", 'print("Diện tích:", S)'], x=24, y=24, W=380), R(14, 82, 352, 54, "s f2", 6), T(24, 102, "Bán kính: 2", "t sm", "start"), T(24, 122, "Diện tích: 12.56", "t sm", "start"), T(300, 102, "← người dùng gõ 2", "t sm a", "start"), cap="Chương trình nhập – xử lí – xuất và màn hình khi chạy"),
  [(r"Viết chương trình nhập – xử lí – xuất", r"Xác định dữ liệu vào (nhập và chuyển kiểu), công thức xử lí, kết quả cần in.",
    [(r"Viết chương trình nhập chiều dài, chiều rộng hình chữ nhật (số thực), in chu vi và diện tích.", [
      r"Nhập hai số thực bằng <code>float(input())</code>; chu vi $= 2(a + b)$, diện tích $= a \cdot b$.",
      r"Chương trình: " + py("""
a = float(input("Chiều dài: "))
b = float(input("Chiều rộng: "))
print("Chu vi:", 2 * (a + b))
print("Diện tích:", a * b)
""", inp=("5", "3")),
      r"Chạy thử: nhập 5 và 3 ⇒ in <code>Chu vi: 16.0</code> và <code>Diện tích: 15.0</code>.",
      r"Vậy chương trình gồm 2 lệnh nhập có chuyển kiểu và 2 lệnh in kết quả."])]),
   (r"Dự đoán kết quả lệnh print và input", r"Nhớ input() trả về xâu; phép + với hai xâu là nối xâu, với hai số là cộng.",
    [(r"Người dùng nhập 2 rồi 3. Chương trình in gì? " + py("""
a = input()
b = input()
print(a + b, int(a) + int(b))
""", inp=("2", "3")), [
      r"<code>a</code>, <code>b</code> là xâu \"2\", \"3\" ⇒ <code>a + b</code> là nối xâu, được \"23\".",
      r"<code>int(a) + int(b)</code> $= 2 + 3 = 5$.",
      r"Vậy chương trình in <code>23 5</code>."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5 (phần 2). Cấu trúc rẽ nhánh và lặp", [
  r"Biểu thức lôgic, câu lệnh if, if – else, if – elif – else.",
  r"Lặp với số lần biết trước: for và range(); lặp với số lần chưa biết trước: while.",
 ], [
 U(r"Bài 19. Câu lệnh rẽ nhánh if", [
   r"Phép so sánh: <code>==</code> (bằng), <code>!=</code> (khác), <code>&lt;</code>, <code>&gt;</code>, <code>&lt;=</code>, <code>&gt;=</code>; kết quả là True hoặc False. Kết hợp bằng <code>and</code>, <code>or</code>, <code>not</code>. Lưu ý: so sánh bằng dùng <code>==</code>, không dùng <code>=</code>.",
   r"Dạng thiếu: <code>if điều_kiện:</code> rồi khối lệnh thụt lề – chỉ thực hiện khi điều kiện đúng. Dạng đủ: <code>if … : … else: …</code> – điều kiện sai thì làm khối sau <code>else</code>.",
   r"Nhiều nhánh: <code>if … elif … elif … else</code>; Python kiểm tra lần lượt từ trên xuống, gặp điều kiện đúng đầu tiên thì thực hiện khối đó và bỏ qua các nhánh còn lại.",
   r"Khối lệnh được xác định bằng <b>thụt lề</b> (thường 4 dấu cách) sau dấu hai chấm. Thiếu dấu <code>:</code> hoặc thụt lề sai sẽ gây lỗi cú pháp.",
  ], S(380, 160, P([(190, 8), (280, 38), (190, 68), (100, 38)], "s f2"), T(190, 43, "n % 2 == 0 ?", "t sm"), R(10, 92, 130, 28, "s", 6), T(75, 111, "print(\"chẵn\")", "t sm"), R(240, 92, 130, 28, "s", 6), T(305, 111, "print(\"lẻ\")", "t sm"), Ar(100, 38, 75, 92), Ar(280, 38, 305, 92), T(70, 62, "True", "t sm a"), T(312, 62, "False", "t sm a"), L(75, 120, 75, 140, "s"), L(305, 120, 305, 140, "s"), L(75, 140, 305, 140, "s"), Ar(190, 140, 190, 156, "s"), cap="Sơ đồ khối của câu lệnh if – else kiểm tra số chẵn, lẻ"),
  [(r"Viết chương trình rẽ nhánh nhiều trường hợp", r"Liệt kê các trường hợp theo thứ tự, mỗi trường hợp một nhánh <code>if/elif</code>, trường hợp còn lại dùng <code>else</code>.",
    [(r"Nhập điểm trung bình $d$ ($0 \le d \le 10$). In xếp loại: Tốt nếu $d \ge 8$; Khá nếu $6{,}5 \le d < 8$; Đạt nếu $5 \le d < 6{,}5$; còn lại Chưa đạt.", [
      r"Kiểm tra từ mức cao xuống: nhánh sau chỉ được xét khi nhánh trước sai nên không cần viết cận trên.",
      r"Chương trình: " + py("""
d = float(input("Điểm: "))
if d >= 8:
    print("Tốt")
elif d >= 6.5:
    print("Khá")
elif d >= 5:
    print("Đạt")
else:
    print("Chưa đạt")
""", inp=("7",)),
      r"Chạy thử với $d = 7$: $7 \ge 8$ sai, $7 \ge 6{,}5$ đúng ⇒ in <code>Khá</code>.",
      r"Vậy dùng if – elif – else với các điều kiện xếp từ cao xuống thấp."])]),
   (r"Dự đoán kết quả câu lệnh if", r"Tính giá trị điều kiện với dữ liệu cụ thể; chỉ thực hiện khối lệnh của nhánh đúng đầu tiên.",
    [(r"Chương trình sau in gì? " + py("""
a, b = 7, 12
if a > b and a % 2 == 1:
    print("A")
elif a < b or b % 5 == 0:
    print("B")
else:
    print("C")
"""), [
      r"Nhánh 1: $a > b$ là $7 > 12$ sai ⇒ cả biểu thức <code>and</code> sai.",
      r"Nhánh 2: $a < b$ đúng ⇒ biểu thức <code>or</code> đúng, thực hiện in \"B\" và bỏ qua else.",
      r"Vậy chương trình in <code>B</code>."])]),
  ]),
 U(r"Bài 20. Câu lệnh lặp for", [
   r"Lặp với <b>số lần biết trước</b>: " + py("""
for i in range(n):
    khối_lệnh
""", err=True) + r" – biến <code>i</code> lần lượt nhận các giá trị của vùng giá trị, mỗi giá trị thực hiện khối lệnh một lần.",
   r"Hàm <code>range()</code>: <code>range(n)</code> cho $0, 1, …, n-1$ (n giá trị); <code>range(a, b)</code> cho $a, a+1, …, b-1$ (không có $b$); <code>range(a, b, k)</code> cho $a, a+k, a+2k, …$ nhỏ hơn $b$ (k âm thì đếm lùi, lớn hơn $b$).",
   r"Mẫu tính tổng: khởi tạo <code>S = 0</code> trước vòng lặp, mỗi lần lặp <code>S = S + giá_trị</code>. Mẫu đếm: <code>dem = 0</code>, gặp phần tử thoả điều kiện thì <code>dem = dem + 1</code>. Tính tích thì khởi tạo bằng 1.",
   r"Lỗi hay gặp: nhầm <code>range(1, n)</code> là đến $n$ (thực ra chỉ đến $n - 1$); khởi tạo biến tổng bên trong vòng lặp làm mất kết quả.",
  ], S(380, 130, table(10, 10, [["Lệnh range", "Các giá trị", "Số giá trị"], ["range(5)", "0, 1, 2, 3, 4", "5"], ["range(2, 7)", "2, 3, 4, 5, 6", "5"], ["range(1, 10, 3)", "1, 4, 7", "3"], ["range(10, 0, -2)", "10, 8, 6, 4, 2", "5"]], [120, 150, 90]), cap="Các giá trị sinh ra bởi hàm range()"),
  [(r"Tính tổng, đếm bằng vòng lặp for", r"Khởi tạo biến kết quả; dùng <code>for</code> duyệt đúng phạm vi; cập nhật trong thân vòng lặp; in sau vòng lặp (không thụt lề).",
    [(r"Nhập số nguyên dương $n$, tính tổng các số chia hết cho 3 trong đoạn từ 1 đến $n$.", [
      r"Duyệt <code>i</code> từ 1 đến $n$ bằng <code>range(1, n + 1)</code>; nếu <code>i % 3 == 0</code> thì cộng vào S.",
      r"Chương trình: " + py("""
n = int(input())
S = 0
for i in range(1, n + 1):
    if i % 3 == 0:
        S = S + i
print(S)
""", inp=("10",)),
      r"Chạy thử $n = 10$: $S = 3 + 6 + 9 = 18$.",
      r"Vậy chương trình in <code>18</code> khi $n = 10$ (cách khác: <code>for i in range(3, n + 1, 3)</code>)."])]),
   (r"Xác định số lần lặp và kết quả", r"Liệt kê các giá trị của range, lập bảng giá trị biến sau mỗi lần lặp.",
    [(r"Chương trình sau in gì? " + py("""
t = 1
for k in range(1, 10, 3):
    t = t * k
print(t)
"""), [
      r"<code>range(1, 10, 3)</code> cho các giá trị 1, 4, 7 ⇒ lặp 3 lần.",
      r"$t = 1 \cdot 1 = 1$; $t = 1 \cdot 4 = 4$; $t = 4 \cdot 7 = 28$.",
      r"Vậy chương trình in <code>28</code>."])]),
  ]),
 U(r"Bài 21. Câu lệnh lặp while", [
   r"Lặp với <b>số lần chưa biết trước</b>: <code>while điều_kiện:</code> rồi khối lệnh thụt lề. Trước mỗi lần lặp, Python kiểm tra điều kiện; còn đúng thì thực hiện khối lệnh, sai thì thoát vòng lặp.",
   r"Trong thân vòng lặp phải có lệnh làm thay đổi điều kiện, nếu không sẽ <b>lặp vô hạn</b>. Nếu điều kiện sai ngay từ đầu thì khối lệnh không được thực hiện lần nào.",
   r"Mọi vòng <code>for</code> đều viết lại được bằng <code>while</code> (dùng biến đếm), nhưng <code>while</code> thích hợp hơn khi không biết trước số lần: kiểm tra dữ liệu nhập, tách chữ số, tìm số nhỏ nhất thoả điều kiện… Lệnh <code>break</code> dùng để thoát ngay khỏi vòng lặp.",
  ], S(380, 190, flow([("o", "Bắt đầu"), ("d", "Điều kiện đúng?"), ("r", "Thực hiện khối lệnh"), ("o", "Kết thúc")], x=115, w=150, h=24, gap=20), L(115, 104, 60, 104, "s a"), L(60, 104, 60, 60, "s a"), Ar(60, 60, 105, 60, "s a"), T(275, 56, "Sai", "t sm a", "start"), L(275, 60, 320, 60, "s a"), L(320, 60, 320, 144, "s a"), Ar(320, 144, 265, 144, "s a"), T(200, 92, "Đúng", "t sm a", "start"), cap="Sơ đồ khối của vòng lặp while: lặp khi điều kiện còn đúng"),
  [(r"Dùng while khi chưa biết số lần lặp", r"Xác định điều kiện tiếp tục lặp; khởi tạo biến trước vòng lặp; cập nhật biến trong thân để điều kiện có lúc sai.",
    [(r"Gửi tiết kiệm 100 triệu đồng, lãi suất 6% mỗi năm (lãi nhập gốc). Sau ít nhất bao nhiêu năm số tiền đạt từ 150 triệu đồng trở lên?", [
      r"Chưa biết số năm ⇒ dùng while, lặp khi tiền còn dưới 150.",
      r"Chương trình: " + py("""
tien = 100
nam = 0
while tien < 150:
    tien = tien * 1.06
    nam = nam + 1
print(nam)
"""),
      r"Sau 6 năm: $100 \cdot 1{,}06^6 \approx 141{,}9$; sau 7 năm: $\approx 150{,}4 \ge 150$ ⇒ dừng.",
      r"Vậy chương trình in <code>7</code>: cần ít nhất 7 năm."])]),
   (r"Tách các chữ số của số nguyên", r"Lặp khi $n > 0$: lấy chữ số cuối <code>n % 10</code>, bỏ chữ số cuối <code>n = n // 10</code>.",
    [(r"Viết chương trình tính tổng các chữ số của số nguyên dương $n$ nhập từ bàn phím.", [
      r"Chương trình: " + py("""
n = int(input())
tong = 0
while n > 0:
    tong = tong + n % 10
    n = n // 10
print(tong)
""", inp=("2025",)),
      r"Chạy thử $n = 2025$: cộng lần lượt 5, 2, 0, 2; $n$ giảm dần 202, 20, 2, 0 thì dừng.",
      r"Vậy với $n = 2025$ chương trình in <code>9</code>."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5 (phần 3). Kiểu dữ liệu danh sách và xâu kí tự", [
  r"Danh sách (list): tạo, truy cập theo chỉ số, duyệt; các lệnh append, insert, remove, clear, toán tử in.",
  r"Xâu kí tự (str): chỉ số, độ dài, duyệt, xâu con; các lệnh find, split, join, upper, lower.",
 ], [
 U(r"Bài 22. Kiểu dữ liệu danh sách", [
   r"<b>Danh sách</b> (list) là dãy các phần tử có thứ tự, viết trong ngoặc vuông, cách nhau dấu phẩy: <code>A = [5, 8, 2, 9]</code>; phần tử có thể khác kiểu: <code>[1, \"An\", 7.5]</code>; danh sách rỗng <code>[]</code>.",
   r"<b>Chỉ số</b> bắt đầu từ 0: <code>A[0]</code> là phần tử đầu, <code>A[len(A) - 1]</code> (hay <code>A[-1]</code>) là phần tử cuối. <code>len(A)</code> cho số phần tử. Truy cập chỉ số không tồn tại gây lỗi IndexError.",
   r"Danh sách <b>thay đổi được</b>: <code>A[1] = 10</code> gán lại phần tử. Thêm vào cuối: <code>A.append(x)</code>. Xoá phần tử theo chỉ số: <code>del A[i]</code>.",
   r"<b>Duyệt</b> danh sách: theo chỉ số <code>for i in range(len(A))</code> (dùng <code>A[i]</code>), hoặc trực tiếp theo phần tử <code>for x in A</code>. Hàm có sẵn: <code>sum(A)</code>, <code>max(A)</code>, <code>min(A)</code>.",
  ], S(380, 110, cells(70, 34, ["5", "8", "2", "9", "4"], w=48, top=["A[0]", "A[1]", "A[2]", "A[3]", "A[4]"], bot=["-5", "-4", "-3", "-2", "-1"], hi=(0, 4)), T(60, 54, "A =", "t b", "end"), T(330, 50, "chỉ số", "t sm a", "start"), T(330, 66, "dương", "t sm a", "start"), T(330, 92, "chỉ số âm", "t sm g", "start"), cap="Danh sách A = [5, 8, 2, 9, 4]: chỉ số từ 0 đến 4, hoặc từ -5 đến -1"),
  [(r"Truy cập và duyệt danh sách", r"Dùng chỉ số (bắt đầu từ 0) để đọc/gán; dùng <code>for</code> để duyệt và tính tổng, đếm, tìm lớn nhất.",
    [(r"Cho <code>A = [5, 8, 2, 9, 4]</code>. Viết chương trình đếm số phần tử chẵn và tính trung bình cộng của A.", [
      r"Chương trình: " + py("""
A = [5, 8, 2, 9, 4]
dem = 0
for x in A:
    if x % 2 == 0:
        dem = dem + 1
print(dem, sum(A) / len(A))
"""),
      r"Các số chẵn: 8, 2, 4 ⇒ dem = 3; tổng $= 28$, số phần tử 5 ⇒ trung bình $= 5{,}6$.",
      r"Vậy chương trình in <code>3 5.6</code>."])]),
   (r"Dự đoán kết quả thao tác với danh sách", r"Thực hiện từng lệnh, vẽ lại danh sách sau mỗi lệnh; nhớ chỉ số bắt đầu từ 0.",
    [(r"Chương trình sau in gì? " + py("""
B = [3, 1, 4]
B.append(1)
B[0] = B[1] + B[2]
del B[1]
print(B, len(B))
"""), [
      r"Sau append: <code>[3, 1, 4, 1]</code>.",
      r"<code>B[0] = 1 + 4 = 5</code> ⇒ <code>[5, 1, 4, 1]</code>.",
      r"<code>del B[1]</code> xoá phần tử chỉ số 1 ⇒ <code>[5, 4, 1]</code>.",
      r"Vậy chương trình in <code>[5, 4, 1] 3</code>."])]),
  ]),
 U(r"Bài 23. Một số lệnh làm việc với dữ liệu danh sách", [
   r"<code>A.insert(k, x)</code>: chèn <code>x</code> vào vị trí chỉ số <code>k</code>, các phần tử từ vị trí k trở đi lùi sang phải. <code>A.remove(x)</code>: xoá phần tử <b>đầu tiên</b> có giá trị <code>x</code> (lỗi ValueError nếu không có). <code>A.clear()</code>: xoá hết, A thành <code>[]</code>.",
   r"Toán tử <code>in</code>: <code>x in A</code> trả về True nếu x có trong A. Kết hợp với remove để xoá an toàn: <code>if x in A: A.remove(x)</code>.",
   r"Một số lệnh khác: <code>A.pop()</code> lấy ra và xoá phần tử cuối; <code>A.index(x)</code> cho chỉ số lần xuất hiện đầu tiên của x; <code>A.count(x)</code> đếm số lần xuất hiện; <code>A.sort()</code> sắp xếp tăng dần; <code>A.reverse()</code> đảo ngược.",
   r"Tạo danh sách bằng cách nhập: bắt đầu <code>A = []</code>, lặp và <code>A.append(...)</code>; hoặc nhập trên một dòng: <code>A = [int(x) for x in input().split()]</code>.",
  ], S(380, 150, T(14, 30, "A = [3, 7, 5]", "t sm", "start"), cells(150, 12, ["3", "7", "5"], w=36, h=26), T(14, 78, "A.insert(1, 9)", "t sm", "start"), cells(150, 60, ["3", "9", "7", "5"], w=36, h=26, hi=(1,)), T(14, 126, "A.remove(7)", "t sm", "start"), cells(150, 108, ["3", "9", "5"], w=36, h=26), T(310, 78, "chèn 9", "t sm a"), T(310, 126, "xoá 7", "t sm a"), cap="Danh sách thay đổi sau các lệnh insert và remove"),
  [(r"Thực hiện chuỗi lệnh trên danh sách", r"Ghi lại danh sách sau từng lệnh; remove xoá giá trị (lần đầu), del/pop xoá theo vị trí, insert chèn theo chỉ số.",
    [(r"Chương trình sau in gì? " + py("""
A = [2, 5, 2, 8]
A.insert(0, 6)
A.remove(2)
print(A, 2 in A, A.count(2))
"""), [
      r"Sau insert(0, 6): <code>[6, 2, 5, 2, 8]</code>.",
      r"remove(2) chỉ xoá số 2 đầu tiên: <code>[6, 5, 2, 8]</code>.",
      r"Vẫn còn một số 2 ⇒ <code>2 in A</code> là True, <code>A.count(2)</code> là 1.",
      r"Vậy chương trình in <code>[6, 5, 2, 8] True 1</code>."])]),
   (r"Nhập danh sách và lọc phần tử", r"Tạo danh sách rỗng, nhập từng phần tử bằng append; duyệt danh sách gốc, chép phần tử thoả điều kiện sang danh sách mới.",
    [(r"Nhập một dòng các số nguyên cách nhau dấu cách. In danh sách các số dương theo thứ tự tăng dần.", [
      r"Chương trình: " + py("""
A = [int(x) for x in input().split()]
B = []
for x in A:
    if x > 0:
        B.append(x)
B.sort()
print(B)
""", inp=("4 -2 9 0 1",)),
      r"Chạy thử với dòng <code>4 -2 9 0 1</code>: các số dương 4, 9, 1; sau khi sắp xếp là 1, 4, 9.",
      r"Vậy chương trình in <code>[1, 4, 9]</code>."])]),
  ]),
 U(r"Bài 24. Xâu kí tự", [
   r"<b>Xâu kí tự</b> (str) là dãy kí tự đặt trong cặp nháy đơn hoặc nháy kép: <code>\"Tin học\"</code>, <code>'10A1'</code>; xâu rỗng <code>\"\"</code>. <code>len(s)</code> cho số kí tự (dấu cách cũng là một kí tự).",
   r"Truy cập kí tự bằng chỉ số từ 0: <code>s[0]</code> là kí tự đầu, <code>s[-1]</code> là kí tự cuối. Xâu <b>không thay đổi được</b>: lệnh <code>s[0] = \"A\"</code> gây lỗi TypeError; muốn sửa phải tạo xâu mới.",
   r"Phép toán: nối xâu <code>+</code> (<code>\"ab\" + \"cd\"</code> là \"abcd\"), lặp xâu <code>*</code> (<code>\"ab\" * 3</code> là \"ababab\"), kiểm tra xâu con <code>in</code> (<code>\"học\" in \"Tin học\"</code> là True), so sánh xâu theo thứ tự từ điển.",
   r"Duyệt xâu: <code>for c in s</code> (từng kí tự) hoặc <code>for i in range(len(s))</code> (theo chỉ số).",
  ], S(380, 110, cells(70, 34, ["P", "y", "t", "h", "o", "n"], w=42, top=[str(i) for i in range(6)], bot=["-6", "-5", "-4", "-3", "-2", "-1"]), T(60, 54, "s =", "t b", "end"), T(330, 54, "len(s) = 6", "t sm", "start"), cap="Xâu s = \"Python\": mỗi kí tự có một chỉ số"),
  [(r"Duyệt xâu để đếm, tạo xâu mới", r"Duyệt từng kí tự; kiểm tra điều kiện; đếm bằng biến đếm hoặc tạo xâu mới bằng phép nối.",
    [(r"Nhập một xâu, đếm số chữ số trong xâu và tạo xâu đảo ngược.", [
      r"Kí tự <code>c</code> là chữ số nếu <code>\"0\" &lt;= c &lt;= \"9\"</code> (hoặc <code>c.isdigit()</code>); đảo ngược: ghép c vào <b>trước</b> xâu kết quả.",
      r"Chương trình: " + py("""
s = input()
dem = 0
dao = ""
for c in s:
    if "0" <= c <= "9":
        dem = dem + 1
    dao = c + dao
print(dem, dao)
""", inp=("lop10A2",)),
      r"Chạy thử với <code>lop10A2</code>: có 3 chữ số (1, 0, 2); xâu đảo là <code>2A01pol</code>.",
      r"Vậy chương trình in <code>3 2A01pol</code>."])]),
   (r"Dự đoán kết quả phép toán trên xâu", r"Xác định chỉ số từ 0, độ dài tính cả dấu cách; + là nối, * là lặp.",
    [(r"Với <code>s = \"Ha Noi\"</code>, các lệnh sau in gì? " + py("""
s = "Ha Noi"
print(len(s), s[3], s[-1])
print(s[0] + s[3] * 2)
"""), [
      r"<code>len(s)</code> = 6 (tính cả dấu cách); <code>s[3]</code> là \"N\" (H-0, a-1, cách-2, N-3); <code>s[-1]</code> là \"i\".",
      r"<code>s[0] + s[3] * 2</code> = \"H\" + \"NN\" = \"HNN\".",
      r"Vậy hai dòng in ra là <code>6 N i</code> và <code>HNN</code>."])]),
  ]),
 U(r"Bài 25. Một số lệnh làm việc với xâu kí tự", [
   r"<b>Xâu con</b> (cắt lát): <code>s[m:n]</code> lấy các kí tự từ chỉ số m đến <b>n − 1</b>; <code>s[:n]</code> từ đầu; <code>s[m:]</code> đến hết; <code>s[::-1]</code> là xâu đảo ngược.",
   r"<code>s.find(t)</code> trả về chỉ số đầu tiên mà xâu <code>t</code> xuất hiện trong <code>s</code>, không có thì trả về $-1$; <code>s.find(t, k)</code> tìm từ chỉ số k.",
   r"<code>s.split()</code> tách xâu thành danh sách các từ (mặc định theo dấu cách); <code>s.split(\",\")</code> tách theo dấu phẩy. <code>\"kí_tự_nối\".join(danh_sách_xâu)</code> nối các xâu trong danh sách thành một xâu.",
   r"Một số lệnh khác: <code>s.upper()</code>, <code>s.lower()</code> (đổi hoa, thường), <code>s.strip()</code> (bỏ dấu cách hai đầu), <code>s.replace(a, b)</code> (thay a bằng b), <code>s.count(t)</code>. Các lệnh này trả về xâu mới, không sửa xâu gốc.",
  ], S(400, 130, R(20, 14, 170, 28, "s f1", 6), T(105, 33, "\"Hà Nội mùa thu\"", "t sm"), Ar(190, 28, 222, 28), T(206, 20, "split()", "t sm a"), *[R(226 + 42 * i, 14, 40, 28, "s", 0) + T(246 + 42 * i, 33, w, "t sm") for i, w in enumerate(["Hà", "Nội", "mùa", "thu"])], *[R(226 + 42 * i, 84, 40, 28, "s", 0) + T(246 + 42 * i, 103, w, "t sm") for i, w in enumerate(["Hà", "Nội", "mùa", "thu"])], Ar(226, 98, 194, 98), T(210, 120, "\"-\".join(...)", "t sm a"), R(20, 84, 170, 28, "s f2", 6), T(105, 103, "\"Hà-Nội-mùa-thu\"", "t sm"), cap="split() tách xâu thành danh sách từ; join() nối danh sách thành xâu"),
  [(r"Sử dụng split, join, find, xâu con", r"Chọn lệnh theo yêu cầu: tách từ ⇒ split; ghép ⇒ join; tìm vị trí ⇒ find; lấy một đoạn ⇒ s[m:n].",
    [(r"Nhập họ và tên (các từ cách nhau dấu cách). In tên (từ cuối) và tên viết tắt gồm chữ cái đầu của mỗi từ, viết hoa.", [
      r"Tách từ: <code>ds = s.split()</code>; tên là <code>ds[-1]</code>; chữ cái đầu của mỗi từ là <code>w[0]</code>.",
      r"Chương trình: " + py("""
s = input()
ds = s.split()
tat = ""
for w in ds:
    tat = tat + w[0]
print(ds[-1], tat.upper())
""", inp=("nguyen van an",)),
      r"Chạy thử với <code>nguyen van an</code>: ds = ['nguyen', 'van', 'an']; tên là \"an\", viết tắt \"NVA\".",
      r"Vậy chương trình in <code>an NVA</code>."])]),
   (r"Dự đoán kết quả lệnh xâu", r"Đếm chỉ số cẩn thận; s[m:n] không lấy kí tự ở chỉ số n; find trả −1 khi không thấy.",
    [(r"Chương trình sau in gì? " + py("""
s = "tin hoc lop 10"
print(s[4:7], s.find("lop"), s.find("x"))
print("-".join(s.split()[::-1]))
"""), [
      r"<code>s[4:7]</code> gồm chỉ số 4, 5, 6 là \"hoc\"; \"lop\" bắt đầu ở chỉ số 8; \"x\" không có ⇒ $-1$.",
      r"<code>s.split()</code> = ['tin', 'hoc', 'lop', '10'], đảo ngược thành ['10', 'lop', 'hoc', 'tin'], nối bằng \"-\".",
      r"Vậy hai dòng in ra là <code>hoc 8 -1</code> và <code>10-lop-hoc-tin</code>."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5 (phần 4). Chương trình con – hàm trong Python", [
  r"Hàm có sẵn và hàm tự định nghĩa bằng def; lệnh return.",
  r"Tham số, đối số; cách truyền giá trị cho hàm.",
  r"Phạm vi của biến: biến cục bộ, biến toàn cục, từ khoá global.",
 ], [
 U(r"Bài 26. Hàm trong Python", [
   r"<b>Hàm</b> là một khối lệnh được đặt tên, thực hiện một nhiệm vụ cụ thể và có thể gọi nhiều lần. Lợi ích: chia bài toán lớn thành phần nhỏ, tránh lặp mã, dễ đọc, dễ sửa, dùng lại.",
   r"<b>Hàm có sẵn</b>: <code>print()</code>, <code>input()</code>, <code>len()</code>, <code>abs()</code>, <code>max()</code>, <code>min()</code>, <code>sum()</code>, <code>round()</code>, <code>int()</code>…; hàm trong thư viện cần <code>import</code>, ví dụ <code>import math</code> rồi dùng <code>math.sqrt(x)</code>.",
   r"<b>Hàm tự định nghĩa</b>: " + py("""
def ten_ham(tham_so):
    khối_lệnh
    return giá_trị
""", err=True) + r" Lệnh <code>return</code> kết thúc hàm và trả giá trị về nơi gọi; hàm không có return trả về <code>None</code> (chỉ thực hiện công việc, ví dụ in ra màn hình).",
   r"Hàm phải được định nghĩa <b>trước</b> khi gọi. Gọi hàm: <code>ten_ham(giá_trị)</code>; hàm có trả về thường dùng trong biểu thức: <code>y = ten_ham(3) + 1</code>.",
  ], S(380, 110, R(20, 34, 80, 40, "s f2", 6), T(60, 52, "đầu vào", "t sm"), T(60, 67, "a = 3, b = 4", "t sm"), Ar(100, 54, 140, 54), R(140, 20, 120, 68, "s f1", 10), T(200, 46, "def tong(a, b):", "t sm"), T(200, 66, "return a + b", "t sm"), Ar(260, 54, 296, 54), R(296, 34, 70, 40, "s f2", 6), T(331, 52, "kết quả", "t sm"), T(331, 67, "7", "t b"), cap="Hàm nhận dữ liệu vào qua tham số và trả kết quả bằng return"),
  [(r"Viết hàm có giá trị trả về", r"Xác định tên hàm, tham số (dữ liệu vào), giá trị trả về (kết quả); viết def, thân hàm, return; gọi hàm để kiểm tra.",
    [(r"Viết hàm <code>la_nguyen_to(n)</code> trả về True nếu $n$ là số nguyên tố, rồi in các số nguyên tố nhỏ hơn 20.", [
      r"$n$ nguyên tố khi $n \ge 2$ và không chia hết cho số nào từ 2 đến $n - 1$ (chỉ cần xét đến $\sqrt{n}$).",
      r"Chương trình: " + py("""
def la_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

for k in range(20):
    if la_nguyen_to(k):
        print(k, end=" ")
"""),
      r"Hàm gặp ước thì return False ngay; duyệt hết không có ước thì return True.",
      r"Vậy chương trình in <code>2 3 5 7 11 13 17 19</code>."])]),
   (r"Phân biệt hàm trả về giá trị và hàm không trả về", r"Hàm có <code>return giá_trị</code> dùng được trong biểu thức; hàm chỉ <code>print</code> thì trả về None.",
    [(r"Chương trình sau in gì? " + py("""
def f(x):
    return x * 2

def g(x):
    print(x * 2)

a = f(3) + 1
b = g(3)
print(a, b)
"""), [
      r"<code>f(3)</code> trả về 6 ⇒ <code>a = 7</code>.",
      r"<code>g(3)</code> in ra 6 rồi trả về None ⇒ <code>b = None</code>.",
      r"Dòng cuối in <code>7 None</code>.",
      r"Vậy màn hình hiện hai dòng: <code>6</code> và <code>7 None</code>."])]),
  ]),
 U(r"Bài 27. Tham số của hàm", [
   r"<b>Tham số</b> là các biến khai báo trong ngoặc khi định nghĩa hàm (<code>def dien_tich(a, b)</code>); <b>đối số</b> là giá trị cụ thể truyền vào khi gọi hàm (<code>dien_tich(5, 3)</code>). Khi gọi, đối số được gán cho tham số theo đúng thứ tự.",
   r"Số đối số phải khớp với số tham số (trừ tham số có giá trị mặc định), nếu không sẽ gây lỗi TypeError. Có thể truyền theo tên: <code>dien_tich(b=3, a=5)</code>.",
   r"Tham số có <b>giá trị mặc định</b>: <code>def chao(ten, loi=\"Xin chào\")</code>; khi gọi có thể bỏ đối số tương ứng. Hàm có thể trả về nhiều giá trị: <code>return a + b, a * b</code> (nhận bằng <code>x, y = ham(...)</code>).",
   r"Đối số có thể là biểu thức, biến, danh sách… Gán lại tham số kiểu số hay xâu bên trong hàm không làm thay đổi biến bên ngoài.",
  ], S(380, 130, codefig(["def dien_tich(a, b):", "    return a * b", "", "S = dien_tich(5, 3)"], x=24, y=26, dy=20, W=380), T(170, 26, "← a, b: tham số", "t sm a", "start"), T(170, 86, "← 5, 3: đối số", "t sm a", "start"), Ar(108, 92, 82, 34, "s g"), T(240, 120, "a nhận 5, b nhận 3", "t sm g"), cap="Tham số khai báo khi định nghĩa, đối số truyền vào khi gọi"),
  [(r"Viết hàm nhiều tham số", r"Mỗi dữ liệu vào là một tham số; dùng giá trị mặc định cho tham số thường cố định; trả về một hoặc nhiều giá trị.",
    [(r"Viết hàm <code>tinh(a, b)</code> trả về cả ước chung lớn nhất và bội chung nhỏ nhất của hai số nguyên dương.", [
      r"Thuật toán Euclid: lặp khi $b \ne 0$ thì $(a, b) \leftarrow (b, a \bmod b)$; khi dừng $a$ là ƯCLN. BCNN $= \dfrac{a_0 \cdot b_0}{\text{ƯCLN}}$.",
      r"Chương trình: " + py("""
def tinh(a, b):
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return x, a * b // x

u, b = tinh(12, 18)
print(u, b)
"""),
      r"Với 12 và 18: $(12, 18) \to (18, 12) \to (12, 6) \to (6, 0)$ ⇒ ƯCLN = 6; BCNN $= 216 : 6 = 36$.",
      r"Vậy chương trình in <code>6 36</code>."])]),
   (r"Xác định đối số được truyền cho tham số", r"Ghép đối số với tham số theo vị trí (hoặc theo tên); tham số thiếu đối số lấy giá trị mặc định.",
    [(r"Chương trình sau in gì? " + py("""
def luy_thua(x, n=2):
    return x ** n

print(luy_thua(3), luy_thua(2, 5), luy_thua(n=3, x=4))
"""), [
      r"<code>luy_thua(3)</code>: x = 3, n mặc định 2 ⇒ 9.",
      r"<code>luy_thua(2, 5)</code>: x = 2, n = 5 ⇒ 32.",
      r"<code>luy_thua(n=3, x=4)</code>: truyền theo tên ⇒ $4^3 = 64$.",
      r"Vậy chương trình in <code>9 32 64</code>."])]),
  ]),
 U(r"Bài 28. Phạm vi của biến", [
   r"<b>Biến cục bộ</b>: biến được gán giá trị bên trong hàm (kể cả tham số); chỉ tồn tại và dùng được trong hàm đó, mất đi khi hàm kết thúc. Bên ngoài hàm dùng biến cục bộ sẽ gây lỗi NameError.",
   r"<b>Biến toàn cục</b>: biến được gán ở chương trình chính (ngoài mọi hàm); bên trong hàm có thể <b>đọc</b> giá trị của biến toàn cục.",
   r"Nếu trong hàm có lệnh gán cho biến trùng tên với biến toàn cục thì Python tạo một biến cục bộ mới, biến toàn cục không đổi. Muốn gán lại biến toàn cục trong hàm phải khai báo <code>global tên_biến</code> ở đầu hàm.",
   r"Nên hạn chế dùng global; tốt hơn là truyền dữ liệu qua tham số và nhận kết quả qua return, giúp hàm độc lập, dễ kiểm thử.",
  ], S(380, 150, R(10, 10, 360, 130, "s", 10), T(24, 30, "Chương trình chính – biến toàn cục: x = 10", "t sm b", "start"), R(40, 46, 300, 60, "s f2", 8), T(54, 66, "def f():", "t sm", "start"), T(54, 86, "    y = x + 1   (y: biến cục bộ)", "t sm", "start"), T(24, 128, "print(y)  →  lỗi NameError: y chỉ có trong f", "t sm a", "start"), cap="Biến toàn cục dùng được trong hàm; biến cục bộ không dùng được ngoài hàm"),
  [(r"Xác định giá trị biến cục bộ, toàn cục", r"Xét từng hàm: biến nào được gán trong hàm là cục bộ (trừ khi khai báo global); biến toàn cục chỉ đổi khi có global.",
    [(r"Chương trình sau in gì? " + py("""
x = 5
def tang():
    x = 100
    return x + 1
def tang_global():
    global x
    x = x + 1
print(tang(), x)
tang_global()
print(x)
"""), [
      r"Trong <code>tang()</code>, <code>x = 100</code> tạo biến cục bộ mới, trả về 101; biến toàn cục x vẫn là 5 ⇒ dòng đầu in <code>101 5</code>.",
      r"<code>tang_global()</code> khai báo global nên tăng biến toàn cục: x thành 6.",
      r"Vậy chương trình in hai dòng: <code>101 5</code> và <code>6</code>."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5 (phần 5). Lỗi chương trình, kiểm thử và thực hành", [
  r"Ba loại lỗi: lỗi cú pháp, lỗi ngoại lệ (khi chạy), lỗi ngữ nghĩa (lôgic); xử lí ngoại lệ bằng try – except.",
  r"Kiểm thử bằng bộ dữ liệu mẫu; gỡ lỗi bằng in giá trị trung gian, chạy từng bước.",
  r"Thực hành viết chương trình hoàn chỉnh; ôn tập lập trình Python.",
 ], [
 U(r"Bài 29. Nhận biết lỗi chương trình", [
   r"<b>Lỗi cú pháp</b> (SyntaxError, IndentationError): viết sai quy tắc ngôn ngữ – thiếu dấu <code>:</code>, thiếu ngoặc, thụt lề sai, viết sai từ khoá. Python phát hiện trước khi chạy và báo dòng lỗi.",
   r"<b>Lỗi ngoại lệ</b> (lỗi khi chạy – runtime): câu lệnh đúng cú pháp nhưng không thực hiện được với dữ liệu cụ thể: chia cho 0 (ZeroDivisionError), dùng biến chưa có (NameError), sai kiểu (TypeError, ví dụ \"5\" + 3), chuyển đổi không được (ValueError, ví dụ <code>int(\"abc\")</code>), chỉ số vượt phạm vi (IndexError).",
   r"<b>Lỗi ngữ nghĩa</b> (lỗi lôgic): chương trình chạy bình thường nhưng cho kết quả sai do thuật toán hoặc công thức sai (ví dụ dùng <code>range(1, n)</code> thay vì <code>range(1, n + 1)</code>). Máy không báo lỗi nên khó phát hiện nhất.",
   r"Xử lí ngoại lệ: " + py("""
try:
    a = int(input())
    print(10 / a)
except ValueError:
    print("Phải nhập số nguyên")
except ZeroDivisionError:
    print("Không chia được cho 0")
""", inp=("0",)) + r" Nếu khối try gặp lỗi, Python chuyển sang khối except tương ứng thay vì dừng chương trình.",
  ], S(400, 130, table(10, 10, [["Loại lỗi", "Khi nào phát hiện", "Ví dụ"], ["Cú pháp", "trước khi chạy", "if x &gt; 0  (thiếu :)"], ["Ngoại lệ", "khi đang chạy", "10 / 0, int(\"abc\")"], ["Ngữ nghĩa", "khi kiểm tra kết quả", "sai công thức"]], [90, 140, 150]), cap="Ba loại lỗi chương trình"),
  [(r"Phân loại và sửa lỗi", r"Không chạy được và báo lỗi ngay ⇒ cú pháp; chạy rồi dừng với thông báo lỗi ⇒ ngoại lệ; chạy xong nhưng kết quả sai ⇒ ngữ nghĩa.",
    [(r"Chương trình tính trung bình cộng các phần tử của danh sách: " + py("""
def trung_binh(A):
    S = 0
    for x in A:
        S = S + x
    return S / len(A)
print(trung_binh([]))
""", err=True) + r" Chạy thì báo ZeroDivisionError. Lỗi thuộc loại nào và sửa thế nào?", [
      r"Chương trình đúng cú pháp, chỉ bị lỗi khi gặp danh sách rỗng (<code>len(A) = 0</code>) ⇒ lỗi ngoại lệ.",
      r"Sửa: kiểm tra trước, ví dụ thêm vào đầu hàm <code>if len(A) == 0: return 0</code> (hoặc dùng try – except).",
      r"Vậy đây là lỗi ngoại lệ chia cho 0, khắc phục bằng cách xử lí riêng trường hợp danh sách rỗng."])]),
   (r"Tìm lỗi trong đoạn chương trình", r"Đọc từng dòng: kiểm tra dấu <code>:</code>, thụt lề, ngoặc, tên biến, kiểu dữ liệu; chạy thử bằng tay với dữ liệu nhỏ.",
    [(r"Tìm các lỗi trong chương trình tính tổng từ 1 đến n: " + py("""
n = input()
for i in range(1, n)
    S = S + i
print(S)
""", err=True), [
      r"Dòng 2 thiếu dấu <code>:</code> ⇒ lỗi cú pháp.",
      r"Dòng 1: <code>input()</code> trả về xâu, <code>range</code> cần số ⇒ lỗi ngoại lệ TypeError; sửa <code>n = int(input())</code>. Biến S chưa khởi tạo ⇒ NameError; thêm <code>S = 0</code>.",
      r"<code>range(1, n)</code> bỏ sót n ⇒ lỗi ngữ nghĩa; sửa thành <code>range(1, n + 1)</code>.",
      r"Vậy có 4 lỗi; chương trình đúng: " + py("""
n = int(input())
S = 0
for i in range(1, n + 1):
    S = S + i
print(S)
""", inp=("4",))])]),
  ]),
 U(r"Bài 30. Kiểm thử và gỡ lỗi chương trình", [
   r"<b>Kiểm thử</b> (test) là chạy chương trình với các bộ dữ liệu vào đã biết trước kết quả đúng, so sánh kết quả để phát hiện lỗi. Bộ test nên gồm: trường hợp thông thường, trường hợp biên (0, 1, số âm, danh sách rỗng, giá trị lớn nhất), dữ liệu đặc biệt.",
   r"Kiểm thử chỉ giúp phát hiện lỗi chứ không chứng minh được chương trình hoàn toàn đúng; càng nhiều bộ test đa dạng càng đáng tin cậy.",
   r"<b>Gỡ lỗi</b> (debug) là tìm vị trí và sửa lỗi: đọc thông báo lỗi (loại lỗi, số dòng); in giá trị các biến trung gian bằng <code>print</code>; chạy từng bước (debugger của IDLE/Thonny), theo dõi biến; thử từng phần nhỏ (từng hàm) riêng.",
   r"Quy trình: viết chương trình → kiểm thử → phát hiện kết quả sai → khoanh vùng, gỡ lỗi → sửa → kiểm thử lại (kể cả các test đã qua).",
  ], S(400, 120, boxes([("Viết", "chương trình"), ("Kiểm thử", "bộ test"), ("Gỡ lỗi", "tìm, sửa")], y=14, w=100, gap=34, W=400), L(334, 60, 334, 96, "s a"), L(334, 96, 66, 96, "s a"), Ar(66, 96, 66, 60, "s a"), T(200, 112, "lặp lại đến khi mọi bộ test đều đúng", "t sm a"), cap="Chu trình kiểm thử và gỡ lỗi"),
  [(r"Thiết kế bộ kiểm thử", r"Liệt kê các trường hợp: thông thường, biên, đặc biệt; mỗi trường hợp ghi dữ liệu vào và kết quả mong đợi.",
    [(r"Lập bộ test cho hàm <code>max_ds(A)</code> trả về số lớn nhất trong danh sách số nguyên A.", [
      r"Thông thường: <code>[3, 9, 2]</code> → 9.",
      r"Số lớn nhất ở đầu, ở cuối: <code>[9, 1, 2]</code> → 9; <code>[1, 2, 9]</code> → 9.",
      r"Toàn số âm: <code>[-5, -2, -8]</code> → $-2$ (phát hiện lỗi nếu khởi tạo giá trị lớn nhất bằng 0).",
      r"Một phần tử <code>[7]</code> → 7; các phần tử bằng nhau <code>[4, 4]</code> → 4.",
      r"Vậy bộ test cần cả trường hợp thông thường và trường hợp biên như số âm, một phần tử, vị trí đầu – cuối."])]),
   (r"Gỡ lỗi bằng cách in giá trị trung gian", r"Thêm <code>print</code> trong vòng lặp để xem biến thay đổi thế nào, so sánh với tính tay, tìm chỗ sai khác.",
    [(r"Hàm sau cho kết quả sai với <code>[-5, -2, -8]</code>. Tìm và sửa lỗi. " + py("""
def max_ds(A):
    m = 0
    for x in A:
        if x > m:
            m = x
    return m
print(max_ds([-5, -2, -8]))
"""), [
      r"In <code>m</code> sau mỗi lần lặp thấy m luôn bằng 0 vì không phần tử âm nào lớn hơn 0 ⇒ trả về 0, sai.",
      r"Nguyên nhân: khởi tạo <code>m = 0</code>; phải khởi tạo bằng phần tử đầu <code>m = A[0]</code>.",
      r"Sau khi sửa, kiểm thử lại: <code>[-5, -2, -8]</code> → $-2$, <code>[3, 9, 2]</code> → 9 đều đúng.",
      r"Vậy lỗi là lỗi ngữ nghĩa ở giá trị khởi tạo; sửa thành <code>m = A[0]</code>."])]),
  ]),
 U(r"Bài 31 – 32. Thực hành viết chương trình đơn giản. Ôn tập lập trình Python", [
   r"Các bước giải bài toán bằng lập trình: (1) xác định bài toán – dữ liệu vào (input), kết quả ra (output); (2) thiết kế thuật toán (các bước, cấu trúc tuần tự/rẽ nhánh/lặp); (3) viết chương trình; (4) kiểm thử, gỡ lỗi; (5) hoàn thiện, viết chú thích.",
   r"Tóm tắt kiến thức: biến và kiểu dữ liệu (int, float, str, bool, list); vào ra (input, print); rẽ nhánh (if – elif – else); lặp (for với range, while); danh sách và xâu (chỉ số, len, append, split, join, find…); hàm (def, tham số, return, phạm vi biến); lỗi và kiểm thử.",
   r"Nên tách chương trình thành các hàm nhỏ, đặt tên biến có ý nghĩa, viết chú thích bằng <code>#</code>, kiểm thử từng hàm trước khi ghép lại.",
  ], S(380, 160, codefig(["def doc_diem():", "    return [float(x) for x in input().split()]", "def thong_ke(A):", "    return max(A), min(A), sum(A) / len(A)", "A = doc_diem()", "print(thong_ke(A))"], x=24, y=26, dy=22, W=380), cap="Chương trình được chia thành các hàm nhỏ"),
  [(r"Giải bài toán hoàn chỉnh bằng Python", r"Phân tích input/output → thuật toán → viết chương trình (dùng hàm) → chạy thử với dữ liệu mẫu.",
    [(r"Nhập điểm của một lớp trên một dòng. In điểm cao nhất, điểm trung bình (làm tròn 2 chữ số thập phân) và số học sinh đạt từ 5 điểm trở lên.", [
      r"Input: dãy số thực; Output: max, trung bình, số lượng $\ge 5$.",
      r"Chương trình: " + py("""
def thong_ke(A):
    dat = 0
    for x in A:
        if x >= 5:
            dat = dat + 1
    return max(A), round(sum(A) / len(A), 2), dat

A = [float(x) for x in input().split()]
cao, tb, dat = thong_ke(A)
print(cao, tb, dat)
""", inp=("7 4.5 9 6 3.5",)),
      r"Chạy thử với <code>7 4.5 9 6 3.5</code>: cao nhất 9.0; tổng 30, trung bình 6.0; số đạt: 7, 9, 6 là 3.",
      r"Vậy chương trình in <code>9.0 6.0 3</code>."])]),
   (r"Kết hợp xâu, danh sách và vòng lặp", r"Tách dữ liệu bằng split, xử lí từng phần tử trong vòng lặp, tổng hợp kết quả vào biến hoặc danh sách.",
    [(r"Nhập một câu tiếng Anh, in từ dài nhất (nếu nhiều từ cùng độ dài, in từ xuất hiện đầu tiên) và số từ của câu.", [
      r"Tách câu thành danh sách từ; duyệt, giữ từ có độ dài lớn nhất (chỉ cập nhật khi dài hơn hẳn).",
      r"Chương trình: " + py("""
tu = input().split()
dai = tu[0]
for w in tu:
    if len(w) > len(dai):
        dai = w
print(dai, len(tu))
""", inp=("I love learning Python",)),
      r"Chạy thử với <code>I love learning Python</code>: các độ dài 1, 4, 8, 6 ⇒ từ dài nhất \"learning\"; có 4 từ.",
      r"Vậy chương trình in <code>learning 4</code>."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 6. Hướng nghiệp với tin học", [
  r"Nghề thiết kế đồ hoạ máy tính: công việc, yêu cầu, nơi làm việc.",
  r"Nghề phát triển phần mềm: quy trình làm phần mềm, các vị trí công việc, yêu cầu năng lực.",
 ], [
 U(r"Bài 33. Nghề thiết kế đồ hoạ máy tính", [
   r"<b>Thiết kế đồ hoạ</b> là dùng hình ảnh, màu sắc, chữ để truyền tải thông điệp. Công việc: thiết kế nhận diện thương hiệu (logo, bộ nhận diện), ấn phẩm (poster, sách báo, bao bì), giao diện web/ứng dụng (UI/UX), minh hoạ, hoạt hình, đồ hoạ 3D, kĩ xảo phim, thiết kế trò chơi.",
   r"Yêu cầu: có năng khiếu thẩm mĩ, sáng tạo, kiên nhẫn; nắm vững nguyên tắc bố cục, màu sắc, kiểu chữ; thành thạo phần mềm (Photoshop, Illustrator, Inkscape, GIMP, Blender, Figma…); kĩ năng giao tiếp để hiểu yêu cầu khách hàng; tôn trọng bản quyền.",
   r"Nơi làm việc: công ty quảng cáo, truyền thông, xuất bản, in ấn, công ty phần mềm và trò chơi, xưởng phim, hoặc làm tự do (freelancer). Đào tạo: ngành Thiết kế đồ hoạ, Thiết kế đa phương tiện, Công nghệ đa phương tiện ở các trường đại học, cao đẳng.",
  ], S(400, 150, tree("Thiết kế đồ hoạ", [("Thương hiệu", "logo, bộ", "nhận diện"), ("Ấn phẩm", "poster,", "bao bì"), ("Giao diện", "web, ứng", "dụng UI/UX"), ("Đa phương tiện", "hoạt hình,", "3D, trò chơi")], W=400, w=92), cap="Các lĩnh vực của nghề thiết kế đồ hoạ"),
  [(r"Đánh giá sự phù hợp với nghề", r"So sánh sở thích, năng lực của bản thân với yêu cầu của nghề; xác định điều cần rèn luyện thêm.",
    [(r"Một bạn thích vẽ, hay thiết kế poster cho lớp bằng Canva, nhưng ngại trao đổi với người khác. Bạn có hợp với nghề thiết kế đồ hoạ không và cần rèn luyện gì?", [
      r"Điểm phù hợp: có năng khiếu thẩm mĩ, yêu thích sáng tạo, đã làm quen công cụ thiết kế.",
      r"Điểm cần rèn: kĩ năng giao tiếp để hiểu yêu cầu khách hàng; học phần mềm chuyên nghiệp (Inkscape, Illustrator), nguyên lí màu sắc, bố cục.",
      r"Vậy bạn có tiềm năng với nghề, cần rèn thêm giao tiếp và kĩ năng phần mềm chuyên sâu."])]),
  ]),
 U(r"Bài 34. Nghề phát triển phần mềm", [
   r"<b>Phát triển phần mềm</b> là tạo ra các chương trình, ứng dụng: ứng dụng web, ứng dụng di động, phần mềm quản lí, trò chơi, hệ thống nhúng, trí tuệ nhân tạo.",
   r"Quy trình phát triển phần mềm: <b>phân tích yêu cầu</b> → <b>thiết kế</b> → <b>lập trình</b> → <b>kiểm thử</b> → <b>triển khai và bảo trì</b>. Các vị trí: chuyên viên phân tích nghiệp vụ, kiến trúc sư phần mềm, lập trình viên (front-end, back-end, mobile), kiểm thử viên, kĩ sư vận hành, quản lí dự án.",
   r"Yêu cầu: tư duy lôgic, khả năng giải quyết vấn đề, nắm vững ngôn ngữ lập trình và cấu trúc dữ liệu, giải thuật; đọc hiểu tiếng Anh chuyên ngành; làm việc nhóm; tự học liên tục vì công nghệ thay đổi nhanh.",
   r"Đào tạo: các ngành Khoa học máy tính, Kĩ thuật phần mềm, Công nghệ thông tin, Hệ thống thông tin… Nhu cầu nhân lực lớn, có thể làm cho doanh nghiệp trong nước, nước ngoài hoặc làm việc từ xa.",
  ], S(420, 100, boxes([("Phân tích", "yêu cầu"), ("Thiết kế", "hệ thống"), ("Lập trình", "viết mã"), ("Kiểm thử", "tìm lỗi"), ("Triển khai", "bảo trì")], y=24, w=72, gap=12, W=420), cap="Quy trình phát triển phần mềm"),
  [(r"Gắn công việc với giai đoạn phát triển phần mềm", r"Xác định công việc đó tạo ra sản phẩm gì: tài liệu yêu cầu (phân tích), bản thiết kế, mã nguồn (lập trình), báo cáo lỗi (kiểm thử), cài đặt cho người dùng (triển khai).",
    [(r"Khi làm ứng dụng quản lí thư viện trường, các việc sau thuộc giai đoạn nào: (1) phỏng vấn cô thủ thư về nhu cầu mượn trả sách; (2) viết mã Python chức năng tìm sách; (3) chạy thử với 50 tình huống mượn trả để tìm lỗi; (4) cài đặt lên máy thư viện, hướng dẫn sử dụng.", [
      r"(1) Tìm hiểu nhu cầu người dùng ⇒ phân tích yêu cầu.",
      r"(2) Viết mã nguồn ⇒ lập trình.",
      r"(3) Chạy thử để phát hiện lỗi ⇒ kiểm thử.",
      r"(4) Đưa phần mềm vào sử dụng ⇒ triển khai.",
      r"Vậy bốn việc lần lượt thuộc các giai đoạn: phân tích, lập trình, kiểm thử, triển khai."])]),
  ]),
 ]),
]

G = {"10": G10}
