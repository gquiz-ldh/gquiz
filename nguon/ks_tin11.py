# Sổ tay Tin học 11 (Kết nối tri thức với cuộc sống, GDPT 2018 – phần chung và định hướng Khoa học máy tính). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
import textwrap
SUBJ = "Tin học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

_PY = []    # các đoạn mã Python trong sổ tay (dùng để tự kiểm chạy đúng)
_SQL = []   # các câu lệnh SQL trong sổ tay (dùng để tự kiểm bằng sqlite3)

def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def _code(src):
    out = []
    for l in src.split("\n"):
        n = len(l) - len(l.lstrip(" "))
        out.append("&nbsp;" * n + _esc(l.lstrip(" ")))
    return "<code>" + "<br>".join(out) + "</code>"

def py(src, inp=(), err=False):
    """Đoạn mã Python hiển thị: <br> xuống dòng, &nbsp; thụt lề, bọc trong <code>."""
    src = textwrap.dedent(src).strip("\n")
    _PY.append((src, tuple(inp), err))
    return _code(src)

def sql(src, run=True):
    """Câu lệnh SQL hiển thị (run=False: chỉ minh hoạ cú pháp, không chạy thử)."""
    src = textwrap.dedent(src).strip("\n")
    _SQL.append((src, run))
    return _code(src)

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

def stack(items, x=60, w=260, y0=8, h=34, gap=8, hi=()):
    """Các tầng xếp chồng: items là list (tiêu đề, dòng phụ)."""
    out = ""
    for i, (a, b) in enumerate(items):
        y = y0 + i * (h + gap)
        out += R(x, y, w, h, "s f1" if i in hi else "s", 6) + T(x + w / 2, y + (15 if b else h * 0.62), a, "t b") + (T(x + w / 2, y + 29, b, "t sm") if b else "")
    return out

def cells(x0, y, vals, w=40, h=28, top=None, bot=None, hi=()):
    """Dãy ô (mảng / xâu) kèm chỉ số phía trên và phía dưới."""
    out = ""
    for i, v in enumerate(vals):
        x = x0 + i * w
        out += R(x, y, w, h, "s f1" if i in hi else "s", 0) + T(x + w / 2, y + h * 0.66, _esc(str(v)), "t")
        if top: out += T(x + w / 2, y - 6, top[i], "t sm a")
        if bot: out += T(x + w / 2, y + h + 15, bot[i], "t sm")
    return out

G11 = [
# ======================================================================
CH(r"Chủ đề 1. Máy tính và xã hội tri thức", [
  r"Hệ điều hành: chức năng, lịch sử phát triển, hệ điều hành cho máy tính cá nhân và thiết bị di động; thực hành quản lí tệp, tiện ích hệ thống.",
  r"Phần mềm thương mại, phần mềm miễn phí, phần mềm nguồn mở và phần mềm chạy trên Internet.",
  r"Bên trong máy tính: bộ xử lí, bộ nhớ, thiết bị lưu trữ; cổng lôgic và mạch cộng.",
  r"Kết nối máy tính với thiết bị số qua cổng có dây và kết nối không dây.",
 ], [
 U(r"Bài 1. Hệ điều hành", [
   r"<b>Hệ điều hành</b> (HĐH) là phần mềm hệ thống được nạp đầu tiên khi bật máy, đóng vai trò cầu nối giữa người dùng, phần mềm ứng dụng và phần cứng. Không có HĐH, máy tính không thể chạy các phần mềm khác một cách thuận tiện.",
   r"Các chức năng chính: <b>quản lí tài nguyên</b> (phân phối thời gian CPU cho các tiến trình, cấp phát bộ nhớ, điều khiển thiết bị vào – ra qua trình điều khiển <i>driver</i>); <b>quản lí tệp và thư mục</b> trên thiết bị lưu trữ; <b>cung cấp giao diện</b> giao tiếp với người dùng; <b>bảo vệ hệ thống</b> (tài khoản, mật khẩu, phân quyền, tường lửa).",
   r"Lịch sử: thập niên 1950–1960 máy tính chạy theo lô (batch), chưa có giao diện tương tác; UNIX ra đời khoảng 1969–1971 (đa người dùng, đa nhiệm); MS-DOS (1981) giao diện <b>dòng lệnh</b> cho máy tính cá nhân IBM PC; Windows (1985) và macOS phổ biến giao diện <b>đồ hoạ</b> (cửa sổ, biểu tượng, chuột); Linux (1991) là HĐH nguồn mở dựa trên tư tưởng UNIX.",
   r"HĐH cho thiết bị di động: <b>Android</b> (của Google, dựa trên nhân Linux, nguồn mở, nhiều hãng điện thoại dùng) và <b>iOS</b> (của Apple, chỉ chạy trên iPhone). Đặc trưng: giao diện cảm ứng, quản lí năng lượng pin chặt chẽ, cài ứng dụng từ kho (Google Play, App Store), tích hợp cảm biến (GPS, con quay, vân tay).",
   r"Lưu ý hay nhầm: trình duyệt, Word, Zalo… là <b>phần mềm ứng dụng</b>, không phải HĐH. Một máy tính có thể cài nhiều HĐH nhưng mỗi lần khởi động chỉ chạy một HĐH (trừ khi dùng máy ảo).",
  ], S(380, 184, stack([("Người dùng", ""), ("Phần mềm ứng dụng", "trình duyệt, soạn thảo, trò chơi…"), ("Hệ điều hành", "Windows, Linux, macOS, Android, iOS"), ("Phần cứng", "CPU, bộ nhớ, ổ đĩa, thiết bị vào – ra")], hi=(2,)), Ar(35, 20, 35, 156), T(35, 176, "yêu cầu", "t sm"), Ar(345, 156, 345, 20), T(345, 176, "kết quả", "t sm"), cap="Hệ điều hành là cầu nối giữa phần mềm ứng dụng và phần cứng"),
  [(r"Nhận biết chức năng của hệ điều hành", r"Xác định tình huống liên quan đến tài nguyên nào (CPU, bộ nhớ, thiết bị, tệp, người dùng, an ninh) để gắn với chức năng tương ứng.",
    [(r"Mỗi việc sau do chức năng nào của HĐH đảm nhận? (1) Vừa nghe nhạc vừa soạn văn bản; (2) cắm chuột mới vào cổng USB là dùng được ngay; (3) yêu cầu nhập mật khẩu khi đăng nhập; (4) đổi tên một thư mục.", [
      r"(1) Nhiều chương trình chạy đồng thời, HĐH chia thời gian CPU và bộ nhớ ⇒ quản lí tài nguyên (tiến trình, bộ nhớ).",
      r"(2) HĐH nhận diện thiết bị và nạp driver ⇒ quản lí thiết bị vào – ra.",
      r"(3) Kiểm tra tài khoản người dùng ⇒ bảo vệ hệ thống.",
      r"(4) Thao tác trên cấu trúc thư mục ⇒ quản lí tệp.",
      r"Vậy bốn việc lần lượt thuộc: quản lí tiến trình – bộ nhớ, quản lí thiết bị, bảo vệ hệ thống, quản lí tệp."])]),
   (r"So sánh các loại giao diện và hệ điều hành", r"Lập bảng tiêu chí: kiểu giao diện, thiết bị dùng, nguồn mở hay không, cách cài ứng dụng.",
    [(r"So sánh giao diện dòng lệnh (MS-DOS) và giao diện đồ hoạ (Windows).", [
      r"Dòng lệnh: gõ lệnh bằng bàn phím (ví dụ <code>dir</code>, <code>copy</code>); tốn ít tài nguyên, thao tác nhanh với người thành thạo, nhưng phải nhớ cú pháp.",
      r"Đồ hoạ: thao tác với cửa sổ, biểu tượng, bảng chọn bằng chuột hoặc cảm ứng; trực quan, dễ học, nhưng cần nhiều tài nguyên phần cứng hơn.",
      r"Vậy giao diện đồ hoạ thân thiện với số đông người dùng, còn giao diện dòng lệnh vẫn được quản trị viên dùng vì nhanh và tự động hoá được."])]),
  ]),
 U(r"Bài 2. Thực hành sử dụng hệ điều hành", [
   r"<b>Tệp</b> (file) là đơn vị lưu trữ thông tin trên thiết bị nhớ, có tên và thường có <b>phần mở rộng</b> cho biết kiểu tệp: <code>.docx</code> (văn bản Word), <code>.xlsx</code> (bảng tính), <code>.pptx</code> (trình chiếu), <code>.jpg</code>/<code>.png</code> (ảnh), <code>.mp3</code> (âm thanh), <code>.mp4</code> (video), <code>.py</code> (chương trình Python), <code>.zip</code> (tệp nén), <code>.exe</code> (tệp chạy được trên Windows).",
   r"<b>Thư mục</b> chứa tệp và thư mục con, tạo thành cây thư mục. <b>Đường dẫn</b> chỉ vị trí của tệp: trên Windows dùng dấu <code>\</code>, ví dụ <code>D:\HocTap\Tin11\bai1.py</code>; trên Linux/macOS dùng dấu <code>/</code>, ví dụ <code>/home/an/bai1.py</code>. Trong một thư mục không thể có hai tệp trùng tên.",
   r"Thao tác quản lí tệp trong File Explorer: tạo, đổi tên (F2), sao chép (Ctrl+C, Ctrl+V), di chuyển (Ctrl+X, Ctrl+V), xoá (Delete – vào Thùng rác; Shift+Delete – xoá hẳn), tìm kiếm, xem thuộc tính (dung lượng, ngày tạo), nén/giải nén.",
   r"Một số tiện ích hệ thống: <b>Task Manager</b> (Ctrl+Shift+Esc) xem tiến trình, mức dùng CPU – RAM, kết thúc chương trình bị treo; <b>Disk Cleanup</b>/Storage Sense dọn tệp rác; <b>Windows Security</b> quét virus, bật tường lửa; <b>Windows Update</b> cập nhật bản vá bảo mật; Settings để cài đặt mạng, hiển thị, tài khoản.",
  ], S(400, 170, R(20, 10, 70, 26, "s f1", 5), T(55, 28, "D:", "t b"), L(55, 36, 55, 140, "s thin"), L(55, 60, 90, 60, "s thin"), R(90, 48, 90, 24, "s f2", 5), T(135, 64, "HocTap", "t sm"), L(55, 130, 90, 130, "s thin"), R(90, 118, 90, 24, "s", 5), T(135, 134, "GiaiTri", "t sm"), L(135, 72, 135, 106, "s thin"), L(135, 92, 170, 92, "s thin"), R(170, 80, 70, 24, "s f2", 5), T(205, 96, "Tin11", "t sm"), L(240, 92, 268, 92, "s thin"), R(268, 80, 70, 24, "s", 5), T(303, 96, "bai1.py", "t sm"), R(40, 150, 320, 18, "s thin", 4), T(200, 163, r"D:\HocTap\Tin11\bai1.py", "t sm a"), cap="Cây thư mục và đường dẫn đầy đủ đến tệp bai1.py"),
  [(r"Viết đường dẫn của tệp", r"Đi từ ổ đĩa (thư mục gốc) qua lần lượt các thư mục chứa tệp, ngăn cách bằng <code>\</code> (Windows) hoặc <code>/</code> (Linux), kết thúc bằng tên tệp đầy đủ phần mở rộng.",
    [(r"Ổ D có thư mục <i>Lop11A</i>, trong đó có thư mục <i>Toan</i> chứa tệp <i>de_thi.pdf</i>. Viết đường dẫn của tệp và cho biết kiểu tệp.", [
      r"Bắt đầu từ ổ đĩa: <code>D:</code>.",
      r"Đi qua <code>Lop11A</code> rồi <code>Toan</code>, cuối cùng là tên tệp.",
      r"Phần mở rộng <code>.pdf</code> cho biết đây là tài liệu PDF.",
      r"Vậy đường dẫn là <code>D:\Lop11A\Toan\de_thi.pdf</code>, tệp kiểu tài liệu PDF."])]),
   (r"Chọn tiện ích hệ thống phù hợp", r"Xác định vấn đề (treo máy, đầy ổ, virus, lỗ hổng bảo mật) rồi chọn công cụ tương ứng.",
    [(r"Máy tính chạy rất chậm, một trình duyệt “không phản hồi” và ổ C sắp đầy. Em xử lí thế nào?", [
      r"Mở Task Manager (Ctrl+Shift+Esc), xem tiến trình chiếm nhiều CPU/RAM, chọn trình duyệt bị treo → End task.",
      r"Chạy Disk Cleanup (hoặc Storage Sense) xoá tệp tạm, làm trống Thùng rác; gỡ phần mềm không dùng.",
      r"Quét virus bằng Windows Security vì phần mềm độc hại cũng làm máy chậm.",
      r"Vậy dùng Task Manager để đóng chương trình treo, Disk Cleanup để giải phóng ổ đĩa và Windows Security để kiểm tra virus."])]),
  ]),
 U(r"Bài 3. Phần mềm nguồn mở và phần mềm chạy trên Internet", [
   r"<b>Phần mềm thương mại</b> (nguồn đóng): phải mua giấy phép, không được xem hay sửa mã nguồn, ví dụ Microsoft Office, Adobe Photoshop. <b>Phần mềm miễn phí</b> (freeware): dùng không mất tiền nhưng thường không công bố mã nguồn, ví dụ Zalo, trình đọc PDF miễn phí.",
   r"<b>Phần mềm nguồn mở</b>: công bố mã nguồn, cho phép mọi người tự do sử dụng, nghiên cứu, sửa đổi và phân phối lại theo giấy phép nguồn mở (GNU GPL, MIT, Apache…). Ví dụ: Linux, LibreOffice, Firefox, GIMP, Inkscape, Python. Giấy phép GPL yêu cầu bản sửa đổi khi phân phối cũng phải giữ nguồn mở.",
   r"Ưu điểm của nguồn mở: thường miễn phí, được cộng đồng kiểm tra và cải tiến, dễ tuỳ biến, không phụ thuộc một hãng. Hạn chế: hỗ trợ kĩ thuật không tập trung, giao diện đôi khi kém thân thiện, có thể khó tương thích hoàn toàn với định dạng của phần mềm thương mại. Nguồn mở <b>không có nghĩa là</b> không có bản quyền – vẫn phải tuân thủ giấy phép.",
   r"<b>Phần mềm chạy trên Internet</b> (ứng dụng web, mô hình phần mềm như dịch vụ SaaS): chạy qua trình duyệt, dữ liệu lưu trên máy chủ, ví dụ Google Docs, Microsoft 365 trực tuyến, Canva, Google Meet. Ưu điểm: không cần cài đặt, dùng trên mọi thiết bị, cộng tác thời gian thực, luôn là bản mới nhất. Hạn chế: cần kết nối Internet, phụ thuộc nhà cung cấp, rủi ro về quyền riêng tư dữ liệu.",
  ], S(420, 130, table(10, 8, [["Tiêu chí", "Thương mại", "Nguồn mở", "Chạy trên Internet"], ["Chi phí", "mua giấy phép", "thường miễn phí", "miễn phí / thuê bao"], ["Mã nguồn", "đóng", "công khai", "do nhà cung cấp giữ"], ["Cài đặt", "cài lên máy", "cài lên máy", "dùng qua trình duyệt"], ["Ví dụ", "MS Office", "LibreOffice", "Google Docs"]], [70, 102, 104, 124]), cap="So sánh ba loại phần mềm"),
  [(r"Phân loại phần mềm", r"Xét hai câu hỏi: có phải trả tiền không? mã nguồn có công khai và được phép sửa không? Ngoài ra xét phần mềm chạy cục bộ hay qua trình duyệt.",
    [(r"Phân loại: Firefox, Adobe Photoshop, Google Sheets, Python, Windows 11.", [
      r"Firefox, Python: công bố mã nguồn, được tự do sửa và phân phối ⇒ nguồn mở.",
      r"Adobe Photoshop, Windows 11: phải mua giấy phép, mã nguồn đóng ⇒ thương mại.",
      r"Google Sheets: dùng qua trình duyệt, dữ liệu trên máy chủ ⇒ phần mềm chạy trên Internet.",
      r"Vậy nguồn mở: Firefox, Python; thương mại: Photoshop, Windows 11; chạy trên Internet: Google Sheets."])]),
   (r"Chọn phần mềm thay thế phù hợp", r"Xác định nhu cầu, ngân sách, thiết bị; tìm phần mềm nguồn mở hoặc trực tuyến cùng chức năng.",
    [(r"Câu lạc bộ của trường có ít kinh phí, cần soạn văn bản, chỉnh ảnh và cùng nhau sửa một bản kế hoạch. Đề xuất phần mềm.", [
      r"Soạn văn bản: LibreOffice Writer (nguồn mở, thay cho MS Word).",
      r"Chỉnh ảnh: GIMP (nguồn mở, thay cho Photoshop).",
      r"Cùng sửa kế hoạch: Google Docs (chạy trên Internet, cộng tác thời gian thực).",
      r"Vậy dùng LibreOffice Writer, GIMP và Google Docs để tiết kiệm chi phí mà vẫn đáp ứng nhu cầu."])]),
  ]),
 U(r"Bài 4. Bên trong máy tính", [
   r"<b>Bộ xử lí trung tâm (CPU)</b> gồm <b>khối điều khiển</b> (CU – đọc, giải mã lệnh và điều phối), <b>khối số học – lôgic</b> (ALU – thực hiện phép tính), các <b>thanh ghi</b> (bộ nhớ rất nhanh bên trong CPU) và <b>bộ nhớ đệm</b> (cache). Tốc độ CPU phụ thuộc tần số xung nhịp (GHz), số nhân (core), dung lượng cache. CPU 3 GHz thực hiện khoảng 3 tỉ chu kì mỗi giây.",
   r"<b>Bộ nhớ trong</b>: <b>RAM</b> lưu chương trình và dữ liệu đang xử lí, đọc ghi nhanh nhưng mất dữ liệu khi tắt điện; <b>ROM</b> chứa chương trình khởi động (BIOS/UEFI), không mất khi tắt máy. <b>Bộ nhớ ngoài</b>: ổ cứng HDD (đĩa từ quay, rẻ, dung lượng lớn), ổ SSD (bộ nhớ flash, nhanh hơn nhiều, chống sốc), thẻ nhớ, USB. Tất cả gắn trên <b>bảng mạch chính</b> (mainboard) và trao đổi qua <b>bus</b>.",
   r"Máy tính xử lí dữ liệu nhị phân nhờ các <b>cổng lôgic</b>: AND (ra 1 khi mọi đầu vào là 1), OR (ra 1 khi có ít nhất một đầu vào là 1), NOT (đảo giá trị), XOR (ra 1 khi hai đầu vào khác nhau). Ghép cổng thành mạch thực hiện phép tính.",
   r"<b>Mạch cộng nửa</b> (half adder) cộng hai bit $a, b$: tổng $S = a \oplus b$ (XOR), nhớ $C = a \wedge b$ (AND). Ví dụ $1 + 1$: $S = 0$, $C = 1$, tức $10_2$. Ghép nhiều mạch cộng đầy đủ (có thêm bit nhớ vào) sẽ cộng được số nhiều bit.",
  ], S(400, 160, T(20, 44, "a", "t it"), T(20, 114, "b", "t it"), L(30, 40, 150, 40, "s"), L(30, 110, 150, 110, "s"), D(70, 40), D(100, 110), L(70, 40, 70, 125, "s"), L(70, 125, 150, 125, "s"), L(100, 110, 100, 55, "s"), L(100, 55, 150, 55, "s"), R(150, 28, 80, 40, "s f1", 8), T(190, 53, "XOR", "t b"), R(150, 98, 80, 40, "s f2", 8), T(190, 123, "AND", "t b"), L(230, 48, 280, 48, "s"), T(290, 52, "S = a XOR b", "t sm", "start"), L(230, 118, 280, 118, "s"), T(290, 122, "C = a AND b", "t sm", "start"), T(200, 154, "1 + 1: S = 0, C = 1 (kết quả 10 cơ số 2)", "t sm a"), cap="Mạch cộng nửa: cổng XOR cho bit tổng, cổng AND cho bit nhớ"),
  [(r"Tính đầu ra của mạch lôgic", r"Lập bảng chân lí: liệt kê mọi tổ hợp đầu vào, tính lần lượt đầu ra từng cổng từ trái sang phải.",
    [(r"Cho mạch $Y = (a \text{ AND } b) \text{ OR } (\text{NOT } c)$. Tính $Y$ khi $a = 1, b = 0, c = 1$ và khi $a = 1, b = 1, c = 1$.", [
      r"Trường hợp 1: $a \text{ AND } b = 1 \text{ AND } 0 = 0$; $\text{NOT } c = 0$; $Y = 0 \text{ OR } 0 = 0$.",
      r"Trường hợp 2: $a \text{ AND } b = 1$; $\text{NOT } c = 0$; $Y = 1 \text{ OR } 0 = 1$.",
      r"Vậy $Y = 0$ ở trường hợp thứ nhất và $Y = 1$ ở trường hợp thứ hai."])]),
   (r"Đọc thông số kĩ thuật của máy tính", r"Nhận ra từng thông số thuộc bộ phận nào (CPU, RAM, ổ lưu trữ, màn hình) và ý nghĩa của nó.",
    [(r"Một máy tính xách tay ghi: “CPU 4 nhân 2,4 GHz, RAM 8 GB, SSD 512 GB”. Giải thích và cho biết nên nâng cấp gì nếu máy hay chậm khi mở nhiều chương trình.", [
      r"CPU có 4 nhân, mỗi nhân chạy 2,4 tỉ chu kì/giây.",
      r"RAM 8 GB: bộ nhớ chứa chương trình đang chạy; mở nhiều chương trình cùng lúc cần nhiều RAM.",
      r"SSD 512 GB: bộ nhớ ngoài lưu lâu dài, tốc độ nhanh.",
      r"Vậy nếu máy chậm khi mở nhiều chương trình, nên ưu tiên nâng cấp RAM (ví dụ lên 16 GB)."])]),
  ]),
 U(r"Bài 5. Kết nối máy tính với các thiết bị số", [
   r"<b>Cổng USB</b> phổ biến nhất: kết nối chuột, bàn phím, máy in, ổ USB, điện thoại; các chuẩn USB 2.0 (480 Mb/s), USB 3.x (từ 5 Gb/s); đầu cắm Type-A (dẹt chữ nhật) và <b>Type-C</b> (nhỏ, cắm hai chiều, truyền được dữ liệu, điện, hình ảnh).",
   r"<b>Cổng hình ảnh</b>: <b>HDMI</b> truyền cả hình và tiếng kĩ thuật số đến màn hình, ti vi, máy chiếu; <b>VGA</b> (tín hiệu tương tự, chỉ hình, có 15 chân) dùng cho máy chiếu cũ; DisplayPort. <b>Cổng âm thanh</b> 3,5 mm cho tai nghe, loa, micro. <b>Cổng mạng RJ45</b> cắm cáp mạng LAN.",
   r"<b>Kết nối không dây</b>: <b>Wi-Fi</b> kết nối mạng, máy in không dây; <b>Bluetooth</b> tầm ngắn (khoảng 10 m) cho tai nghe, loa, chuột, truyền tệp với điện thoại – cần <b>ghép đôi</b> (pairing) lần đầu.",
   r"Kết nối máy chiếu trên Windows: cắm cáp HDMI/VGA rồi nhấn <b>Windows + P</b> để chọn chế độ: chỉ màn hình máy tính, nhân bản (Duplicate), mở rộng (Extend), chỉ màn hình thứ hai. Khi cắm thiết bị mới, HĐH tự cài driver; nếu không nhận, cần cài driver của hãng.",
  ], S(400, 170, R(150, 60, 100, 50, "s f1", 8), T(200, 84, "Máy tính", "t b"), T(200, 100, "(các cổng)", "t sm"), *[Ar(a, b, c, d, "s") + R(x - 52, y - 14, 104, 24, "s", 6) + T(x, y + 3, lab, "t sm") + T(tx, ty, port, "t sm a") for (a, b, c, d, x, y, lab, port, tx, ty) in [
      (150, 70, 112, 30, 60, 20, "Máy chiếu", "HDMI / VGA", 95, 58),
      (250, 70, 288, 30, 340, 20, "Máy in", "USB / Wi-Fi", 305, 58),
      (150, 100, 112, 140, 60, 150, "Tai nghe", "Bluetooth / 3,5 mm", 74, 120),
      (250, 100, 288, 140, 340, 150, "Mạng LAN", "RJ45", 300, 120)]], cap="Một số thiết bị số và cổng kết nối tương ứng"),
  [(r"Chọn cổng hoặc kiểu kết nối phù hợp", r"Xét loại dữ liệu cần truyền (hình ảnh, âm thanh, dữ liệu, mạng), khoảng cách và cổng sẵn có trên hai thiết bị.",
    [(r"Cần trình chiếu bài thuyết trình có video kèm âm thanh từ máy tính xách tay lên ti vi đời mới. Chọn cáp và thao tác.", [
      r"Cần truyền cả hình và tiếng chất lượng cao ⇒ cáp HDMI (VGA chỉ truyền hình, không có tiếng).",
      r"Cắm cáp HDMI vào máy tính và ti vi, chọn nguồn vào HDMI trên ti vi.",
      r"Nhấn Windows + P, chọn Duplicate để hai màn hình giống nhau.",
      r"Vậy dùng cáp HDMI và chọn chế độ nhân bản màn hình bằng Windows + P."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 2. Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin", [
  r"Lưu trữ và chia sẻ tệp trên Internet (lưu trữ đám mây), phân quyền chia sẻ.",
  r"Tìm kiếm thông tin hiệu quả bằng máy tìm kiếm và các toán tử tìm kiếm.",
  r"Sử dụng nâng cao thư điện tử và mạng xã hội.",
 ], [
 U(r"Bài 6. Lưu trữ và chia sẻ tệp tin trên Internet", [
   r"<b>Lưu trữ trực tuyến</b> (lưu trữ đám mây) là dịch vụ cho phép lưu tệp trên máy chủ của nhà cung cấp và truy cập qua Internet từ mọi thiết bị: Google Drive (miễn phí 15 GB dùng chung với Gmail, Google Photos), OneDrive (miễn phí 5 GB), Dropbox (miễn phí 2 GB), iCloud. Có thể mua thêm dung lượng.",
   r"Lợi ích: truy cập mọi lúc mọi nơi, không sợ mất dữ liệu khi hỏng hay mất máy, <b>đồng bộ</b> giữa các thiết bị, dễ chia sẻ và cộng tác, xem lại lịch sử phiên bản. Hạn chế: cần Internet, dung lượng miễn phí có hạn, rủi ro lộ dữ liệu nếu tài khoản bị đánh cắp.",
   r"<b>Chia sẻ tệp/thư mục</b>: thêm địa chỉ email người nhận hoặc tạo <b>liên kết</b>. Các quyền trên Google Drive: <b>Người xem</b> (chỉ xem), <b>Người nhận xét</b> (xem và góp ý), <b>Người chỉnh sửa</b> (sửa, có thể chia sẻ tiếp). Phạm vi liên kết: <i>Bị hạn chế</i> (chỉ người được thêm) hoặc <i>Bất kì ai có đường liên kết</i>.",
   r"Nguyên tắc an toàn: cấp quyền thấp nhất đủ dùng; không đặt liên kết công khai cho tệp chứa thông tin cá nhân; thu hồi quyền khi hết cần; bật xác minh hai bước cho tài khoản lưu trữ.",
  ], S(400, 160, E(200, 50, 80, 34, "s f1"), T(200, 46, "Lưu trữ đám mây", "t b"), T(200, 64, "(máy chủ)", "t sm"), *[R(x - 45, 118, 90, 30, "s f2", 6) + T(x, 138, lab, "t sm") + L(x, 118, 200 + (x - 200) * 0.35, 84, "s d") for x, lab in [(60, "Máy tính"), (200, "Điện thoại"), (340, "Máy tính bảng")]], T(140, 104, "đồng bộ", "t sm a"), T(280, 104, "chia sẻ", "t sm a"), cap="Tệp lưu trên đám mây được đồng bộ và truy cập từ nhiều thiết bị"),
  [(r"Chọn quyền chia sẻ phù hợp", r"Xác định người nhận cần làm gì với tệp (chỉ đọc, góp ý, sửa) và tệp có cần bảo mật không, rồi chọn quyền và phạm vi liên kết thấp nhất đủ dùng.",
    [(r"Lớp trưởng soạn kế hoạch hoạt động trên Google Docs. Cô chủ nhiệm cần góp ý; tổ trưởng các tổ cần cùng sửa; cả lớp chỉ cần xem. Phân quyền thế nào?", [
      r"Cô chủ nhiệm: quyền Người nhận xét (góp ý mà không sửa trực tiếp).",
      r"Các tổ trưởng: quyền Người chỉnh sửa.",
      r"Cả lớp: quyền Người xem, chia sẻ qua email hoặc liên kết trong nhóm lớp.",
      r"Vậy phân ba mức: nhận xét cho cô chủ nhiệm, chỉnh sửa cho tổ trưởng, xem cho cả lớp."])]),
   (r"Tính dung lượng lưu trữ", r"Đổi về cùng đơn vị ($1$ GB $= 1024$ MB), so sánh tổng dung lượng cần lưu với dung lượng còn trống.",
    [(r"Tài khoản Google còn trống 3 GB. Em muốn tải lên 25 video, mỗi video 150 MB. Có đủ chỗ không?", [
      r"Tổng dung lượng: $25 \times 150 = 3750$ MB.",
      r"Dung lượng trống: $3 \times 1024 = 3072$ MB.",
      r"$3750 > 3072$ nên thiếu $678$ MB.",
      r"Vậy không đủ chỗ; cần xoá bớt tệp, nén video hoặc mua thêm dung lượng."])]),
  ]),
 U(r"Bài 7. Thực hành tìm kiếm thông tin trên Internet", [
   r"<b>Máy tìm kiếm</b> (Google, Bing, Cốc Cốc…) thu thập và lập chỉ mục các trang web, trả về kết quả theo <b>từ khoá</b>. Từ khoá nên ngắn gọn, đặc trưng, đúng chính tả; dùng nhiều từ để thu hẹp phạm vi.",
   r"Toán tử tìm kiếm: <code>&quot;cụm từ&quot;</code> – tìm đúng cụm từ trong ngoặc kép; <code>-từ</code> – loại kết quả chứa từ đó; <code>OR</code> – một trong hai từ; <code>site:tên_miền</code> – chỉ tìm trong một trang/tên miền (ví dụ <code>site:gov.vn</code>); <code>filetype:pdf</code> – chỉ tìm tệp có kiểu đó; <code>*</code> – thay cho một từ bất kì.",
   r"<b>Tìm kiếm nâng cao</b>: lọc theo thời gian, ngôn ngữ, khu vực; tìm kiếm hình ảnh (tìm theo ảnh để biết nguồn gốc ảnh), tìm kiếm bằng giọng nói.",
   r"<b>Đánh giá độ tin cậy</b>: xem nguồn (trang cơ quan nhà nước, trường đại học, báo chính thống), tác giả, ngày đăng, đối chiếu nhiều nguồn; cảnh giác với tiêu đề giật gân, trang không rõ chủ sở hữu.",
  ], S(400, 168, table(10, 8, [["Toán tử", "Ý nghĩa", "Ví dụ"], ["\"…\"", "đúng cụm từ", "\"trí tuệ nhân tạo\""], ["-", "loại trừ từ", "táo -iphone"], ["site:", "trong một tên miền", "học bạ site:edu.vn"], ["filetype:", "theo kiểu tệp", "đề thi filetype:pdf"], ["OR", "một trong các từ", "Python OR Java"]], [70, 130, 180], rh=25), cap="Một số toán tử tìm kiếm thường dùng"),
  [(r"Viết câu truy vấn tìm kiếm", r"Xác định từ khoá chính, cụm từ cần giữ nguyên (đặt trong ngoặc kép), phạm vi trang (site:), kiểu tệp (filetype:), từ cần loại (-).",
    [(r"Tìm tệp PDF đề thi tốt nghiệp THPT môn Tin học, chỉ trên các trang có tên miền <code>edu.vn</code>.", [
      r"Cụm từ cần giữ nguyên: <code>&quot;đề thi tốt nghiệp&quot;</code>.",
      r"Từ khoá bổ sung: <code>Tin học</code>.",
      r"Giới hạn tên miền <code>site:edu.vn</code> và kiểu tệp <code>filetype:pdf</code>.",
      r"Vậy câu truy vấn là: <code>&quot;đề thi tốt nghiệp&quot; Tin học site:edu.vn filetype:pdf</code>."])]),
  ]),
 U(r"Bài 8. Thực hành nâng cao sử dụng thư điện tử và mạng xã hội", [
   r"Các trường địa chỉ của thư: <b>Đến (To)</b> – người nhận chính; <b>Cc</b> – đồng gửi, mọi người nhìn thấy nhau; <b>Bcc</b> – gửi ẩn danh sách, người nhận không thấy địa chỉ những người trong Bcc. Gửi cho nhiều người không quen nhau nên dùng Bcc để bảo vệ địa chỉ email.",
   r"Tính năng nâng cao của Gmail: <b>nhãn</b> (label) phân loại thư, <b>bộ lọc</b> tự động gắn nhãn/chuyển/xoá thư theo người gửi, tiêu đề, từ khoá; <b>chữ kí</b> tự động cuối thư; <b>trả lời tự động</b> khi vắng mặt; đính kèm tệp lớn qua liên kết Drive (giới hạn đính kèm trực tiếp 25 MB); <b>chuyển tiếp</b> (Forward) và <b>trả lời tất cả</b> (Reply all).",
   r"Mạng xã hội nâng cao: cài đặt <b>quyền riêng tư</b> (ai xem bài viết, ai gắn thẻ, ai liên hệ), tạo và quản lí <b>nhóm</b> (công khai, riêng tư; quản trị viên duyệt thành viên, nội quy), trang, sự kiện; xác minh hai bước; kiểm tra phiên đăng nhập lạ.",
   r"Văn hoá: thư cần tiêu đề rõ ràng, lời chào, nội dung ngắn gọn, kí tên; tránh “trả lời tất cả” khi không cần; trên mạng xã hội tôn trọng người khác, không chia sẻ tin chưa kiểm chứng.",
  ], S(400, 150, R(20, 8, 360, 136, "s thin", 6), *[T(34, 34 + 26 * i, a, "t b", "start") + R(100, 18 + 26 * i, 268, 22, "s f1" if i == 2 else "s", 4) + T(108, 34 + 26 * i, b, "t sm", "start") for i, (a, b) in enumerate([("Đến:", "lan@truong.edu.vn"), ("Cc:", "giaovien@truong.edu.vn"), ("Bcc:", "hs1@..., hs2@..., hs3@... (ẩn)"), ("Tiêu đề:", "Kế hoạch ngoại khoá tháng 12"), ("Đính kèm:", "kehoach.pdf (1,2 MB)")])], cap="Các trường của một thư điện tử"),
  [(r"Chọn To, Cc, Bcc", r"Người cần xử lí: To; người cần biết: Cc; danh sách lớn hoặc cần giữ kín địa chỉ: Bcc.",
    [(r"Bí thư Đoàn gửi thông báo cho 40 học sinh các lớp khác nhau, đồng thời báo cho thầy phụ trách Đoàn biết. Điền các trường thế nào?", [
      r"Thầy phụ trách cần biết nội dung ⇒ để ở Cc (hoặc To nếu là người nhận chính).",
      r"40 học sinh không quen nhau, cần bảo vệ địa chỉ ⇒ đặt trong Bcc.",
      r"Trường To có thể để địa chỉ của chính bí thư Đoàn.",
      r"Vậy đặt 40 học sinh ở Bcc, thầy phụ trách ở Cc, địa chỉ bản thân ở To."])]),
   (r"Tạo bộ lọc thư", r"Xác định điều kiện (người gửi, tiêu đề, từ khoá) và hành động (gắn nhãn, bỏ qua hộp thư đến, đánh dấu quan trọng, xoá).",
    [(r"Em muốn mọi thư do địa chỉ <code>thuvien@truong.edu.vn</code> gửi tới được gắn nhãn “Thư viện” tự động.", [
      r"Trong Gmail: ô tìm kiếm → biểu tượng tuỳ chọn → nhập <code>thuvien@truong.edu.vn</code> ở trường Từ.",
      r"Chọn Tạo bộ lọc → tích Áp dụng nhãn → chọn/tạo nhãn “Thư viện” (có thể tích thêm áp dụng cho các thư hiện có).",
      r"Vậy bộ lọc có điều kiện “Từ: thuvien@truong.edu.vn” và hành động “Áp dụng nhãn Thư viện”."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 3. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Nhận diện các nguy cơ khi giao tiếp trên Internet: lừa đảo, bắt nạt trực tuyến, tin giả, lộ thông tin cá nhân, nghiện Internet.",
  r"Biện pháp phòng tránh và ứng xử; quy định pháp luật về an ninh mạng và bảo vệ dữ liệu cá nhân.",
 ], [
 U(r"Bài 9. Giao tiếp an toàn trên Internet", [
   r"<b>Lừa đảo trực tuyến</b>: giả danh ngân hàng, cơ quan công an, nhà mạng, người thân; gửi đường link giả (phishing) để đánh cắp mật khẩu, mã OTP; “trúng thưởng”, “việc nhẹ lương cao”, nạp tiền nhận quà. Dấu hiệu: tạo áp lực khẩn cấp, yêu cầu cung cấp mật khẩu/OTP, đường link sai chính tả tên miền, lời mời quá hấp dẫn.",
   r"<b>Bắt nạt trực tuyến</b> (cyberbullying): chế giễu, đe doạ, tung tin đồn, phát tán ảnh riêng tư. Cách ứng xử: không đáp trả gay gắt, lưu bằng chứng (chụp màn hình), chặn và báo cáo tài khoản, chia sẻ với cha mẹ, thầy cô; nếu nghiêm trọng báo cơ quan chức năng.",
   r"<b>Bảo vệ thông tin cá nhân</b>: không công khai số điện thoại, địa chỉ, số căn cước, ảnh giấy tờ; dùng mật khẩu mạnh, khác nhau cho mỗi tài khoản; bật xác minh hai bước; cẩn thận khi dùng Wi-Fi công cộng; đăng xuất khi dùng máy chung. Tránh <b>nghiện Internet</b> bằng cách giới hạn thời gian, cân bằng với học tập và hoạt động ngoài trời.",
   r"Pháp luật: <b>Luật An ninh mạng 2018</b> (hiệu lực từ 1/1/2019) cấm đăng tải thông tin sai sự thật, xúc phạm danh dự người khác, lừa đảo trên mạng; <b>Nghị định 13/2023/NĐ-CP</b> về bảo vệ dữ liệu cá nhân. Hành vi vi phạm có thể bị xử phạt hành chính hoặc truy cứu trách nhiệm hình sự.",
  ], S(400, 160, tree("Nguy cơ trên Internet", [("Lừa đảo", "link giả,", "đòi OTP"), ("Bắt nạt", "chế giễu,", "đe doạ"), ("Tin giả", "sai sự thật,", "giật gân"), ("Lộ dữ liệu", "thông tin", "cá nhân")], W=400, w=88), cap="Một số nguy cơ khi giao tiếp trên Internet"),
  [(r"Nhận diện tin nhắn lừa đảo", r"Kiểm tra người gửi, đường link (tên miền), yêu cầu bất thường (mật khẩu, OTP, chuyển tiền), lời lẽ thúc ép; xác minh qua kênh chính thức.",
    [(r"Em nhận tin nhắn: “Tài khoản ngân hàng của bạn sẽ bị khoá trong 2 giờ. Truy cập vietcombank-xacminh.com và nhập mã OTP để xác minh.” Đây có phải lừa đảo không? Em làm gì?", [
      r"Tên miền lạ, không phải trang chính thức của ngân hàng.",
      r"Đòi nhập mã OTP – ngân hàng không bao giờ yêu cầu khách cung cấp OTP.",
      r"Tạo áp lực thời gian “trong 2 giờ” để nạn nhân không kịp suy nghĩ.",
      r"Vậy đây là tin nhắn lừa đảo: không bấm link, không cung cấp OTP, báo cho người thân và gọi tổng đài chính thức của ngân hàng để xác minh."])]),
   (r"Ứng xử khi bị bắt nạt trực tuyến", r"Bình tĩnh – lưu bằng chứng – chặn, báo cáo – chia sẻ với người tin cậy – nhờ cơ quan chức năng khi nghiêm trọng.",
    [(r"Một tài khoản lạ liên tục bình luận chế giễu ngoại hình của bạn em và đăng ảnh đã chỉnh sửa. Em khuyên bạn làm gì?", [
      r"Không đáp trả bằng lời lẽ xúc phạm để tránh leo thang.",
      r"Chụp màn hình các bình luận, bài đăng làm bằng chứng.",
      r"Chặn tài khoản, báo cáo vi phạm với mạng xã hội để gỡ ảnh.",
      r"Kể với cha mẹ, giáo viên chủ nhiệm; nếu bị đe doạ thì báo công an.",
      r"Vậy cần bình tĩnh, giữ bằng chứng, chặn và báo cáo, đồng thời tìm sự hỗ trợ của người lớn."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 4. Giới thiệu các hệ cơ sở dữ liệu", [
  r"Bài toán quản lí: tạo lập, cập nhật và khai thác dữ liệu.",
  r"Cơ sở dữ liệu và các yêu cầu cơ bản: tính cấu trúc, toàn vẹn, nhất quán, không dư thừa, độc lập, chia sẻ, an toàn – bảo mật.",
  r"Hệ quản trị CSDL, hệ CSDL; mô hình dữ liệu quan hệ: bảng, bản ghi, trường, khoá chính, khoá ngoài, liên kết bảng.",
  r"Ngôn ngữ SQL: CREATE TABLE, INSERT, UPDATE, DELETE, SELECT – WHERE – ORDER BY, JOIN; bảo mật và an toàn hệ CSDL.",
 ], [
 U(r"Bài 10. Lưu trữ dữ liệu và khai thác thông tin phục vụ quản lí", [
   r"<b>Bài toán quản lí</b> xuất hiện ở mọi tổ chức: quản lí học sinh, thư viện, bán hàng, bệnh viện, ngân hàng… Đặc điểm: dữ liệu nhiều, nhiều người cùng dùng, cần tìm kiếm – thống kê nhanh và chính xác.",
   r"Các công việc khi xử lí dữ liệu quản lí: <b>tạo lập</b> (xác định cần lưu những thông tin gì, tổ chức thành bảng, nhập dữ liệu ban đầu); <b>cập nhật</b> (thêm bản ghi mới, sửa dữ liệu sai hoặc thay đổi, xoá dữ liệu không cần); <b>khai thác</b> (tìm kiếm, sắp xếp, truy vấn, thống kê, lập báo cáo).",
   r"Lưu trữ thủ công trên sổ sách hay nhiều tệp bảng tính rời rạc dễ dẫn tới dư thừa (một thông tin chép nhiều nơi), không nhất quán (sửa nơi này quên nơi kia), khó tìm kiếm và khó chia sẻ. Vì thế cần tổ chức dữ liệu thành <b>cơ sở dữ liệu</b> và dùng phần mềm chuyên dụng để quản lí.",
  ], S(400, 110, boxes([("Tạo lập", "cấu trúc, nhập"), ("Cập nhật", "thêm, sửa, xoá"), ("Khai thác", "tìm, thống kê")], y=20, w=110, gap=24, W=400), T(200, 96, "dữ liệu được lưu trữ, cập nhật rồi khai thác thành thông tin", "t sm a"), cap="Các công việc xử lí dữ liệu trong bài toán quản lí"),
  [(r"Phân loại công việc xử lí dữ liệu", r"Thay đổi cấu trúc hoặc nhập ban đầu → tạo lập; thay đổi nội dung (thêm/sửa/xoá) → cập nhật; chỉ đọc để lấy thông tin → khai thác.",
    [(r"Trong quản lí thư viện trường, xếp các việc sau: (1) nhập thông tin 500 đầu sách lúc mới thành lập; (2) ghi nhận một học sinh mượn sách; (3) sửa tên tác giả bị gõ sai; (4) liệt kê sách được mượn nhiều nhất tháng 10; (5) tìm các học sinh quá hạn trả sách.", [
      r"(1) Nhập dữ liệu ban đầu ⇒ tạo lập.",
      r"(2) Thêm một bản ghi mượn ⇒ cập nhật (thêm); (3) sửa dữ liệu ⇒ cập nhật (sửa).",
      r"(4), (5) Chỉ đọc dữ liệu để thống kê, tìm kiếm ⇒ khai thác.",
      r"Vậy (1) là tạo lập; (2), (3) là cập nhật; (4), (5) là khai thác."])]),
  ]),
 U(r"Bài 11. Cơ sở dữ liệu", [
   r"<b>Cơ sở dữ liệu</b> (CSDL) là một tập hợp các dữ liệu có liên quan với nhau, được tổ chức và lưu trữ trên thiết bị nhớ của máy tính để đáp ứng nhu cầu khai thác thông tin của nhiều người dùng, nhiều mục đích khác nhau.",
   r"Các yêu cầu cơ bản: <b>tính cấu trúc</b> (dữ liệu tổ chức theo cấu trúc xác định, ví dụ bảng gồm hàng, cột); <b>tính toàn vẹn</b> (dữ liệu thoả các ràng buộc, ví dụ điểm trong đoạn 0–10, mã học sinh không trùng); <b>tính nhất quán</b> (dữ liệu đúng, không mâu thuẫn sau mỗi thao tác cập nhật, kể cả khi có sự cố hay nhiều người cùng sửa).",
   r"Tiếp theo: <b>tính không dư thừa</b> (không lưu lặp lại cùng một thông tin; dữ liệu tính được từ dữ liệu khác như tuổi, điểm trung bình thường không lưu); <b>tính độc lập</b> (thay đổi cách lưu trữ vật lí hay thêm cột không làm hỏng chương trình ứng dụng); <b>tính chia sẻ</b> (nhiều người, nhiều ứng dụng cùng dùng); <b>tính an toàn và bảo mật</b> (chống truy cập trái phép, có sao lưu, phục hồi).",
   r"Ví dụ CSDL: CSDL quốc gia về dân cư, CSDL ngành giáo dục, hệ thống bán vé máy bay, ngân hàng (giao dịch chuyển tiền phải trừ tài khoản này và cộng tài khoản kia cùng lúc – tính nhất quán).",
  ], S(400, 150, table(20, 10, [["MaHS", "HoTen", "Lop", "DiemTin"], ["HS01", "Lê Minh Anh", "11A1", "8.5"], ["HS02", "Trần Bảo Châu", "11A2", "9.0"], ["HS02", "Phạm Gia Huy", "11A1", "12"]], [60, 120, 60, 70], rh=26), R(20, 88, 60, 26, "s a"), R(260, 88, 70, 26, "s a"), T(340, 52, "mã trùng,", "t sm a", "start"), T(340, 68, "điểm sai", "t sm a", "start"), Ar(370, 74, 334, 98), T(200, 136, "điểm 12 ngoài đoạn [0; 10] và mã HS02 lặp lại ⇒ vi phạm tính toàn vẹn", "t sm a"), cap="Dữ liệu vi phạm ràng buộc toàn vẹn"),
  [(r"Nhận biết yêu cầu của CSDL bị vi phạm", r"Đối chiếu tình huống với từng yêu cầu: ràng buộc dữ liệu (toàn vẹn), mâu thuẫn giữa các bản sao (nhất quán), lặp thông tin (dư thừa), truy cập trái phép (bảo mật).",
    [(r"Mỗi tình huống sau vi phạm yêu cầu nào? (a) Bảng điểm có học sinh được 11 điểm; (b) địa chỉ học sinh lưu ở cả bảng Học sinh và bảng Mượn sách, khi chuyển nhà chỉ sửa một bảng; (c) một học sinh đăng nhập được vào hệ thống và tự sửa điểm.", [
      r"(a) Điểm phải trong đoạn $[0; 10]$ ⇒ vi phạm tính toàn vẹn.",
      r"(b) Lưu lặp địa chỉ ⇒ dư thừa; sửa một nơi khiến hai bảng mâu thuẫn ⇒ mất tính nhất quán.",
      r"(c) Người không có quyền sửa được dữ liệu ⇒ vi phạm tính an toàn, bảo mật.",
      r"Vậy (a) vi phạm toàn vẹn; (b) dư thừa dẫn tới không nhất quán; (c) vi phạm an toàn – bảo mật."])]),
  ]),
 U(r"Bài 12. Hệ quản trị cơ sở dữ liệu và hệ cơ sở dữ liệu", [
   r"<b>Hệ quản trị CSDL</b> (HQTCSDL, DBMS) là phần mềm cung cấp môi trường để tạo lập, cập nhật, lưu trữ và khai thác CSDL. Ví dụ: MySQL, PostgreSQL, Microsoft SQL Server, Oracle, SQLite, Microsoft Access.",
   r"Các chức năng: (1) <b>định nghĩa dữ liệu</b> – khai báo cấu trúc bảng, kiểu dữ liệu, ràng buộc (ngôn ngữ định nghĩa dữ liệu); (2) <b>cập nhật và truy xuất</b> dữ liệu (ngôn ngữ thao tác dữ liệu); (3) <b>kiểm soát, điều khiển</b>: bảo mật – phân quyền, duy trì tính toàn vẹn, điều khiển truy cập đồng thời của nhiều người, sao lưu – phục hồi khi có sự cố.",
   r"<b>Hệ CSDL</b> gồm: CSDL + HQTCSDL + các phần mềm ứng dụng khai thác CSDL (và con người: người quản trị, người lập trình ứng dụng, người dùng cuối). Người dùng thường không làm việc trực tiếp với HQTCSDL mà qua phần mềm ứng dụng (ví dụ phần mềm quản lí trường học).",
   r"Phân loại: <b>hệ CSDL tập trung</b> (toàn bộ dữ liệu lưu tại một nơi – một máy hoặc một trung tâm; gồm kiểu cá nhân, trung tâm, khách – chủ) và <b>hệ CSDL phân tán</b> (dữ liệu lưu ở nhiều nơi kết nối qua mạng nhưng người dùng thấy như một CSDL thống nhất; tin cậy cao, dễ mở rộng nhưng thiết kế phức tạp hơn).",
  ], S(400, 184, stack([("Người dùng", ""), ("Phần mềm ứng dụng", "quản lí thư viện, bán hàng…"), ("Hệ quản trị CSDL", "MySQL, SQLite, SQL Server…"), ("Cơ sở dữ liệu", "các bảng dữ liệu trên thiết bị nhớ")], x=40, w=260, hi=(2,)), L(316, 50, 326, 50, "s a"), L(326, 50, 326, 168, "s a"), L(316, 168, 326, 168, "s a"), T(334, 105, "Hệ", "t b a", "start"), T(334, 121, "CSDL", "t b a", "start"), cap="Các thành phần của một hệ cơ sở dữ liệu"),
  [(r"Xác định thành phần và chức năng trong hệ CSDL", r"Phân biệt dữ liệu (CSDL), phần mềm quản trị (HQTCSDL), phần mềm ứng dụng; gắn mỗi thao tác với chức năng định nghĩa, cập nhật – truy xuất hoặc kiểm soát.",
    [(r"Trường dùng phần mềm quản lí điểm chạy trên MySQL. Hãy chỉ ra: CSDL, HQTCSDL, phần mềm ứng dụng; và cho biết việc “chỉ giáo viên bộ môn được nhập điểm môn mình” thuộc chức năng nào của HQTCSDL.", [
      r"CSDL: các bảng học sinh, môn học, điểm được lưu trên máy chủ.",
      r"HQTCSDL: MySQL.",
      r"Phần mềm ứng dụng: phần mềm quản lí điểm mà giáo viên, học sinh sử dụng.",
      r"Phân quyền nhập điểm là kiểm soát truy cập, bảo mật.",
      r"Vậy hệ CSDL gồm ba thành phần trên, và việc phân quyền thuộc chức năng kiểm soát, điều khiển của HQTCSDL."])]),
  ]),
 U(r"Bài 13. Cơ sở dữ liệu quan hệ", [
   r"<b>Mô hình dữ liệu quan hệ</b> (đề xuất năm 1970) tổ chức dữ liệu thành các <b>bảng</b> (quan hệ). Mỗi <b>hàng</b> là một <b>bản ghi</b> mô tả một đối tượng; mỗi <b>cột</b> là một <b>trường</b> (thuộc tính) có tên và kiểu dữ liệu (miền giá trị) xác định. Thứ tự các hàng, các cột không quan trọng; không có hai hàng giống hệt nhau.",
   r"<b>Khoá</b> là tập một hay nhiều trường mà giá trị của nó xác định duy nhất mỗi bản ghi. <b>Khoá chính</b> (primary key) là khoá được chọn để nhận diện bản ghi; không được trùng và không được để trống. Nên chọn khoá ít trường, giá trị ổn định, ví dụ MaHS, MaSach, số căn cước.",
   r"<b>Khoá ngoài</b> (foreign key) là trường của bảng này tham chiếu tới khoá chính của bảng khác, dùng để <b>liên kết</b> các bảng. Ràng buộc tham chiếu: giá trị khoá ngoài phải có trong bảng được tham chiếu (không thể mượn sách với mã học sinh không tồn tại).",
   r"Tách dữ liệu thành nhiều bảng liên kết (thay vì một bảng lớn) giúp tránh dư thừa và bất thường khi cập nhật: tên học sinh chỉ lưu một lần ở bảng HocSinh, bảng MuonSach chỉ lưu MaHS. Các hệ QTCSDL quan hệ dùng ngôn ngữ SQL.",
  ], S(420, 170, T(85, 14, "HocSinh", "t b"), table(10, 20, [["MaHS", "HoTen", "Lop"], ["HS01", "Lê Minh Anh", "11A1"], ["HS03", "Phạm Gia Huy", "11A1"]], [44, 88, 38], rh=24), T(315, 14, "MuonSach", "t b"), table(220, 20, [["MaPhieu", "MaHS", "MaSach"], ["1", "HS01", "S02"], ["2", "HS03", "S01"], ["3", "HS01", "S04"]], [62, 66, 62], rh=24), R(282, 20, 66, 96, "s a"), R(10, 20, 44, 72, "s a"), Ar(282, 68, 54, 68, "s a"), T(315, 136, "MaHS: khoá ngoài", "t sm a"), T(80, 112, "MaHS: khoá chính", "t sm a"), T(210, 162, "MuonSach.MaHS tham chiếu tới HocSinh.MaHS", "t sm"), cap="Liên kết hai bảng qua khoá chính và khoá ngoài"),
  [(r"Xác định khoá chính và khoá ngoài", r"Khoá chính: trường (tập trường) không trùng, không rỗng, ổn định. Khoá ngoài: trường trùng tên/ý nghĩa với khoá chính của bảng khác.",
    [(r"CSDL thư viện có ba bảng: <b>HocSinh</b>(MaHS, HoTen, Lop), <b>Sach</b>(MaSach, TenSach, TacGia, NamXB, SoLuong), <b>MuonSach</b>(MaPhieu, MaHS, MaSach, NgayMuon). Xác định khoá chính, khoá ngoài.", [
      r"HocSinh: MaHS không trùng ⇒ khoá chính MaHS (HoTen có thể trùng nên không chọn).",
      r"Sach: khoá chính MaSach.",
      r"MuonSach: khoá chính MaPhieu; MaHS là khoá ngoài tham chiếu HocSinh, MaSach là khoá ngoài tham chiếu Sach.",
      r"Vậy khoá chính lần lượt là MaHS, MaSach, MaPhieu; bảng MuonSach có hai khoá ngoài MaHS và MaSach."])]),
   (r"Kiểm tra ràng buộc khi cập nhật", r"Thêm bản ghi: khoá chính không trùng, không rỗng; khoá ngoài phải tồn tại ở bảng tham chiếu. Xoá bản ghi đang được tham chiếu sẽ bị từ chối (hoặc phải xử lí các bản ghi liên quan).",
    [(r"Với dữ liệu trong hình, thao tác nào bị HQTCSDL từ chối: (a) thêm phiếu (4, HS05, S01) khi chưa có học sinh HS05; (b) thêm học sinh (HS01, Ngô Lan, 11A3); (c) xoá học sinh HS03?", [
      r"(a) HS05 không có trong HocSinh ⇒ vi phạm ràng buộc khoá ngoài, bị từ chối.",
      r"(b) MaHS = HS01 đã tồn tại ⇒ trùng khoá chính, bị từ chối.",
      r"(c) HS03 đang được phiếu số 2 tham chiếu ⇒ xoá sẽ làm phiếu mượn trỏ tới học sinh không tồn tại, bị từ chối khi đã khai báo ràng buộc khoá ngoài.",
      r"Vậy cả ba thao tác đều bị từ chối vì vi phạm ràng buộc khoá chính hoặc khoá ngoài."])]),
  ]),
 U(r"Bài 14 (phần 1). SQL – định nghĩa và cập nhật dữ liệu", [
   r"<b>SQL</b> (Structured Query Language – ngôn ngữ truy vấn có cấu trúc) là ngôn ngữ chuẩn để làm việc với CSDL quan hệ, gồm: <b>ngôn ngữ định nghĩa dữ liệu</b> (DDL: CREATE, ALTER, DROP), <b>ngôn ngữ thao tác dữ liệu</b> (DML: INSERT, UPDATE, DELETE, SELECT) và <b>ngôn ngữ kiểm soát dữ liệu</b> (DCL: GRANT, REVOKE). Từ khoá SQL không phân biệt chữ hoa – thường; mỗi câu lệnh kết thúc bằng dấu <code>;</code>.",
   r"Một số kiểu dữ liệu: <code>INT</code> (số nguyên), <code>FLOAT</code>/<code>DOUBLE</code> (số thực), <code>CHAR(n)</code> (xâu độ dài cố định n), <code>VARCHAR(n)</code> (xâu độ dài thay đổi tối đa n), <code>BOOLEAN</code>, <code>DATE</code> (ngày, dạng 'YYYY-MM-DD'), <code>TIME</code>, <code>DATETIME</code>. Giá trị xâu và ngày đặt trong dấu nháy đơn.",
   r"Tạo bảng: " + sql("""
CREATE TABLE Sach (
  MaSach CHAR(4) PRIMARY KEY,
  TenSach VARCHAR(100) NOT NULL,
  TacGia VARCHAR(50),
  NamXB INT,
  SoLuong INT
);
""") + r" Khai báo khoá ngoài: <code>FOREIGN KEY (MaHS) REFERENCES HocSinh(MaHS)</code>. Tạo CSDL: <code>CREATE DATABASE QLThuVien;</code>. Sửa cấu trúc: <code>ALTER TABLE Sach ADD NhaXB VARCHAR(50);</code>; xoá bảng: <code>DROP TABLE Sach;</code>.",
   r"Cập nhật dữ liệu: <code>INSERT INTO bảng (các cột) VALUES (các giá trị);</code> thêm bản ghi; <code>UPDATE bảng SET cột = giá_trị WHERE điều_kiện;</code> sửa; <code>DELETE FROM bảng WHERE điều_kiện;</code> xoá. <b>Lưu ý</b>: thiếu WHERE trong UPDATE hay DELETE sẽ tác động tới <b>tất cả</b> các bản ghi của bảng.",
  ], S(420, 168, codefig(["CREATE TABLE MuonSach (", "  MaPhieu INT PRIMARY KEY,", "  MaHS CHAR(4),", "  MaSach CHAR(4),", "  NgayMuon DATE,", "  FOREIGN KEY (MaHS) REFERENCES HocSinh(MaHS),", "  FOREIGN KEY (MaSach) REFERENCES Sach(MaSach)", ");"], x=24, y=24, dy=18, W=420), cap="Câu lệnh tạo bảng MuonSach có khoá chính và hai khoá ngoài"),
  [(r"Viết lệnh tạo bảng", r"Liệt kê các trường, chọn kiểu dữ liệu phù hợp, khai báo khoá chính (PRIMARY KEY), ràng buộc NOT NULL, khoá ngoài (FOREIGN KEY … REFERENCES …).",
    [(r"Viết lệnh tạo bảng <b>HocSinh</b> gồm MaHS (xâu 4 kí tự, khoá chính), HoTen (xâu tối đa 50 kí tự, bắt buộc có), Lop (xâu 4 kí tự).", [
      r"MaHS có độ dài cố định ⇒ <code>CHAR(4) PRIMARY KEY</code>; HoTen dài ngắn khác nhau ⇒ <code>VARCHAR(50) NOT NULL</code>.",
      r"Câu lệnh: " + sql("""
CREATE TABLE HocSinh (
  MaHS CHAR(4) PRIMARY KEY,
  HoTen VARCHAR(50) NOT NULL,
  Lop CHAR(4)
);
"""),
      r"Vậy bảng HocSinh được tạo với khoá chính MaHS và trường HoTen không được để trống."])]),
   (r"Viết lệnh thêm, sửa, xoá dữ liệu", r"INSERT INTO … VALUES …; UPDATE … SET … WHERE …; DELETE FROM … WHERE …; luôn kiểm tra điều kiện WHERE trước khi chạy.",
    [(r"Với bảng Sach: (a) thêm sách mã S06 “Chí Phèo”, tác giả Nam Cao, năm 2022, số lượng 6; (b) tăng số lượng sách S03 thêm 2 cuốn; (c) xoá các sách xuất bản trước năm 2018.", [
      r"(a) " + sql("""
INSERT INTO Sach (MaSach, TenSach, TacGia, NamXB, SoLuong)
VALUES ('S06', 'Chí Phèo', 'Nam Cao', 2022, 6);
"""),
      r"(b) " + sql("""
UPDATE Sach SET SoLuong = SoLuong + 2 WHERE MaSach = 'S03';
"""),
      r"(c) " + sql("""
DELETE FROM Sach WHERE NamXB < 2018;
"""),
      r"Vậy ba thao tác dùng lần lượt INSERT, UPDATE và DELETE; UPDATE và DELETE đều có WHERE để chỉ tác động đúng bản ghi cần thiết."])]),
  ]),
 U(r"Bài 14 (phần 2). SQL – truy vấn dữ liệu", [
   r"Câu truy vấn cơ bản: <code>SELECT các_cột FROM bảng WHERE điều_kiện ORDER BY cột ASC|DESC;</code>. <code>SELECT *</code> lấy mọi cột. Điều kiện dùng các phép so sánh <code>= &lt;&gt; &lt; &gt; &lt;= &gt;=</code>, kết hợp <code>AND</code>, <code>OR</code>, <code>NOT</code>; <code>LIKE 'Ng%'</code> so khớp mẫu (% thay cho dãy kí tự bất kì), <code>BETWEEN a AND b</code>. ORDER BY mặc định tăng dần (ASC), DESC là giảm dần.",
   r"Truy vấn trên nhiều bảng dùng phép <b>kết nối</b>: <code>SELECT … FROM A INNER JOIN B ON A.khoá_ngoài = B.khoá_chính</code>. Chỉ những cặp bản ghi thoả điều kiện ON mới xuất hiện trong kết quả. Khi hai bảng có cột trùng tên, viết <code>tên_bảng.tên_cột</code>.",
   r"Các hàm gộp thường dùng: <code>COUNT(*)</code> đếm số bản ghi, <code>SUM</code>, <code>AVG</code>, <code>MAX</code>, <code>MIN</code>; kết hợp <code>GROUP BY</code> để thống kê theo nhóm. Ví dụ " + sql("SELECT COUNT(*) FROM Sach WHERE SoLuong = 0;") + r" đếm số đầu sách đã hết (với dữ liệu mẫu được 1).",
   r"Dữ liệu mẫu dùng trong các ví dụ – bảng Sach: (S01, Dế Mèn phiêu lưu kí, Tô Hoài, 2019, 5); (S02, Số đỏ, Vũ Trọng Phụng, 2020, 3); (S03, Lão Hạc, Nam Cao, 2018, 0); (S04, Tắt đèn, Ngô Tất Tố, 2021, 4); (S05, Truyện Kiều, Nguyễn Du, 2017, 2). Bảng HocSinh và MuonSach như ở hình Bài 13 (thêm HS02 Trần Bảo Châu lớp 11A2).",
  ], S(420, 150, R(10, 6, 400, 40, "s thin", 6), T(20, 22, "SELECT TenSach, SoLuong FROM Sach", "t sm", "start"), T(20, 38, "WHERE SoLuong &gt; 2 ORDER BY SoLuong DESC;", "t sm", "start"), Ar(210, 50, 210, 66), table(110, 70, [["TenSach", "SoLuong"], ["Dế Mèn phiêu lưu kí", "5"], ["Tắt đèn", "4"], ["Số đỏ", "3"]], [130, 70], rh=19), cap="Một câu truy vấn và bảng kết quả"),
  [(r"Viết câu truy vấn trên một bảng", r"Xác định cột cần hiển thị (SELECT), bảng (FROM), điều kiện lọc (WHERE), thứ tự sắp xếp (ORDER BY).",
    [(r"Từ bảng Sach mẫu, liệt kê tên sách và tác giả của các sách xuất bản từ năm 2019 trở đi, sắp xếp theo năm xuất bản tăng dần. Cho biết kết quả.", [
      r"Cột hiển thị: TenSach, TacGia; điều kiện: <code>NamXB &gt;= 2019</code>; sắp xếp: <code>ORDER BY NamXB</code>.",
      r"Câu lệnh: " + sql("""
SELECT TenSach, TacGia FROM Sach
WHERE NamXB >= 2019
ORDER BY NamXB ASC;
"""),
      r"Các sách thoả mãn: S01 (2019), S02 (2020), S04 (2021).",
      r"Vậy kết quả gồm 3 dòng theo thứ tự: Dế Mèn phiêu lưu kí – Tô Hoài; Số đỏ – Vũ Trọng Phụng; Tắt đèn – Ngô Tất Tố."])]),
   (r"Truy vấn kết nối nhiều bảng", r"Bắt đầu từ bảng chứa khoá ngoài, INNER JOIN với từng bảng được tham chiếu bằng điều kiện ON khoá ngoài = khoá chính, sau đó lọc bằng WHERE.",
    [(r"Liệt kê họ tên học sinh lớp 11A1 và tên sách các bạn đã mượn (theo thứ tự số phiếu).", [
      r"Cần dữ liệu ở ba bảng: HoTen, Lop (HocSinh), TenSach (Sach), liên kết qua MuonSach.",
      r"Câu lệnh: " + sql("""
SELECT HocSinh.HoTen, Sach.TenSach
FROM MuonSach
INNER JOIN HocSinh ON MuonSach.MaHS = HocSinh.MaHS
INNER JOIN Sach ON MuonSach.MaSach = Sach.MaSach
WHERE HocSinh.Lop = '11A1'
ORDER BY MuonSach.MaPhieu;
"""),
      r"Phiếu 1: HS01 – S02; phiếu 2: HS03 – S01; phiếu 3: HS01 – S04; cả HS01 và HS03 đều thuộc lớp 11A1.",
      r"Vậy kết quả: Lê Minh Anh – Số đỏ; Phạm Gia Huy – Dế Mèn phiêu lưu kí; Lê Minh Anh – Tắt đèn."])]),
  ]),
 U(r"Bài 15. Bảo mật và an toàn hệ cơ sở dữ liệu", [
   r"<b>Bảo mật</b> là ngăn chặn truy cập, xem, sửa dữ liệu trái phép; <b>an toàn</b> là đảm bảo dữ liệu không bị mất, hỏng do sự cố (hỏng phần cứng, mất điện, thiên tai, lỗi phần mềm, tấn công). Nguy cơ: lộ mật khẩu, tấn công chèn mã SQL (SQL injection), mã độc tống tiền, người dùng thao tác sai.",
   r"Biện pháp bảo mật: <b>xác thực</b> người dùng (tài khoản, mật khẩu mạnh, xác thực hai yếu tố); <b>phân quyền</b> – mỗi người chỉ được làm những thao tác cần thiết (xem, thêm, sửa, xoá) trên những bảng cần thiết, ví dụ " + sql("GRANT SELECT ON QLThuVien.Sach TO 'hocsinh';", run=False) + r" và thu hồi bằng <code>REVOKE</code>; <b>mã hoá</b> dữ liệu nhạy cảm (mật khẩu lưu dạng băm); ghi <b>nhật kí</b> (log) truy cập để kiểm tra.",
   r"Biện pháp an toàn: <b>sao lưu</b> định kì (toàn phần – sao toàn bộ; gia tăng/vi sai – chỉ sao phần thay đổi), lưu bản sao ở nơi khác (đám mây, máy chủ dự phòng), kiểm tra khả năng <b>phục hồi</b>; dùng nguồn điện dự phòng UPS; cập nhật bản vá cho HQTCSDL.",
   r"Chính sách và con người: quy định rõ trách nhiệm, đào tạo người dùng, tuân thủ pháp luật về bảo vệ dữ liệu cá nhân. Phần mềm ứng dụng phải kiểm tra dữ liệu nhập vào để chống SQL injection.",
  ], S(400, 136, table(10, 8, [["Đối tượng", "Xem", "Thêm", "Sửa", "Xoá"], ["Học sinh", "✓", "–", "–", "–"], ["Thủ thư", "✓", "✓", "✓", "–"], ["Quản trị CSDL", "✓", "✓", "✓", "✓"]], [130, 62, 62, 62, 62], rh=26), T(200, 126, "Phân quyền trên bảng Sach: cấp quyền tối thiểu đủ dùng", "t sm a"), cap="Ví dụ phân quyền truy cập CSDL thư viện"),
  [(r"Thiết kế phân quyền", r"Liệt kê nhóm người dùng, công việc của từng nhóm; cấp đúng quyền cần thiết (nguyên tắc đặc quyền tối thiểu).",
    [(r"Trong CSDL quản lí điểm, phân quyền cho: học sinh, giáo viên bộ môn, phòng giáo vụ, quản trị viên.", [
      r"Học sinh: chỉ xem điểm của chính mình.",
      r"Giáo viên bộ môn: xem, thêm, sửa điểm môn mình dạy (trong thời hạn quy định).",
      r"Phòng giáo vụ: xem toàn bộ, lập báo cáo; sửa khi có quyết định phúc khảo.",
      r"Quản trị viên: quản lí tài khoản, sao lưu – phục hồi; không tự ý sửa điểm.",
      r"Vậy mỗi nhóm chỉ có quyền tối thiểu phù hợp công việc, giảm nguy cơ sửa điểm trái phép."])]),
   (r"Lập kế hoạch sao lưu", r"Xác định tần suất thay đổi dữ liệu, chọn kiểu sao lưu (toàn phần/gia tăng), nơi lưu bản sao, kiểm tra phục hồi.",
    [(r"Thư viện cập nhật dữ liệu mượn trả hằng ngày. Đề xuất cách sao lưu.", [
      r"Chủ nhật: sao lưu toàn phần.",
      r"Cuối mỗi ngày từ thứ Hai đến thứ Bảy: sao lưu gia tăng (chỉ phần thay đổi), nhanh và tiết kiệm dung lượng.",
      r"Lưu bản sao ở ổ ngoài cất nơi khác và trên đám mây; mỗi tháng thử phục hồi một lần.",
      r"Vậy kết hợp sao lưu toàn phần hằng tuần với gia tăng hằng ngày, lưu ít nhất hai nơi và kiểm tra phục hồi định kì."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5. Hướng nghiệp với tin học", [
  r"Nghề quản trị cơ sở dữ liệu: công việc, yêu cầu năng lực, nơi làm việc, ngành đào tạo.",
 ], [
 U(r"Bài 16. Công việc quản trị cơ sở dữ liệu", [
   r"<b>Người quản trị CSDL</b> (DBA – Database Administrator) chịu trách nhiệm để hệ CSDL hoạt động ổn định, an toàn, hiệu quả. Công việc: cài đặt, nâng cấp HQTCSDL; thiết kế và tạo lập CSDL cùng nhóm phát triển; quản lí tài khoản, phân quyền; sao lưu và phục hồi; giám sát, tối ưu hiệu năng (chỉ mục, truy vấn chậm); đảm bảo bảo mật, xử lí sự cố.",
   r"Yêu cầu: hiểu sâu mô hình dữ liệu quan hệ, SQL và ít nhất một HQTCSDL (MySQL, PostgreSQL, SQL Server, Oracle); kiến thức về hệ điều hành, mạng, an ninh mạng; tư duy lôgic, cẩn thận, trách nhiệm cao (sai một lệnh có thể mất dữ liệu); đọc tài liệu tiếng Anh; kĩ năng giao tiếp với các bộ phận.",
   r"Nơi làm việc: ngân hàng, viễn thông, thương mại điện tử, bệnh viện, cơ quan nhà nước, công ty phần mềm và dịch vụ đám mây. Ngành đào tạo: Hệ thống thông tin, Công nghệ thông tin, Khoa học máy tính, Kĩ thuật phần mềm; có thể học thêm chứng chỉ quản trị CSDL của các hãng.",
  ], S(420, 150, tree("Quản trị CSDL", [("Cài đặt", "HQTCSDL,", "nâng cấp"), ("Bảo mật", "tài khoản,", "phân quyền"), ("Sao lưu", "phục hồi", "khi sự cố"), ("Hiệu năng", "giám sát,", "tối ưu")], W=420, w=92), cap="Các nhóm công việc của người quản trị CSDL"),
  [(r"Gắn công việc với vai trò quản trị CSDL", r"Xét công việc có liên quan đến vận hành, an toàn, hiệu năng của hệ CSDL hay không.",
    [(r"Công việc nào sau đây là của người quản trị CSDL: (1) vẽ logo cho công ty; (2) phát hiện truy vấn chạy chậm và tạo chỉ mục; (3) khôi phục dữ liệu sau khi ổ cứng máy chủ hỏng; (4) cấp tài khoản cho nhân viên mới chỉ được xem bảng khách hàng?", [
      r"(1) Thuộc nghề thiết kế đồ hoạ, không phải quản trị CSDL.",
      r"(2) Tối ưu hiệu năng ⇒ đúng.",
      r"(3) Phục hồi dữ liệu ⇒ đúng.",
      r"(4) Quản lí tài khoản, phân quyền ⇒ đúng.",
      r"Vậy các công việc (2), (3), (4) là của người quản trị CSDL."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 6 (KHMT, phần 1). Kĩ thuật lập trình: dữ liệu mảng", [
  r"Mảng một chiều: khái niệm, chỉ số, biểu diễn bằng danh sách (list) trong Python, duyệt mảng, các thao tác thêm – xoá.",
  r"Mảng hai chiều: danh sách lồng nhau, truy cập A[i][j], duyệt bằng hai vòng lặp lồng nhau, khởi tạo đúng cách.",
 ], [
 U(r"Bài 17 – 18 (phần 1). Mảng một chiều", [
   r"<b>Mảng một chiều</b> là dãy hữu hạn các phần tử (thường cùng kiểu) được đặt tên chung, mỗi phần tử truy cập qua <b>chỉ số</b>. Trong Python, mảng được biểu diễn bằng kiểu <b>danh sách</b> (list): <code>A = [4, 9, 2, 7, 8]</code>; chỉ số bắt đầu từ 0 đến <code>len(A) - 1</code>; chỉ số âm đếm từ cuối: <code>A[-1]</code> là phần tử cuối.",
   r"Khởi tạo: <code>A = []</code> (rỗng), <code>A = [0] * n</code> (n số 0), nhập từ một dòng: <code>A = [int(x) for x in input().split()]</code>. Truy cập chỉ số ngoài phạm vi gây lỗi <code>IndexError</code>.",
   r"Duyệt mảng: theo chỉ số <code>for i in range(len(A)):</code> (dùng khi cần biết vị trí hoặc sửa phần tử) hoặc theo giá trị <code>for x in A:</code>. Các thao tác: <code>A.append(x)</code> thêm cuối, <code>A.insert(i, x)</code> chèn vào vị trí i, <code>A.pop()</code> xoá phần tử cuối (<code>A.pop(i)</code> xoá tại i), <code>A.remove(x)</code> xoá phần tử bằng x đầu tiên, <code>x in A</code> kiểm tra có mặt, <code>sum</code>, <code>max</code>, <code>min</code>.",
   r"Các bài toán cơ bản trên mảng: tính tổng, trung bình; đếm phần tử thoả điều kiện; tìm giá trị lớn nhất/nhỏ nhất và vị trí; đảo ngược; lọc phần tử. Lưu ý: khởi tạo giá trị lớn nhất bằng <code>A[0]</code> chứ không bằng 0 (sai khi mảng toàn số âm).",
  ], S(400, 100, cells(75, 30, [4, 9, 2, 7, 8], w=50, top=["0", "1", "2", "3", "4"], bot=["-5", "-4", "-3", "-2", "-1"], hi=(1,)), T(40, 24, "chỉ số", "t sm a"), T(40, 50, "A", "t b"), T(40, 73, "chỉ số âm", "t sm"), T(200, 96, "A[1] = 9, A[-1] = 8, len(A) = 5", "t sm"), cap="Mảng một chiều A với chỉ số dương và chỉ số âm"),
  [(r"Xử lí các phần tử của mảng", r"Nhập mảng → khởi tạo biến kết quả (tổng, biến đếm, giá trị lớn nhất) → duyệt từng phần tử, cập nhật biến → in kết quả.",
    [(r"Nhập một dãy số nguyên trên một dòng. Tính trung bình cộng và đếm số phần tử lớn hơn trung bình cộng. Chạy thử với <code>4 9 2 7 8</code>.", [
      r"Trung bình: <code>sum(A) / len(A)</code>; sau đó duyệt mảng, phần tử nào lớn hơn trung bình thì tăng biến đếm.",
      r"Chương trình: " + py("""
A = [int(x) for x in input().split()]
tb = sum(A) / len(A)
dem = 0
for x in A:
    if x > tb:
        dem += 1
print(tb, dem)
""", inp=("4 9 2 7 8",)),
      r"Tổng $= 30$, trung bình $= 6{,}0$; các phần tử lớn hơn 6 là 9, 7, 8.",
      r"Vậy chương trình in <code>6.0 3</code>."])]),
   (r"Dự đoán kết quả các thao tác trên danh sách", r"Thực hiện lần lượt từng lệnh, ghi lại trạng thái danh sách sau mỗi lệnh.",
    [(r"Chương trình sau in gì? " + py("""
A = [3, 8, 1]
A.append(5)
A.insert(1, 0)
A.pop()
print(A, len(A), A[-1])
"""), [
      r"Sau <code>append(5)</code>: <code>[3, 8, 1, 5]</code>.",
      r"Sau <code>insert(1, 0)</code>: <code>[3, 0, 8, 1, 5]</code>.",
      r"Sau <code>pop()</code> (xoá phần tử cuối): <code>[3, 0, 8, 1]</code>.",
      r"Vậy chương trình in <code>[3, 0, 8, 1] 4 1</code>."])]),
  ]),
 U(r"Bài 17 – 18 (phần 2). Mảng hai chiều", [
   r"<b>Mảng hai chiều</b> là bảng gồm $m$ hàng, $n$ cột; có thể xem là mảng một chiều mà mỗi phần tử là một mảng một chiều (một hàng). Trong Python dùng danh sách lồng nhau: <code>D = [[8, 7, 9], [6, 5, 7], [9, 9, 10]]</code>. Phần tử ở hàng i, cột j là <code>D[i][j]</code>; <code>D[i]</code> là cả hàng i.",
   r"Số hàng: <code>len(D)</code>; số cột: <code>len(D[0])</code>. Duyệt toàn bộ bảng bằng hai vòng lặp lồng nhau: vòng ngoài theo hàng i, vòng trong theo cột j. Ứng dụng: bảng điểm (học sinh × môn), ma trận, bản đồ ô lưới, ảnh số (điểm ảnh).",
   r"Khởi tạo bảng $m \times n$ toàn số 0 phải viết <code>[[0] * n for i in range(m)]</code>. Cách viết <code>[[0] * n] * m</code> là <b>sai</b>: m hàng cùng tham chiếu tới một danh sách, sửa một phần tử thì cả cột thay đổi.",
   r"Bài toán thường gặp: tổng từng hàng, từng cột; phần tử lớn nhất của bảng; tổng đường chéo chính <code>D[i][i]</code> của ma trận vuông; đếm ô thoả điều kiện.",
  ], S(360, 150, *[T(120 + 50 * j, 24, "cột " + str(j), "t sm a") for j in range(3)], *[T(70, 54 + 34 * i, "hàng " + str(i), "t sm a") for i in range(3)], *[R(95 + 50 * j, 32 + 34 * i, 50, 34, "s f1" if (i, j) == (1, 2) else "s") + T(120 + 50 * j, 54 + 34 * i, str([[8, 7, 9], [6, 5, 7], [9, 9, 10]][i][j]), "t") for i in range(3) for j in range(3)], T(260, 76, "← D[1][2] = 7", "t sm a", "start"), T(180, 144, "D có 3 hàng, 3 cột", "t sm"), cap="Mảng hai chiều D: phần tử hàng 1, cột 2 là D[1][2]"),
  [(r"Duyệt mảng hai chiều", r"Vòng ngoài duyệt hàng <code>i</code> trong <code>range(len(D))</code>, vòng trong duyệt cột <code>j</code> trong <code>range(len(D[i]))</code>; xử lí <code>D[i][j]</code>.",
    [(r"Bảng D lưu điểm 3 môn của 3 học sinh (mỗi hàng một học sinh) như trong hình. Viết chương trình in tổng điểm của từng học sinh.", [
      r"Mỗi hàng: khởi tạo tong = 0, cộng các phần tử của hàng.",
      r"Chương trình: " + py("""
D = [[8, 7, 9],
     [6, 5, 7],
     [9, 9, 10]]
for i in range(len(D)):
    tong = 0
    for j in range(len(D[i])):
        tong += D[i][j]
    print('HS', i + 1, ':', tong)
"""),
      r"Hàng 0: $8 + 7 + 9 = 24$; hàng 1: $6 + 5 + 7 = 18$; hàng 2: $9 + 9 + 10 = 28$.",
      r"Vậy chương trình in ba dòng <code>HS 1 : 24</code>, <code>HS 2 : 18</code>, <code>HS 3 : 28</code>."])]),
   (r"Nhận biết lỗi khởi tạo mảng hai chiều", r"Kiểm tra các hàng có phải là các danh sách độc lập không; dùng biểu thức <code>[[0] * n for i in range(m)]</code>.",
    [(r"Chương trình sau in gì? Vì sao? " + py("""
A = [[0] * 3] * 2
A[0][0] = 5
print(A)
"""), [
      r"<code>[[0] * 3] * 2</code> tạo danh sách gồm 2 tham chiếu tới <b>cùng một</b> hàng <code>[0, 0, 0]</code>.",
      r"Gán <code>A[0][0] = 5</code> làm thay đổi hàng chung đó nên cả hai hàng đều thấy giá trị 5.",
      r"Sửa: <code>A = [[0] * 3 for i in range(2)]</code> thì kết quả là <code>[[5, 0, 0], [0, 0, 0]]</code>.",
      r"Vậy chương trình in <code>[[5, 0, 0], [5, 0, 0]]</code> do hai hàng dùng chung một danh sách."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 6 (KHMT, phần 2). Kĩ thuật lập trình: tìm kiếm và sắp xếp", [
  r"Tìm kiếm tuần tự (mọi dãy) và tìm kiếm nhị phân (dãy đã sắp xếp); so sánh số phép so sánh.",
  r"Các thuật toán sắp xếp đơn giản: sắp xếp chèn, sắp xếp chọn, sắp xếp nổi bọt; cài đặt và vận dụng bằng Python.",
 ], [
 U(r"Bài 19. Bài toán tìm kiếm", [
   r"<b>Bài toán tìm kiếm</b>: cho dãy $A$ gồm $n$ phần tử và giá trị $k$; xác định $k$ có trong dãy không và ở vị trí nào (thường trả về chỉ số, không có thì trả về $-1$).",
   r"<b>Tìm kiếm tuần tự</b> (tuyến tính): lần lượt so sánh $k$ với $A[0], A[1], …$ đến khi gặp hoặc hết dãy. Áp dụng cho <b>mọi dãy</b>, không cần sắp xếp. Trường hợp xấu nhất (không có $k$ hoặc $k$ ở cuối) cần $n$ phép so sánh.",
   r"<b>Tìm kiếm nhị phân</b>: chỉ dùng cho dãy <b>đã sắp xếp</b>. Xét phần tử giữa đoạn từ <code>trai</code> đến <code>phai</code>: nếu bằng $k$ thì xong; nếu nhỏ hơn $k$ thì tìm tiếp nửa phải (<code>trai = giua + 1</code>), ngược lại tìm nửa trái (<code>phai = giua - 1</code>); dừng khi <code>trai &gt; phai</code>. Mỗi bước loại một nửa dãy nên chỉ cần khoảng $\log_2 n$ bước: với $n = 1000$ tối đa 10 lần so sánh.",
   r"Cài đặt: " + py("""
def tim_tuan_tu(A, k):
    for i in range(len(A)):
        if A[i] == k:
            return i
    return -1

def tim_nhi_phan(A, k):
    trai, phai = 0, len(A) - 1
    while trai <= phai:
        giua = (trai + phai) // 2
        if A[giua] == k:
            return giua
        elif A[giua] < k:
            trai = giua + 1
        else:
            phai = giua - 1
    return -1
"""),
  ], S(410, 200, *[cells(50, y, [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], w=34, h=26, top=[str(i) for i in range(10)] if y == 22 else None, hi=(g,)) + T(25, y + 18, b, "t b a") + T(220, y + 44, note, "t sm") for y, g, b, note in [(22, 4, "B1", "trái = 0, phải = 9, giữa = 4: 16 &lt; 23 ⇒ trái = 5"), (84, 7, "B2", "trái = 5, phải = 9, giữa = 7: 56 &gt; 23 ⇒ phải = 6"), (146, 5, "B3", "trái = 5, phải = 6, giữa = 5: A[5] = 23 ⇒ tìm thấy")]], cap="Tìm kiếm nhị phân giá trị 23 trong dãy đã sắp xếp"),
  [(r"Mô phỏng tìm kiếm nhị phân", r"Ghi bảng các giá trị trái, phải, giữa, A[giữa] qua từng bước; so sánh A[giữa] với k để thu hẹp đoạn tìm.",
    [(r"Dãy <code>A = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]</code>. Mô phỏng <code>tim_nhi_phan(A, 23)</code> và <code>tim_nhi_phan(A, 10)</code>.", [
      r"#Tìm 23",
      r"(0; 9) giữa 4, A[4] = 16 &lt; 23 ⇒ trái = 5; (5; 9) giữa 7, A[7] = 56 &gt; 23 ⇒ phải = 6; (5; 6) giữa 5, A[5] = 23 ⇒ trả về 5.",
      r"#Tìm 10",
      r"(0; 9) giữa 4, 16 &gt; 10 ⇒ phải = 3; (0; 3) giữa 1, 5 &lt; 10 ⇒ trái = 2; (2; 3) giữa 2, 8 &lt; 10 ⇒ trái = 3; (3; 3) giữa 3, 12 &gt; 10 ⇒ phải = 2; trái &gt; phải ⇒ dừng.",
      r"Vậy 23 được tìm thấy ở chỉ số 5 sau 3 lần so sánh, còn 10 không có trong dãy, hàm trả về $-1$ sau 4 lần so sánh."])]),
   (r"Chọn thuật toán tìm kiếm phù hợp", r"Dãy chưa sắp xếp hoặc ngắn → tuần tự; dãy đã sắp xếp, dài, tìm nhiều lần → nhị phân.",
    [(r"Danh sách 1 000 000 số căn cước đã sắp xếp tăng dần. Trường hợp xấu nhất mỗi thuật toán cần bao nhiêu lần so sánh?", [
      r"Tuần tự: xấu nhất duyệt hết, $1\,000\,000$ lần so sánh.",
      r"Nhị phân: $2^{19} = 524\,288 \lt 10^6 \lt 2^{20} = 1\,048\,576$ nên cần tối đa 20 lần so sánh.",
      r"Vậy nên dùng tìm kiếm nhị phân: chỉ khoảng 20 lần so sánh so với một triệu lần của tìm kiếm tuần tự."])]),
  ]),
 U(r"Bài 20. Thực hành bài toán tìm kiếm", [
   r"Biến thể của tìm kiếm tuần tự: tìm <b>tất cả</b> vị trí có giá trị $k$ (duyệt hết dãy, gom chỉ số vào danh sách); đếm số lần xuất hiện; tìm phần tử đầu tiên thoả điều kiện (ví dụ số âm đầu tiên); tìm trong danh sách xâu (tên học sinh).",
   r"Python có sẵn: <code>k in A</code> (kiểm tra có mặt), <code>A.index(k)</code> (vị trí đầu tiên, báo lỗi ValueError nếu không có), <code>A.count(k)</code> (số lần xuất hiện). Các hàm này đều tìm tuần tự bên trong.",
   r"Để so sánh hiệu quả, có thể thêm <b>biến đếm</b> số phép so sánh vào hàm tìm kiếm rồi chạy thử với dãy lớn. Khi dữ liệu được tìm nhiều lần, có thể sắp xếp một lần rồi dùng tìm kiếm nhị phân cho các lần sau.",
  ], S(400, 130, table(20, 8, [["Số phần tử n", "Tuần tự (xấu nhất)", "Nhị phân (xấu nhất)"], ["10", "10", "4"], ["100", "100", "7"], ["1 000", "1 000", "10"], ["1 000 000", "1 000 000", "20"]], [110, 130, 120], rh=23), cap="Số lần so sánh tối đa của hai thuật toán tìm kiếm"),
  [(r"Tìm mọi vị trí xuất hiện", r"Duyệt toàn bộ dãy theo chỉ số, mỗi khi <code>A[i] == k</code> thì thêm i vào danh sách kết quả.",
    [(r"Viết hàm trả về danh sách mọi vị trí của k trong A. Chạy với <code>A = [3, 7, 3, 1, 3]</code>, k = 3 và k = 5.", [
      r"Chương trình: " + py("""
def tim_tat_ca(A, k):
    vt = []
    for i in range(len(A)):
        if A[i] == k:
            vt.append(i)
    return vt

A = [3, 7, 3, 1, 3]
print(tim_tat_ca(A, 3), tim_tat_ca(A, 5))
"""),
      r"Giá trị 3 nằm ở các chỉ số 0, 2, 4; giá trị 5 không có.",
      r"Vậy chương trình in <code>[0, 2, 4] []</code>."])]),
   (r"Đếm số phép so sánh", r"Thêm biến đếm tăng 1 mỗi lần so sánh A[giữa] với k; trả về biến đếm.",
    [(r"Đếm số lần so sánh khi tìm nhị phân giá trị 1000 trong dãy 1, 2, …, 1000.", [
      r"Chương trình: " + py("""
def dem_nhi_phan(A, k):
    trai, phai, dem = 0, len(A) - 1, 0
    while trai <= phai:
        giua = (trai + phai) // 2
        dem += 1
        if A[giua] == k:
            return dem
        if A[giua] < k:
            trai = giua + 1
        else:
            phai = giua - 1
    return dem

A = list(range(1, 1001))
print(dem_nhi_phan(A, 1000))
"""),
      r"Mỗi bước đoạn tìm giảm một nửa: 1000 → 500 → 250 → … → 1 phần tử, tổng cộng 10 bước.",
      r"Vậy chương trình in <code>10</code>, trong khi tìm tuần tự cần 1000 lần so sánh."])]),
  ]),
 U(r"Bài 21. Các thuật toán sắp xếp đơn giản", [
   r"<b>Bài toán sắp xếp</b>: hoán đổi vị trí các phần tử của dãy để dãy có thứ tự tăng dần (hoặc giảm dần). Dãy đã sắp xếp giúp tìm kiếm nhanh (nhị phân), dễ thống kê, trình bày.",
   r"<b>Sắp xếp nổi bọt</b> (bubble sort): so sánh từng cặp phần tử kề nhau, đổi chỗ nếu sai thứ tự; sau mỗi lượt, phần tử lớn nhất còn lại “nổi” về cuối. <b>Sắp xếp chọn</b> (selection sort): ở lượt i, tìm phần tử nhỏ nhất trong đoạn từ i đến cuối rồi đổi chỗ với A[i]. <b>Sắp xếp chèn</b> (insertion sort): lần lượt lấy phần tử A[i] chèn vào đúng vị trí trong đoạn đầu A[0..i−1] đã sắp xếp (dời các phần tử lớn hơn sang phải).",
   r"Cài đặt: " + py("""
def noi_bot(A):
    n = len(A)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]

def sap_xep_chon(A):
    n = len(A)
    for i in range(n - 1):
        k = i
        for j in range(i + 1, n):
            if A[j] < A[k]:
                k = j
        A[i], A[k] = A[k], A[i]

def sap_xep_chen(A):
    for i in range(1, len(A)):
        x = A[i]
        j = i - 1
        while j >= 0 and A[j] > x:
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = x
"""),
   r"Cả ba thuật toán đều cần khoảng $\dfrac{n(n-1)}{2}$ phép so sánh trong trường hợp xấu nhất, độ phức tạp $O(n^2)$. Sắp xếp chọn đổi chỗ ít (tối đa $n - 1$ lần); sắp xếp chèn rất nhanh khi dãy gần như đã sắp xếp. Python có sẵn <code>A.sort()</code> và <code>sorted(A)</code> dùng thuật toán hiệu quả hơn.",
  ], S(380, 182, *[T(20, 44 + 30 * r, lab, "t sm", "start") + cells(110, 26 + 30 * r, row, w=36, h=26, hi=hi) + T(300, 44 + 30 * r, note, "t sm a", "start") for r, (lab, row, hi, note) in enumerate([("ban đầu", [5, 1, 4, 2, 8], (0, 1), "đổi chỗ"), ("j = 0", [1, 5, 4, 2, 8], (1, 2), "đổi chỗ"), ("j = 1", [1, 4, 5, 2, 8], (2, 3), "đổi chỗ"), ("j = 2", [1, 4, 2, 5, 8], (3, 4), "giữ nguyên"), ("hết lượt", [1, 4, 2, 5, 8], (4,), "8 về cuối")])], T(190, 14, "Lượt 1 của sắp xếp nổi bọt", "t b"), cap="Sau lượt thứ nhất, phần tử lớn nhất được đưa về cuối dãy"),
  [(r"Mô phỏng sắp xếp chọn", r"Mỗi lượt i: tìm vị trí phần tử nhỏ nhất từ i đến cuối, đổi chỗ với A[i]; ghi dãy sau mỗi lượt.",
    [(r"Mô phỏng sắp xếp chọn trên dãy <code>[29, 10, 14, 37, 13]</code>.", [
      r"i = 0: nhỏ nhất là 10, đổi với 29 ⇒ <code>[10, 29, 14, 37, 13]</code>.",
      r"i = 1: nhỏ nhất trong <code>[29, 14, 37, 13]</code> là 13 ⇒ <code>[10, 13, 14, 37, 29]</code>.",
      r"i = 2: nhỏ nhất là 14, đã đúng chỗ ⇒ không đổi.",
      r"i = 3: nhỏ nhất trong <code>[37, 29]</code> là 29 ⇒ <code>[10, 13, 14, 29, 37]</code>.",
      r"Vậy sau 4 lượt dãy được sắp xếp tăng dần <code>[10, 13, 14, 29, 37]</code>."])]),
   (r"Mô phỏng sắp xếp chèn", r"Lượt i: lấy x = A[i], dời các phần tử lớn hơn x trong đoạn đầu sang phải một ô, đặt x vào chỗ trống.",
    [(r"Mô phỏng sắp xếp chèn trên dãy <code>[7, 3, 5, 1]</code>.", [
      r"i = 1, x = 3: dời 7 ⇒ <code>[3, 7, 5, 1]</code>.",
      r"i = 2, x = 5: dời 7 ⇒ <code>[3, 5, 7, 1]</code>.",
      r"i = 3, x = 1: dời 7, 5, 3 ⇒ <code>[1, 3, 5, 7]</code>.",
      r"Vậy sau 3 lượt dãy được sắp xếp thành <code>[1, 3, 5, 7]</code>."])]),
  ]),
 U(r"Bài 22. Thực hành bài toán sắp xếp", [
   r"Sắp xếp <b>giảm dần</b>: chỉ cần đổi dấu phép so sánh (nổi bọt dùng <code>A[j] &lt; A[j + 1]</code> để đổi chỗ). Sắp xếp theo <b>khoá</b>: khi mỗi phần tử là bộ (tên, điểm), so sánh theo thành phần điểm <code>A[j][1]</code>.",
   r"Sắp xếp <b>ổn định</b> là thuật toán giữ nguyên thứ tự ban đầu của các phần tử có khoá bằng nhau: nổi bọt và chèn (với phép so sánh chặt &gt;) là ổn định; sắp xếp chọn nói chung không ổn định.",
   r"Có thể cải tiến nổi bọt: dùng biến cờ, nếu một lượt không có lần đổi chỗ nào thì dãy đã sắp xếp, dừng sớm. Đếm số lần đổi chỗ giúp so sánh các thuật toán trên cùng dữ liệu.",
  ], S(380, 140, *[T(20, 42 + 30 * r, lab, "t sm", "start") + cells(130, 24 + 30 * r, row, w=40, h=26, hi=hi) for r, (lab, row, hi) in enumerate([("i = 1, x = 3", [7, 3, 5, 1], (1,)), ("i = 2, x = 5", [3, 7, 5, 1], (2,)), ("i = 3, x = 1", [3, 5, 7, 1], (3,)), ("kết quả", [1, 3, 5, 7], ())])], T(190, 14, "Sắp xếp chèn: ô tô màu là phần tử x đang chèn", "t sm a"), cap="Các lượt của sắp xếp chèn trên dãy [7, 3, 5, 1]"),
  [(r"Sắp xếp danh sách theo khoá", r"Viết thuật toán quen thuộc nhưng so sánh theo thành phần khoá của phần tử; đổi dấu so sánh để sắp giảm dần.",
    [(r"Danh sách <code>[('An', 7.5), ('Bình', 9.0), ('Chi', 8.0), ('Dũng', 9.0)]</code>. Sắp xếp giảm dần theo điểm bằng nổi bọt và in tên theo thứ tự.", [
      r"So sánh <code>A[j][1] &lt; A[j + 1][1]</code> thì đổi chỗ (để điểm lớn lên trước).",
      r"Chương trình: " + py("""
A = [('An', 7.5), ('Bình', 9.0), ('Chi', 8.0), ('Dũng', 9.0)]
n = len(A)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if A[j][1] < A[j + 1][1]:
            A[j], A[j + 1] = A[j + 1], A[j]
for ten, diem in A:
    print(ten, diem)
"""),
      r"Bình và Dũng cùng 9,0; nổi bọt ổn định nên Bình (đứng trước ban đầu) vẫn đứng trước Dũng.",
      r"Vậy thứ tự in ra là: Bình 9.0, Dũng 9.0, Chi 8.0, An 7.5."])]),
   (r"Đếm số lần đổi chỗ", r"Thêm biến đếm tăng 1 mỗi khi đổi chỗ hai phần tử; với nổi bọt, số lần đổi chỗ bằng số cặp nghịch thế (cặp i &lt; j mà A[i] &gt; A[j]).",
    [(r"Nổi bọt thực hiện bao nhiêu lần đổi chỗ trên dãy <code>[4, 3, 2, 1]</code>? Kiểm tra bằng chương trình.", [
      r"Dãy giảm dần nên mọi cặp đều nghịch thế: $\dfrac{4 \cdot 3}{2} = 6$ cặp.",
      r"Chương trình: " + py("""
A = [4, 3, 2, 1]
dem = 0
for i in range(len(A) - 1):
    for j in range(len(A) - 1 - i):
        if A[j] > A[j + 1]:
            A[j], A[j + 1] = A[j + 1], A[j]
            dem += 1
print(A, dem)
"""),
      r"Vậy có 6 lần đổi chỗ và chương trình in <code>[1, 2, 3, 4] 6</code>."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 6 (KHMT, phần 3). Kiểm thử, đánh giá và độ phức tạp thời gian", [
  r"Kiểm thử chương trình: bộ test, trường hợp biên; đánh giá tính đúng, thời gian chạy.",
  r"Độ phức tạp thời gian thuật toán, kí hiệu O lớn, quy tắc cộng và quy tắc nhân; các bậc thường gặp.",
 ], [
 U(r"Bài 23. Kiểm thử và đánh giá chương trình", [
   r"<b>Kiểm thử</b> (testing) là chạy chương trình với các <b>bộ dữ liệu thử</b> (test) đã biết kết quả đúng để phát hiện lỗi. Mỗi test gồm dữ liệu vào và kết quả mong đợi. Kiểm thử chỉ chứng tỏ <b>có lỗi</b> khi phát hiện ra, không chứng minh được chương trình hoàn toàn không có lỗi.",
   r"Thiết kế bộ test: trường hợp thông thường; <b>trường hợp biên</b> (giá trị đúng tại ranh giới điều kiện như 5; 6,5; 8; dãy rỗng; dãy một phần tử; giá trị lớn nhất); dữ liệu đặc biệt (số âm, phần tử trùng nhau, dãy đã sắp xếp hoặc sắp xếp ngược); dữ liệu lớn để kiểm tra thời gian chạy.",
   r"<b>Đánh giá chương trình</b> theo các tiêu chí: tính đúng (cho kết quả đúng với mọi dữ liệu hợp lệ); tính hiệu quả (thời gian chạy, bộ nhớ dùng); dễ đọc, dễ bảo trì. Đo thời gian thực tế bằng thư viện <code>time</code>: " + py("""
import time
t0 = time.time()
s = sum(range(10 ** 6))
print(s, round(time.time() - t0, 3), 'giây')
""") + r" (thời gian phụ thuộc máy tính nên chỉ dùng để so sánh tương đối).",
   r"Khi phát hiện lỗi thì <b>gỡ lỗi</b> (debug): khoanh vùng bằng cách in giá trị trung gian, chạy từng bước, sửa rồi chạy lại toàn bộ bộ test (kể cả test đã đạt trước đó).",
  ], S(400, 186, table(20, 8, [["Điểm d", "Kết quả mong đợi", "Loại test"], ["8", "Tốt", "biên"], ["7.9", "Khá", "sát biên"], ["6.5", "Khá", "biên"], ["5", "Đạt", "biên"], ["4.9", "Chưa đạt", "sát biên"]], [80, 150, 130], rh=25), T(200, 176, "Bộ test cho hàm xep_loai tập trung vào các ranh giới", "t sm a"), cap="Bộ test cho hàm xếp loại theo điểm"),
  [(r"Thiết kế bộ test cho chương trình", r"Xác định các ranh giới trong điều kiện; với mỗi ranh giới chọn giá trị đúng tại biên và sát hai bên; thêm test thông thường và đặc biệt.",
    [(r"Hàm xếp loại: d ≥ 8 → Tốt; 6,5 ≤ d &lt; 8 → Khá; 5 ≤ d &lt; 6,5 → Đạt; d &lt; 5 → Chưa đạt. Viết hàm và nêu bộ test.", [
      r"Chương trình: " + py("""
def xep_loai(d):
    if d >= 8:
        return 'Tốt'
    elif d >= 6.5:
        return 'Khá'
    elif d >= 5:
        return 'Đạt'
    else:
        return 'Chưa đạt'

for d in [8, 7.9, 6.5, 6.4, 5, 4.9, 10, 0]:
    print(d, xep_loai(d))
"""),
      r"Test biên: 8 → Tốt, 6,5 → Khá, 5 → Đạt; sát biên: 7,9 → Khá, 6,4 → Đạt, 4,9 → Chưa đạt; hai đầu thang điểm: 10 → Tốt, 0 → Chưa đạt.",
      r"Nếu lỡ viết <code>d &gt; 8</code>, test d = 8 sẽ cho Khá và lộ lỗi ngay.",
      r"Vậy bộ test cần chứa các giá trị tại biên 8; 6,5; 5, giá trị sát biên và hai đầu thang điểm."])]),
   (r"Đánh giá thời gian chạy thực tế", r"Chạy các chương trình trên cùng dữ liệu, cùng máy; đo bằng <code>time.time()</code> trước và sau; tăng kích thước dữ liệu để quan sát xu hướng.",
    [(r"Đo thời gian sắp xếp nổi bọt một dãy 2000 số giảm dần và so với hàm <code>sorted</code> có sẵn.", [
      r"Chương trình: " + py("""
import time

def noi_bot(A):
    n = len(A)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]

A = list(range(2000, 0, -1))
B = A[:]
t = time.time(); noi_bot(A); t1 = time.time() - t
t = time.time(); B = sorted(B); t2 = time.time() - t
print(A == B, round(t1, 3), round(t2, 5))
"""),
      r"Hai kết quả giống nhau (in True); nổi bọt thực hiện khoảng $2 \cdot 10^6$ phép so sánh nên mất cỡ phần mười giây, còn <code>sorted</code> chỉ mất cỡ phần nghìn giây hoặc ít hơn.",
      r"Vậy cả hai đều đúng nhưng <code>sorted</code> nhanh hơn rất nhiều; con số cụ thể tuỳ máy nhưng chênh lệch luôn rõ rệt."])]),
  ]),
 U(r"Bài 24. Đánh giá độ phức tạp thời gian thuật toán", [
   r"<b>Thời gian chạy</b> của thuật toán được ước lượng bằng <b>số phép toán cơ bản</b> (gán, so sánh, phép tính số học) cần thực hiện, kí hiệu $T(n)$ với $n$ là kích thước dữ liệu vào. Cách này không phụ thuộc máy tính cụ thể.",
   r"<b>Kí hiệu O lớn</b>: $T(n) = O(f(n))$ nếu tồn tại hằng số $c > 0$ và $n_0$ sao cho $T(n) \le c \cdot f(n)$ với mọi $n \ge n_0$. Khi đánh giá chỉ giữ số hạng tăng nhanh nhất và bỏ hằng số: $T(n) = 3n^2 + 5n + 7 = O(n^2)$.",
   r"<b>Quy tắc cộng</b>: hai đoạn chương trình nối tiếp có độ phức tạp $O(f)$ và $O(g)$ thì cả đoạn là $O(\max(f, g))$. <b>Quy tắc nhân</b>: vòng lặp $O(f)$ lần, mỗi lần thực hiện đoạn lệnh $O(g)$ thì độ phức tạp là $O(f \cdot g)$. Lệnh đơn (gán, so sánh) là $O(1)$.",
   r"Các bậc thường gặp tăng dần: $O(1)$ hằng số; $O(\log n)$ lôgarit (tìm kiếm nhị phân); $O(n)$ tuyến tính (tìm kiếm tuần tự, tính tổng); $O(n \log n)$ (các thuật toán sắp xếp nhanh như <code>sorted</code>); $O(n^2)$ bình phương (nổi bọt, chọn, chèn); $O(2^n)$ hàm mũ (duyệt mọi tập con). Với dữ liệu lớn, khác biệt về bậc quan trọng hơn nhiều so với khác biệt về hằng số.",
  ], S(400, 156, table(10, 8, [["n", "log₂ n", "n", "n log₂ n", "n²"], ["10", "≈ 3", "10", "≈ 33", "100"], ["100", "≈ 7", "100", "≈ 664", "10 000"], ["1 000", "≈ 10", "1 000", "≈ 9 966", "1 000 000"], ["10⁶", "≈ 20", "10⁶", "≈ 2·10⁷", "10¹²"]], [70, 70, 70, 90, 80], rh=25), T(200, 150, "số phép toán theo các bậc độ phức tạp", "t sm a"), cap="So sánh tốc độ tăng của các hàm độ phức tạp"),
  [(r"Xác định độ phức tạp của đoạn chương trình", r"Đếm số lần lặp của từng vòng lặp; áp dụng quy tắc nhân cho vòng lặp lồng nhau, quy tắc cộng cho các đoạn nối tiếp; giữ số hạng bậc cao nhất.",
    [(r"Đánh giá độ phức tạp của đoạn chương trình sau theo n. " + py("""
n = 100
s = 0
for i in range(n):
    s = s + i
for i in range(n):
    for j in range(n):
        s = s + i * j
print(s)
"""), [
      r"Vòng lặp thứ nhất chạy $n$ lần, mỗi lần $O(1)$ ⇒ $O(n)$.",
      r"Hai vòng lồng nhau: $n \cdot n$ lần ⇒ $O(n^2)$ (quy tắc nhân).",
      r"Hai đoạn nối tiếp: $O(\max(n, n^2)) = O(n^2)$ (quy tắc cộng).",
      r"Vậy độ phức tạp thời gian của đoạn chương trình là $O(n^2)$."])]),
   (r"Rút gọn biểu thức thời gian về kí hiệu O", r"Bỏ các số hạng bậc thấp và hệ số hằng: giữ lại số hạng tăng nhanh nhất.",
    [(r"Viết dưới dạng O lớn: $T_1(n) = 5n + 100$; $T_2(n) = \dfrac{n(n-1)}{2}$; $T_3(n) = 2\log_2 n + 7$; $T_4(n) = 2024$.", [
      r"$T_1(n) = 5n + 100 = O(n)$.",
      r"$T_2(n) = \dfrac{n^2}{2} - \dfrac{n}{2} = O(n^2)$.",
      r"$T_3(n) = O(\log n)$; $T_4(n)$ là hằng số nên $O(1)$.",
      r"Vậy lần lượt là $O(n)$, $O(n^2)$, $O(\log n)$ và $O(1)$."])]),
  ]),
 U(r"Bài 25. Thực hành xác định độ phức tạp thời gian thuật toán", [
   r"Với vòng lặp mà số lần lặp của vòng trong phụ thuộc biến vòng ngoài, cần tính tổng: ví dụ vòng trong chạy $i$ lần với $i = 0, 1, …, n - 1$ thì tổng là $0 + 1 + … + (n - 1) = \dfrac{n(n-1)}{2}$, vẫn là $O(n^2)$.",
   r"Vòng lặp mà biến điều khiển giảm một nửa (hoặc tăng gấp đôi) sau mỗi bước chạy khoảng $\log_2 n$ lần ⇒ $O(\log n)$. Đây là lí do tìm kiếm nhị phân rất nhanh.",
   r"Có thể kiểm chứng bằng thực nghiệm: thêm biến đếm số phép toán, chạy với $n$ tăng gấp đôi; nếu số phép toán gấp đôi ⇒ $O(n)$, gấp bốn ⇒ $O(n^2)$, chỉ tăng thêm 1 ⇒ $O(\log n)$.",
  ], S(400, 150, codefig(["dem = 0", "for i in range(n):", "    for j in range(i):", "        dem += 1"], x=24, y=26, dy=22, W=260), T(270, 48, "n lần", "t sm a", "start"), T(270, 70, "i lần (i = 0..n−1)", "t sm a", "start"), T(200, 122, "tổng: 0 + 1 + … + (n − 1) = n(n − 1)/2", "t sm"), T(200, 142, "⇒ độ phức tạp O(n²)", "t b a"), cap="Đếm số lần lặp của hai vòng lặp lồng nhau phụ thuộc nhau"),
  [(r"Đếm số lần lặp bằng thực nghiệm", r"Thêm biến đếm vào thân vòng lặp trong cùng; chạy với nhiều giá trị n; so sánh với công thức lí thuyết.",
    [(r"Chạy đoạn chương trình trong hình với n = 10, 20, 40. Biến đếm bằng bao nhiêu và độ phức tạp là gì?", [
      r"Chương trình: " + py("""
def dem_lap(n):
    dem = 0
    for i in range(n):
        for j in range(i):
            dem += 1
    return dem

for n in [10, 20, 40]:
    print(n, dem_lap(n))
"""),
      r"Theo công thức $\dfrac{n(n-1)}{2}$: $45$, $190$, $780$; chương trình in đúng <code>10 45</code>, <code>20 190</code>, <code>40 780</code>.",
      r"Khi $n$ gấp đôi, số lần lặp tăng khoảng 4 lần ⇒ bậc hai.",
      r"Vậy độ phức tạp là $O(n^2)$."])]),
   (r"Nhận biết độ phức tạp lôgarit", r"Theo dõi biến điều khiển: nếu mỗi bước chia đôi (hoặc nhân đôi) thì số bước khoảng $\log_2 n$.",
    [(r"Đoạn chương trình sau in gì và có độ phức tạp bao nhiêu? " + py("""
n = 16
dem = 0
i = n
while i > 1:
    i = i // 2
    dem += 1
print(dem)
"""), [
      r"Giá trị i lần lượt: 16 → 8 → 4 → 2 → 1, có 4 lần lặp.",
      r"Tổng quát, số lần lặp bằng phần nguyên của $\log_2 n$.",
      r"Vậy chương trình in <code>4</code> và độ phức tạp là $O(\log n)$."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 6 (KHMT, phần 4). Thiết kế chương trình: làm mịn dần, mô đun, thư viện", [
  r"Phương pháp làm mịn dần: chia bài toán thành các bước lớn rồi chi tiết hoá từng bước cho tới khi viết được thành lệnh.",
  r"Thiết kế chương trình theo mô đun (hàm, tệp); lợi ích khi phát triển, kiểm thử, bảo trì.",
  r"Sử dụng thư viện chuẩn (math, random, time) và tự tạo thư viện riêng bằng tệp .py.",
 ], [
 U(r"Bài 26 – 27. Phương pháp làm mịn dần trong thiết kế chương trình", [
   r"<b>Làm mịn dần</b> (thiết kế từ trên xuống, top-down) là cách giải bài toán phức tạp bằng cách: trước hết mô tả lời giải bằng vài bước lớn (mức tổng quát), sau đó lần lượt chi tiết hoá (làm mịn) từng bước thành các bước nhỏ hơn, lặp lại cho tới khi mỗi bước đủ đơn giản để viết trực tiếp bằng câu lệnh.",
   r"Lợi ích: tập trung vào ý tưởng chính trước, tránh sa vào chi tiết; mỗi bước nhỏ dễ hiểu, dễ kiểm tra; các bước có thể giao cho nhiều người; thường mỗi bước lớn trở thành một hàm.",
   r"Ví dụ bài toán “in các số nguyên tố trong đoạn $[a; b]$”: mức 1 – nhập a, b; duyệt k từ a đến b; nếu k là số nguyên tố thì in k. Mức 2 – làm mịn “k là số nguyên tố”: k ≥ 2 và không có ước d với $2 \le d \le \sqrt{k}$. Mức 3 – viết thành vòng lặp kiểm tra ước.",
  ], S(400, 170, R(110, 8, 180, 28, "s f1", 6), T(200, 27, "In số nguyên tố trong [a; b]", "t sm b"), *[L(200, 36, cx, 60, "s") + R(cx - 60, 60, 120, 28, "s f2" if i == 2 else "s", 6) + T(cx, 79, t, "t sm") for i, (cx, t) in enumerate([(70, "Nhập a, b"), (200, "Duyệt k = a..b"), (330, "k nguyên tố?")])], L(330, 88, 330, 112, "s"), R(255, 112, 140, 50, "s", 6), T(325, 130, "k ≥ 2 và không có ước", "t sm"), T(325, 148, "d từ 2 đến √k", "t sm"), T(110, 130, "mức 1: các bước lớn", "t sm a"), T(110, 148, "mức 2: làm mịn bước khó", "t sm a"), cap="Làm mịn dần bài toán in các số nguyên tố"),
  [(r"Thiết kế chương trình bằng làm mịn dần", r"Viết các bước lớn → chọn bước chưa rõ để chi tiết hoá → biến mỗi bước thành hàm hoặc đoạn lệnh → ghép lại và chạy thử.",
    [(r"Viết chương trình in các số nguyên tố trong đoạn [a; b]. Chạy thử với a = 10, b = 30.", [
      r"Mức 1: nhập a, b; duyệt k; kiểm tra và in. Mức 2: hàm <code>nguyen_to(k)</code> kiểm tra ước từ 2 đến $\sqrt{k}$.",
      r"Chương trình: " + py("""
def nguyen_to(k):
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True

a, b = map(int, input().split())
for k in range(a, b + 1):
    if nguyen_to(k):
        print(k, end=' ')
""", inp=("10 30",)),
      r"Các số nguyên tố từ 10 đến 30: 11, 13, 17, 19, 23, 29.",
      r"Vậy chương trình in <code>11 13 17 19 23 29</code>."])]),
  ]),
 U(r"Bài 28 – 29. Thiết kế chương trình theo mô đun", [
   r"<b>Mô đun</b> là một phần chương trình tương đối độc lập, thực hiện một nhiệm vụ xác định, có “đầu vào – đầu ra” rõ ràng; trong Python mô đun có thể là một hàm hoặc một tệp <code>.py</code> chứa nhiều hàm. <b>Thiết kế theo mô đun</b> là chia chương trình thành các mô đun rồi ghép lại qua lời gọi hàm.",
   r"Lợi ích: dễ phân công cho nhiều người phát triển song song; mỗi mô đun kiểm thử riêng được; sửa hay nâng cấp một mô đun không ảnh hưởng mô đun khác (nếu giữ nguyên cách gọi); dùng lại mô đun ở chương trình khác; chương trình chính ngắn gọn, dễ đọc.",
   r"Nguyên tắc: mỗi mô đun làm <b>một việc</b>; trao đổi dữ liệu qua tham số và giá trị trả về (hạn chế biến toàn cục); đặt tên có ý nghĩa; viết chú thích mô tả đầu vào, đầu ra. Làm mịn dần và thiết kế mô đun thường đi cùng nhau: mỗi bước lớn trở thành một mô đun.",
  ], S(420, 150, tree("Chương trình chính", [("nhap_diem", "đọc danh", "sách điểm"), ("trung_binh", "tính điểm", "trung bình"), ("xep_loai", "Tốt, Khá,", "Đạt…"), ("bao_cao", "in kết", "quả")], W=420, w=96), cap="Chương trình quản lí điểm chia thành các mô đun"),
  [(r"Chia chương trình thành mô đun", r"Liệt kê các nhiệm vụ; mỗi nhiệm vụ là một hàm với tham số, giá trị trả về; chương trình chính chỉ gọi các hàm theo thứ tự.",
    [(r"Viết chương trình nhập các điểm trên một dòng, in điểm trung bình (làm tròn 2 chữ số) và xếp loại theo mô đun như hình. Chạy với <code>8 7 9 6</code>.", [
      r"Chương trình: " + py("""
def nhap_diem():
    return [float(x) for x in input().split()]

def trung_binh(D):
    return sum(D) / len(D)

def xep_loai(tb):
    if tb >= 8:
        return 'Tốt'
    if tb >= 6.5:
        return 'Khá'
    if tb >= 5:
        return 'Đạt'
    return 'Chưa đạt'

def bao_cao(D):
    tb = trung_binh(D)
    print('Điểm TB:', round(tb, 2), '-', xep_loai(tb))

bao_cao(nhap_diem())
""", inp=("8 7 9 6",)),
      r"Trung bình: $(8 + 7 + 9 + 6) : 4 = 7{,}5$ ⇒ thuộc khoảng $[6{,}5; 8)$ ⇒ Khá.",
      r"Mỗi hàm có thể kiểm thử riêng, ví dụ <code>xep_loai(8)</code> phải trả về Tốt.",
      r"Vậy chương trình in <code>Điểm TB: 7.5 - Khá</code>."])]),
  ]),
 U(r"Bài 30 – 31. Thiết lập thư viện cho chương trình", [
   r"<b>Thư viện</b> là tập hợp các mô đun (hàm, hằng, lớp) đã viết sẵn để dùng lại. Python có <b>thư viện chuẩn</b> đi kèm: <code>math</code> (sqrt, pi, gcd, factorial, floor, ceil), <code>random</code> (randint, choice, shuffle), <code>time</code>, <code>datetime</code>…; và rất nhiều thư viện ngoài cài bằng <code>pip</code> (numpy, pandas, matplotlib…).",
   r"Cách nạp: <code>import math</code> rồi gọi <code>math.sqrt(16)</code>; <code>from math import sqrt, pi</code> rồi gọi trực tiếp <code>sqrt(16)</code>; đặt tên ngắn <code>import random as rd</code>. Ví dụ " + py("""
import math
r = 2
print(round(math.pi * r ** 2, 2), math.sqrt(16), math.gcd(12, 18), math.factorial(5))
""") + r" in <code>12.57 4.0 6 120</code>.",
   r"<b>Tự tạo thư viện</b>: viết các hàm vào một tệp, ví dụ <code>hinh_hoc.py</code>, đặt cùng thư mục với chương trình; trong chương trình viết <code>import hinh_hoc</code> và gọi <code>hinh_hoc.dien_tich_tron(2)</code>. Phần mã chỉ chạy khi thực thi trực tiếp tệp thư viện đặt trong khối <code>if __name__ == '__main__':</code> (thường dùng để thử các hàm).",
  ], S(420, 260, T(210, 14, "hinh_hoc.py (thư viện tự tạo)", "t b"), codefig(["import math", "def dien_tich_tron(r):", "    return math.pi * r * r", "def chu_vi_tron(r):", "    return 2 * math.pi * r"], x=30, y=40, dy=18, W=420), Ar(210, 126, 210, 148), T(222, 142, "import hinh_hoc", "t sm a", "start"), T(210, 164, "main.py (chương trình chính)", "t b"), codefig(["import hinh_hoc", "r = 3", "S = hinh_hoc.dien_tich_tron(r)", "print(round(S, 2))"], x=30, y=190, dy=18, W=420), cap="Chương trình main.py dùng thư viện tự tạo hinh_hoc.py"),
  [(r"Sử dụng thư viện chuẩn", r"Xác định hàm cần dùng thuộc thư viện nào, nạp bằng import, gọi đúng tên và tham số.",
    [(r"Viết chương trình nhập độ dài hai cạnh góc vuông, in độ dài cạnh huyền (làm tròn 2 chữ số) bằng thư viện math. Chạy với <code>3 5</code>.", [
      r"Cạnh huyền $c = \sqrt{a^2 + b^2}$, dùng <code>math.sqrt</code>.",
      r"Chương trình: " + py("""
import math
a, b = map(float, input().split())
c = math.sqrt(a * a + b * b)
print(round(c, 2))
""", inp=("3 5",)),
      r"$c = \sqrt{9 + 25} = \sqrt{34} \approx 5{,}83$.",
      r"Vậy chương trình in <code>5.83</code>."])]),
   (r"Tạo và dùng thư viện riêng", r"Ghi các hàm dùng chung vào tệp .py; ở chương trình khác dùng import tên_tệp (không có đuôi .py) hoặc from tên_tệp import tên_hàm.",
    [(r"Với tệp <code>hinh_hoc.py</code> trong hình, viết chương trình in chu vi hình tròn bán kính 1 (làm tròn 2 chữ số) bằng cách nạp riêng hàm <code>chu_vi_tron</code>.", [
      r"Nạp riêng một hàm: <code>from hinh_hoc import chu_vi_tron</code>, khi đó gọi trực tiếp không cần tiền tố.",
      r"Chương trình: " + py("""
from hinh_hoc import chu_vi_tron
print(round(chu_vi_tron(1), 2))
""", err=True),
      r"$C = 2\pi \cdot 1 \approx 6{,}28$; tệp <code>hinh_hoc.py</code> phải nằm cùng thư mục với chương trình.",
      r"Vậy chương trình in <code>6.28</code>."])]),
  ]),
 ]),
]

G = {"11": G11}
