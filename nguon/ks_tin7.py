# Sổ tay Tin học 7 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
from ks_van6 import boxes, tree
from ks_anh6 import two
SUBJ = "Tin học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def cells(x0, y, vals, w=38, h=28, hi=(), dim=(), idx=True):
    """Dãy ô số: hi = chỉ số ô tô màu, dim = chỉ số ô bị loại (xám); idx: ghi số thứ tự phía trên."""
    out = ""
    for i, v in enumerate(vals):
        x = x0 + i * w
        c = "s f1" if i in hi else ("s g" if i in dim else "s")
        out += R(x, y, w, h, c) + T(x + w / 2, y + h * 0.66, str(v), "t g" if i in dim else ("t b" if i in hi else "t"))
        if idx: out += T(x + w / 2, y - 5, str(i + 1), "t sm g")
    return out

def sheet():
    """Cửa sổ trang tính thu nhỏ: hộp tên, thanh công thức, lưới ô."""
    out = R(10, 8, 50, 20, "s", 3) + T(35, 22, "B3", "t sm b") + R(66, 8, 284, 20, "s", 3) + T(74, 22, "fx   Bình", "t sm", "start")
    cw = [30, 50, 100, 80, 80]; xs = [10]
    for w in cw: xs.append(xs[-1] + w)
    hdr = ["", "A", "B", "C", "D"]
    data = [["STT", "Họ tên", "Toán", "Tin"], ["1", "An", "8", "9"], ["2", "Bình", "7", "10"], ["3", "Chi", "9", "8"]]
    y = 36
    for c in range(5):
        out += R(xs[c], y, cw[c], 20, "s thin f2") + T(xs[c] + cw[c] / 2, y + 14, hdr[c], "t sm b")
    for r in range(4):
        yy = y + 20 + r * 22
        out += R(xs[0], yy, cw[0], 22, "s thin f2") + T(xs[0] + 15, yy + 15, str(r + 1), "t sm b")
        for c in range(4):
            v = data[r][c]; x = xs[c + 1]; w = cw[c + 1]
            num = v.isdigit() and r > 0
            out += R(x, yy, w, 22, "s thin")
            out += T(x + w - 6, yy + 15, v, "t sm", "end") if num else T(x + 6, yy + 15, v, "t sm", "start")
    out += R(xs[2], y + 20 + 2 * 22, cw[2], 22, "s a")
    return out

def dirtree(items, x0=20, y0=20, dy=18, ind=24):
    """Cây thư mục: items = [(mức, tên)]; nối nét từ thư mục cha xuống con."""
    out = ""; ys = []
    for i, (lv, n) in enumerate(items):
        y = y0 + i * dy; ys.append(y); x = x0 + lv * ind
        out += T(x, y, n, "t sm b" if "." not in n else "t sm", "start")
        if lv:
            j = max(k for k in range(i) if items[k][0] == lv - 1)
            px = x0 + (lv - 1) * ind + 6
            out += L(px, ys[j] + 4, px, y - 4, "s thin") + L(px, y - 4, x - 4, y - 4, "s thin")
    return out

G7 = [
CH(r"Chủ đề 1. Máy tính và cộng đồng", [
  r"Thiết bị vào – ra; sử dụng thiết bị đúng cách, an toàn.",
  r"Hệ điều hành và phần mềm ứng dụng; tệp chương trình, tệp dữ liệu, phần mở rộng.",
  r"Quản lí tệp, thư mục; bảo vệ dữ liệu (sao lưu, phòng chống virus).",
 ], [
 U(r"Bài 1. Thiết bị vào – ra", [
   r"<b>Thiết bị vào</b> (thiết bị nhập) dùng để đưa dữ liệu, lệnh vào máy tính: bàn phím, chuột, bàn di chuột (touchpad), máy quét, micro, webcam, bút cảm ứng, các loại cảm biến (nhiệt độ, ánh sáng…).",
   r"<b>Thiết bị ra</b> (thiết bị xuất) dùng để đưa kết quả xử lí ra cho người dùng: màn hình, máy in, loa, tai nghe, máy chiếu. Có thiết bị <b>vừa vào vừa ra</b> như màn hình cảm ứng (vừa hiển thị vừa nhận thao tác chạm), thiết bị lưu trữ (ổ cứng, USB, thẻ nhớ: vừa ghi vừa đọc dữ liệu).",
   r"Thiết bị vào – ra có nhiều loại, hình dạng khác nhau, nhưng đều làm nhiệm vụ <b>chuyển đổi</b> giữa dạng thông tin con người dùng (chữ, âm thanh, hình ảnh) và dữ liệu số máy tính xử lí.",
   r"<b>Sử dụng đúng cách, an toàn</b>: cắm, rút thiết bị đúng cổng, nhẹ tay; không để nước, đồ ăn gần máy; tắt máy bằng lệnh Shut down chứ không rút điện đột ngột; không dùng tay ướt chạm ổ điện; ngồi đúng tư thế, giữ khoảng cách với màn hình. Thao tác sai có thể làm <b>hỏng thiết bị, mất dữ liệu</b> hoặc gây nguy hiểm.",
  ], S(360, 120, boxes([("Thiết bị vào", "bàn phím, chuột"), ("Máy tính", "xử lí, lưu trữ"), ("Thiết bị ra", "màn hình, loa")], y=18), T(180, 92, "Vừa vào vừa ra: màn hình cảm ứng, ổ cứng, USB", "t sm a"), cap="Dữ liệu đi từ thiết bị vào, qua máy tính, đến thiết bị ra"),
  [(r"Phân loại thiết bị vào – ra", r"Hỏi: thiết bị đưa dữ liệu <i>vào</i> máy hay đưa kết quả <i>ra</i> cho người dùng? Nếu làm được cả hai việc thì là thiết bị vừa vào vừa ra.",
    [(r"Phân loại các thiết bị: máy quét, máy chiếu, micro, tai nghe, màn hình cảm ứng, cảm biến nhiệt độ.", [
      r"Thiết bị vào: máy quét (đưa ảnh tài liệu vào), micro (âm thanh vào), cảm biến nhiệt độ (số đo vào).",
      r"Thiết bị ra: máy chiếu (hình ảnh ra), tai nghe (âm thanh ra).",
      r"Màn hình cảm ứng vừa nhận thao tác chạm vừa hiển thị kết quả.",
      r"Vậy có 3 thiết bị vào, 2 thiết bị ra và 1 thiết bị vừa vào vừa ra."])]),
   (r"Nhận ra thao tác sai khi dùng máy tính", r"Đối chiếu với quy tắc: an toàn điện, bảo vệ thiết bị, bảo vệ dữ liệu, bảo vệ sức khoẻ.",
    [(r"Bạn Nam đang soạn bài thì rút phích điện để tắt máy cho nhanh. Việc làm này có hại gì? Nên làm thế nào?", [
      r"Tắt đột ngột: phần mềm chưa kịp lưu, dữ liệu đang soạn bị mất; ổ cứng có thể bị lỗi.",
      r"Cách đúng: lưu bài (Ctrl+S), đóng các phần mềm, chọn Start → Power → Shut down.",
      r"Chỉ rút điện khi máy đã tắt hẳn.",
      r"Vậy tắt máy phải theo đúng quy trình để tránh mất dữ liệu và hỏng máy."])]),
  ]),
 U(r"Bài 2. Phần mềm máy tính", [
   r"<b>Hệ điều hành</b> là phần mềm đặc biệt, được nạp đầu tiên khi bật máy; nó quản lí và điều phối phần cứng (CPU, bộ nhớ, thiết bị vào – ra), quản lí tệp, và tạo môi trường để các phần mềm khác chạy. Ví dụ: Windows, macOS, Linux (máy tính); Android, iOS (điện thoại).",
   r"<b>Phần mềm ứng dụng</b> đáp ứng một nhu cầu cụ thể của người dùng: soạn thảo văn bản (Word), bảng tính (Excel), trình chiếu (PowerPoint), trình duyệt web, phần mềm học tập, trò chơi… Phần mềm ứng dụng chỉ chạy được khi đã có hệ điều hành.",
   r"<b>Tệp</b> là đơn vị lưu trữ dữ liệu. Tên tệp gồm <b>phần tên</b> và <b>phần mở rộng</b>, ngăn cách bởi dấu chấm, ví dụ <i>baitap.docx</i>. Phần mở rộng cho biết loại tệp: .docx (văn bản Word), .xlsx (bảng tính), .pptx (trình chiếu), .jpg/.png (ảnh), .mp3 (âm thanh), .mp4 (video), .pdf, .txt.",
   r"<b>Tệp chương trình</b> chứa các lệnh để máy thực hiện (trên Windows thường có đuôi .exe); <b>tệp dữ liệu</b> chứa dữ liệu do phần mềm tạo ra hoặc sử dụng (văn bản, ảnh, nhạc…). Không nên mở tệp .exe lạ vì có thể chứa virus.",
  ], S(360, 140, *[R(60, 8 + i * 32, 240, 26, c, 6) + T(180, 26 + i * 32, n, "t b" if i in (1, 2) else "t sm") for i, (n, c) in enumerate([("Người dùng", "s"), ("Phần mềm ứng dụng", "s f1"), ("Hệ điều hành", "s f2"), ("Phần cứng: CPU, bộ nhớ, thiết bị", "s")])], cap="Hệ điều hành là cầu nối giữa phần cứng và phần mềm ứng dụng"),
  [(r"Phân biệt hệ điều hành và phần mềm ứng dụng", r"Phần mềm quản lí cả máy, chạy trước tiên ⇒ hệ điều hành; phần mềm phục vụ một công việc cụ thể ⇒ phần mềm ứng dụng.",
    [(r"Phân loại: Windows 11, Microsoft Word, Android, trình duyệt Chrome, Scratch, iOS.", [
      r"Hệ điều hành: Windows 11, Android, iOS (quản lí máy tính, điện thoại).",
      r"Phần mềm ứng dụng: Word (soạn văn bản), Chrome (duyệt web), Scratch (lập trình).",
      r"Vậy có 3 hệ điều hành và 3 phần mềm ứng dụng."])]),
   (r"Nhận biết loại tệp qua phần mở rộng", r"Tìm phần sau dấu chấm cuối cùng của tên tệp rồi đối chiếu với bảng phần mở rộng.",
    [(r"Cho các tệp: lop7a.xlsx, que_huong.mp3, setup.exe, thuyet_trinh.pptx, anh_lop.jpg. Tệp nào là tệp chương trình? Các tệp còn lại thuộc loại gì?", [
      r"setup.exe có đuôi .exe ⇒ tệp chương trình.",
      r"lop7a.xlsx: bảng tính; que_huong.mp3: âm thanh; thuyet_trinh.pptx: trình chiếu; anh_lop.jpg: ảnh.",
      r"Vậy chỉ setup.exe là tệp chương trình, bốn tệp kia là tệp dữ liệu."])]),
  ]),
 U(r"Bài 3. Quản lí dữ liệu trong máy tính", [
   r"Dữ liệu được tổ chức theo <b>cấu trúc cây thư mục</b>: ổ đĩa (C:, D:) chứa thư mục, thư mục chứa thư mục con và tệp. <b>Đường dẫn</b> chỉ vị trí của tệp, ví dụ <i>D:\HocTap\Tin7\baitap.docx</i>.",
   r"Các thao tác với tệp, thư mục (trong File Explorer): tạo thư mục mới (New folder), đổi tên (F2), sao chép (Ctrl+C rồi Ctrl+V), di chuyển (Ctrl+X rồi Ctrl+V), xoá (Delete). Tệp bị xoá được đưa vào <b>Thùng rác</b> (Recycle Bin) và có thể khôi phục (Restore); Shift+Delete xoá hẳn.",
   r"<b>Sao chép</b> tạo thêm một bản, bản gốc vẫn còn; <b>di chuyển</b> chuyển tệp sang chỗ mới, chỗ cũ không còn. Đặt tên tệp, thư mục ngắn gọn, gợi nhớ nội dung.",
   r"<b>Bảo vệ dữ liệu</b>: dữ liệu có thể mất do hỏng thiết bị, xoá nhầm, virus, mất máy. Cần <b>sao lưu định kì</b> sang thiết bị khác (USB, ổ cứng ngoài) hoặc lưu trữ trực tuyến (Google Drive, OneDrive); cài phần mềm diệt virus; đặt mật khẩu cho máy và tài khoản.",
  ], S(360, 140, dirtree([(0, "D:"), (1, "HocTap"), (2, "Tin7"), (3, "baitap.docx"), (2, "Toan7"), (1, "GiaiTri"), (2, "nhac.mp3")]),
     R(190, 40, 160, 66, "s f1", 8), T(270, 60, "Đường dẫn của baitap:", "t sm"), T(270, 82, "D:\\HocTap\\Tin7\\", "t sm a"), T(270, 98, "baitap.docx", "t sm a"), cap="Cây thư mục và đường dẫn đến một tệp"),
  [(r"Viết đường dẫn của tệp", r"Đi từ ổ đĩa, lần lượt qua từng thư mục chứa tệp, ngăn cách bởi dấu \ , cuối cùng là tên tệp.",
    [(r"Ổ D có thư mục HocTap, trong HocTap có thư mục Van7 chứa tệp camnhan.docx. Viết đường dẫn của tệp.", [
      r"Bắt đầu từ ổ đĩa: D:",
      r"Qua thư mục HocTap, rồi thư mục con Van7.",
      r"Cuối cùng là tên tệp camnhan.docx.",
      r"Vậy đường dẫn là D:\HocTap\Van7\camnhan.docx."])]),
   (r"Chọn thao tác quản lí tệp phù hợp", r"Cần giữ bản gốc ⇒ sao chép; không cần giữ ở chỗ cũ ⇒ di chuyển; muốn bỏ đi ⇒ xoá (còn khôi phục được trong Thùng rác).",
    [(r"Em muốn mang tệp baitap.docx từ máy ở nhà lên trường nhưng vẫn giữ tệp ở máy nhà. Em làm thế nào?", [
      r"Cần giữ bản gốc ở máy nhà ⇒ dùng thao tác sao chép.",
      r"Chọn tệp, nhấn Ctrl+C; mở ổ USB, nhấn Ctrl+V.",
      r"Bản sao trên USB cũng là một bản sao lưu phòng khi máy nhà gặp sự cố.",
      r"Vậy em sao chép (Ctrl+C, Ctrl+V) tệp sang USB chứ không di chuyển."])]),
  ]),
 ]),
CH(r"Chủ đề 2. Tổ chức lưu trữ, tìm kiếm và trao đổi thông tin", [
  r"Mạng xã hội: khái niệm, lợi ích, tác hại; các kênh trao đổi thông tin phổ biến trên Internet.",
 ], [
 U(r"Bài 4. Mạng xã hội và một số kênh trao đổi thông tin trên Internet", [
   r"<b>Mạng xã hội</b> là ứng dụng trên Internet cho phép người dùng tạo tài khoản, kết bạn, chia sẻ bài viết, ảnh, video, bình luận và nhắn tin. Ví dụ: Facebook, Zalo, YouTube, TikTok, Instagram.",
   r"Các <b>kênh trao đổi thông tin</b> khác trên Internet: thư điện tử, diễn đàn (hỏi – đáp theo chủ đề), blog (nhật kí trực tuyến), ứng dụng nhắn tin và gọi video, website. Mỗi kênh có mục đích riêng: thư điện tử trang trọng, phù hợp công việc; nhắn tin nhanh, thân mật.",
   r"<b>Lợi ích</b>: kết nối bạn bè, người thân; học tập, trao đổi nhóm; cập nhật tin tức; chia sẻ sở thích. <b>Tác hại</b>: nghiện mạng, mất thời gian; tin giả; lộ thông tin cá nhân; bị lừa đảo, bắt nạt; tiếp xúc nội dung xấu.",
   r"Sử dụng an toàn: tuân thủ quy định độ tuổi của từng mạng xã hội (nhiều mạng yêu cầu từ 13 tuổi), có sự hướng dẫn của cha mẹ; đặt chế độ riêng tư; không chia sẻ địa chỉ nhà, số điện thoại, mật khẩu; chỉ kết bạn với người quen; kiểm chứng tin trước khi chia sẻ.",
  ], S(360, 125, tree("Kênh trao đổi", [("Mạng xã hội", "Facebook, Zalo"), ("Thư điện tử", "Gmail, Outlook"), ("Diễn đàn", "hỏi – đáp, blog")], y0=10), cap="Một số kênh trao đổi thông tin trên Internet"),
  [(r"Chọn kênh trao đổi phù hợp", r"Xét mục đích (trang trọng hay thân mật, cần nhanh hay cần lưu lại, gửi cho một người hay nhiều người) rồi chọn kênh.",
    [(r"Em cần (1) gửi bài thuyết trình kèm tệp cho cô giáo; (2) hẹn nhóm bạn học lúc 8 giờ tối nay. Nên dùng kênh nào?", [
      r"(1) Cần trang trọng, đính kèm tệp, lưu lại được ⇒ thư điện tử.",
      r"(2) Cần nhanh, thông báo cho cả nhóm cùng lúc ⇒ nhóm nhắn tin (Zalo, Messenger…).",
      r"Vậy gửi bài cho cô bằng thư điện tử, hẹn nhóm bạn bằng ứng dụng nhắn tin."])]),
   (r"Đánh giá một hành động trên mạng xã hội", r"Kiểm tra: có lộ thông tin cá nhân không? Thông tin có được kiểm chứng không? Có làm tổn thương người khác không?",
    [(r"Bạn Hoa đăng ảnh chụp thời khoá biểu kèm địa chỉ nhà và số điện thoại ở chế độ công khai. Nhận xét?", [
      r"Địa chỉ, số điện thoại, lịch học là thông tin cá nhân.",
      r"Chế độ công khai: người lạ cũng xem được, có thể bị lợi dụng (lừa đảo, theo dõi).",
      r"Nên xoá bài, hoặc che thông tin cá nhân và chỉ chia sẻ với bạn bè.",
      r"Vậy việc làm của Hoa không an toàn vì làm lộ thông tin cá nhân."])]),
  ]),
 ]),
CH(r"Chủ đề 3. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Văn hoá ứng xử khi giao tiếp qua mạng; tác hại của nghiện Internet; cách xử lí khi gặp nội dung xấu hoặc bị bắt nạt trên mạng.",
 ], [
 U(r"Bài 5. Ứng xử trên mạng", [
   r"<b>Giao tiếp có văn hoá</b> trên mạng: lịch sự, tôn trọng người khác như khi nói chuyện trực tiếp; dùng ngôn ngữ trong sáng, không nói tục, không viết toàn chữ in hoa (giống như quát); không bình luận xúc phạm, không chia sẻ thông tin, hình ảnh của người khác khi chưa được đồng ý.",
   r"<b>Một số hành vi sai trái</b>: bắt nạt, đe doạ, bêu riếu người khác; lan truyền tin giả; vào trang web có nội dung bạo lực, đồi trụy; đăng tải nội dung vi phạm bản quyền. Luật An ninh mạng (2018) nghiêm cấm việc đăng tải, phát tán thông tin sai sự thật, xúc phạm danh dự người khác.",
   r"<b>Nghiện Internet</b> (dùng quá nhiều, bỏ bê học tập, ngủ ít, cáu gắt khi không được dùng mạng) gây hại sức khoẻ, kết quả học tập và các mối quan hệ. Cần đặt giới hạn thời gian, tham gia hoạt động ngoài trời.",
   r"<b>Khi gặp nội dung xấu hoặc bị bắt nạt</b>: không trả lời, không chia sẻ tiếp; giữ lại bằng chứng (chụp màn hình); chặn và báo cáo tài khoản; kể ngay với bố mẹ, thầy cô.",
  ], S(360, 120, two("Nên làm", "lịch sự, tôn trọng", "Không nên", "bắt nạt, tin giả"), T(180, 108, "Bị bắt nạt: giữ bằng chứng → chặn → báo người lớn", "t sm a"), cap="Ứng xử có văn hoá trên mạng"),
  [(r"Xử lí tình huống trên mạng", r"Bình tĩnh, không đáp trả; giữ bằng chứng; dùng chức năng chặn, báo cáo; nhờ người lớn tin cậy giúp đỡ.",
    [(r"Một tài khoản lạ liên tục nhắn tin chê bai, đe doạ em. Em nên làm gì?", [
      r"Không nhắn lại, không đáp trả bằng lời lẽ xấu.",
      r"Chụp màn hình các tin nhắn làm bằng chứng.",
      r"Chặn tài khoản đó và báo cáo với mạng xã hội.",
      r"Kể với bố mẹ hoặc thầy cô để được hỗ trợ.",
      r"Vậy em cần bình tĩnh, giữ bằng chứng, chặn – báo cáo và nhờ người lớn giúp."])]),
   (r"Nhận xét một cách ứng xử", r"Đối chiếu với chuẩn mực: có tôn trọng người khác, có đúng sự thật, có được phép chia sẻ không.",
    [(r"Bạn Minh chụp ảnh bạn cùng lớp đang ngủ gật rồi đăng lên nhóm lớp kèm lời chế giễu. Nhận xét hành động này.", [
      r"Chụp và đăng ảnh người khác khi chưa được đồng ý là xâm phạm quyền hình ảnh.",
      r"Lời chế giễu làm bạn bị tổn thương, là một hình thức bắt nạt trên mạng.",
      r"Minh cần gỡ ảnh và xin lỗi bạn.",
      r"Vậy hành động của Minh là ứng xử thiếu văn hoá, không được làm."])]),
  ]),
 ]),
CH(r"Chủ đề 4 (phần 1). Ứng dụng tin học: Bảng tính điện tử", [
  r"Làm quen bảng tính: trang tính, hàng, cột, ô, vùng; nhập và sửa dữ liệu.",
  r"Tính toán tự động bằng công thức; dùng hàm SUM, AVERAGE, MAX, MIN, COUNT.",
  r"Trình bày, hoàn thiện và in bảng tính.",
 ], [
 U(r"Bài 6. Làm quen với phần mềm bảng tính", [
   r"<b>Phần mềm bảng tính</b> (Microsoft Excel, Google Sheets, LibreOffice Calc) giúp ghi dữ liệu dạng bảng, tính toán tự động, sắp xếp, vẽ biểu đồ. Một tệp bảng tính (<i>workbook</i>, đuôi .xlsx) gồm nhiều <b>trang tính</b> (<i>sheet</i>).",
   r"Trang tính gồm các <b>cột</b> (tên A, B, C, …) và các <b>hàng</b> (số 1, 2, 3, …). Giao của một cột và một hàng là một <b>ô</b>; <b>địa chỉ ô</b> = tên cột + số hàng, ví dụ B3. Một <b>vùng</b> (khối ô hình chữ nhật) được viết bằng ô góc trên trái : ô góc dưới phải, ví dụ A1:C4.",
   r"<b>Hộp tên</b> (Name Box) hiện địa chỉ ô đang chọn; <b>thanh công thức</b> hiện nội dung (dữ liệu hoặc công thức) của ô đó.",
   r"Nhập dữ liệu: chọn ô, gõ, nhấn Enter. Sửa: nháy đúp vào ô hoặc sửa trên thanh công thức; xoá: nhấn Delete. Mặc định dữ liệu <b>số</b> được căn <b>phải</b>, dữ liệu <b>văn bản</b> được căn <b>trái</b> — nhờ đó dễ phát hiện số nhập sai (ví dụ gõ chữ o thay số 0).",
  ], S(360, 150, sheet(), cap="Ô B3 đang chọn: hộp tên ghi B3, thanh công thức hiện Bình; số căn phải, chữ căn trái"),
  [(r"Xác định địa chỉ ô, vùng và số ô của vùng", r"Địa chỉ ô: cột trước, hàng sau. Vùng X:Y có (số cột) × (số hàng) ô.",
    [(r"Vùng B2:D6 gồm bao nhiêu ô?", [
      r"Các cột: B, C, D ⇒ 3 cột.",
      r"Các hàng: 2, 3, 4, 5, 6 ⇒ 5 hàng.",
      r"Số ô: $3 \times 5 = 15$.",
      r"Vậy vùng B2:D6 gồm 15 ô."])]),
   (r"Nhận biết dữ liệu số hay văn bản", r"Quan sát cách căn lề mặc định: căn phải là số, căn trái là văn bản.",
    [(r"Bạn Lan gõ điểm 10 nhưng thấy ô bị căn trái, không cộng được. Vì sao?", [
      r"Ô căn trái ⇒ máy hiểu là văn bản chứ không phải số.",
      r"Có thể Lan gõ chữ o (hoặc chữ l) thay cho số 0 (hoặc số 1), hay có dấu cách thừa.",
      r"Xoá và gõ lại đúng chữ số 10, ô sẽ căn phải.",
      r"Vậy dữ liệu bị nhập sai thành văn bản nên không tính toán được."])]),
  ]),
 U(r"Bài 7. Tính toán tự động trên bảng tính", [
   r"<b>Công thức</b> luôn bắt đầu bằng dấu <b>=</b>, gồm số, địa chỉ ô, phép toán và dấu ngoặc. Các phép toán: + (cộng), - (trừ), * (nhân), / (chia), ^ (luỹ thừa). Thứ tự thực hiện như trong toán: ngoặc → luỹ thừa → nhân, chia → cộng, trừ.",
   r"Nhập công thức: chọn ô, gõ = và công thức, nhấn Enter. Ô hiển thị <b>kết quả</b>, còn thanh công thức hiển thị <b>công thức</b>.",
   r"Nên dùng <b>địa chỉ ô</b> thay cho số cụ thể: khi dữ liệu trong ô thay đổi, kết quả được <b>tự động cập nhật</b>. Ví dụ ô C1 chứa =A1+B1; sửa A1 thì C1 tự tính lại.",
   r"<b>Sao chép công thức</b> (kéo thả tay nắm ở góc dưới phải ô, hoặc Ctrl+C, Ctrl+V): địa chỉ ô trong công thức tự thay đổi theo vị trí mới (địa chỉ tương đối). Ví dụ ô D2 có =B2*C2, sao chép xuống D3 thành =B3*C3.",
  ], S(360, 140, table(20, 10, [["Phép toán", "+", "-", "*", "/", "^"], ["Ý nghĩa", "cộng", "trừ", "nhân", "chia", "luỹ thừa"]], [70, 48, 48, 48, 48, 58]),
     table(40, 70, [["", "A", "B", "C"], ["1", "5", "3", "8"]], [30, 60, 60, 90]), R(190, 94, 90, 24, "s a"), T(310, 135, "C1 chứa =A1+B1", "t sm a", "end"), T(30, 135, "kết quả hiện 8", "t sm", "start"), cap="Các phép toán và một công thức trong ô C1"),
  [(r"Viết công thức tính toán", r"Xác định ô chứa dữ liệu, viết biểu thức toán học rồi thay số bằng địa chỉ ô, thêm dấu = ở đầu.",
    [(r"Ô B2 chứa đơn giá 12000, ô C2 chứa số lượng 5. Viết công thức tính thành tiền ở D2 và cho biết kết quả.", [
      r"Thành tiền = đơn giá × số lượng.",
      r"Công thức tại D2: =B2*C2.",
      r"Kết quả: $12000 \times 5 = 60000$.",
      r"Vậy D2 chứa =B2*C2 và hiển thị 60000."])]),
   (r"Sao chép công thức", r"Khi sao chép, hàng tăng (giảm) bao nhiêu thì số hàng trong địa chỉ ô tăng (giảm) bấy nhiêu; cột cũng vậy.",
    [(r"Ô E2 chứa =(B2+C2+D2)/3. Sao chép công thức sang ô E5 thì được công thức gì?", [
      r"Từ hàng 2 xuống hàng 5: tăng 3 hàng, cột không đổi.",
      r"Mỗi địa chỉ tăng số hàng thêm 3: B2 → B5, C2 → C5, D2 → D5.",
      r"Vậy E5 chứa =(B5+C5+D5)/3."])]),
  ]),
 U(r"Bài 8. Công cụ hỗ trợ tính toán", [
   r"<b>Hàm</b> là công thức được định nghĩa sẵn. Cú pháp: <b>=Tên_hàm(các tham số)</b>; tham số có thể là số, địa chỉ ô, vùng, cách nhau bởi dấu phẩy (hoặc chấm phẩy tuỳ cài đặt máy).",
   r"Năm hàm thường dùng: <b>SUM</b> (tính tổng), <b>AVERAGE</b> (trung bình cộng), <b>MAX</b> (giá trị lớn nhất), <b>MIN</b> (giá trị nhỏ nhất), <b>COUNT</b> (đếm số ô chứa dữ liệu số). Ví dụ =SUM(B2:B6), =MAX(A1,C1,E1).",
   r"Nhập hàm: gõ trực tiếp, hoặc dùng nút AutoSum (Σ) trên dải lệnh Home/Formulas. Hàm bỏ qua ô trống và ô chứa văn bản khi tính SUM, AVERAGE, MAX, MIN; COUNT chỉ đếm ô có số.",
   r"Lỗi hay gặp: quên dấu =, viết sai tên hàm (hiện lỗi #NAME?), dùng dấu ngoặc không đủ cặp, chọn sai vùng dữ liệu.",
  ], S(360, 165, table(15, 10, [["Hàm", "Ý nghĩa", "Ví dụ"], ["SUM", "tính tổng", "=SUM(B2:B6)"], ["AVERAGE", "trung bình cộng", "=AVERAGE(B2:B6)"], ["MAX", "lớn nhất", "=MAX(B2:B6)"], ["MIN", "nhỏ nhất", "=MIN(B2:B6)"], ["COUNT", "đếm ô chứa số", "=COUNT(B2:B6)"]], [80, 120, 130]), cap="Năm hàm cơ bản trong bảng tính"),
  [(r"Tính giá trị của hàm", r"Liệt kê giá trị các ô trong vùng (bỏ qua ô trống, ô văn bản), rồi tính theo ý nghĩa của hàm.",
    [(r"Các ô B2:B6 lần lượt chứa 8; 6; (trống); 9; vắng. Tính =SUM(B2:B6), =AVERAGE(B2:B6), =COUNT(B2:B6).", [
      r"Các ô chứa số: 8, 6, 9 (ô trống và ô chữ «vắng» bị bỏ qua).",
      r"SUM $= 8 + 6 + 9 = 23$.",
      r"COUNT $= 3$; AVERAGE $= 23 : 3 \approx 7{,}67$.",
      r"Vậy SUM = 23, AVERAGE ≈ 7,67, COUNT = 3."])]),
   (r"Chọn hàm phù hợp với yêu cầu", r"Tổng → SUM; trung bình → AVERAGE; cao nhất → MAX; thấp nhất → MIN; đếm số lượng ô có số → COUNT.",
    [(r"Bảng điểm có điểm Tin của 40 học sinh ở vùng D2:D41. Viết công thức tìm điểm cao nhất và đếm số bạn đã có điểm.", [
      r"Điểm cao nhất: =MAX(D2:D41).",
      r"Đếm số ô có điểm (ô chứa số): =COUNT(D2:D41).",
      r"Vậy dùng hàm MAX và hàm COUNT trên cùng vùng D2:D41."])]),
  ]),
 U(r"Bài 9. Trình bày bảng tính", [
   r"<b>Định dạng dữ liệu</b>: phông, cỡ, kiểu chữ, màu chữ; căn lề trong ô (trái, giữa, phải; trên, giữa, dưới). Với dữ liệu số: tăng/giảm số chữ số thập phân (Increase/Decrease Decimal) — chỉ thay đổi cách hiển thị, giá trị thật trong ô không đổi.",
   r"<b>Gộp ô</b> (Merge &amp; Center) để tạo tiêu đề nằm giữa bảng; <b>kẻ đường viền</b> (Borders) và <b>tô màu nền</b> (Fill Color) giúp bảng rõ ràng, dễ đọc.",
   r"<b>Chèn, xoá hàng, cột</b>: nháy chuột phải vào tên hàng/cột → Insert hoặc Delete. Thay đổi độ rộng cột, chiều cao hàng bằng cách kéo đường biên ở tên cột/hàng (nháy đúp để vừa khít dữ liệu).",
   r"Nếu cột quá hẹp, ô chứa số hiện <b>#####</b>; chỉ cần nới rộng cột, dữ liệu không bị mất.",
  ], S(360, 135, R(20, 10, 240, 24, "s f1"), T(140, 27, "BẢNG ĐIỂM (gộp ô)", "t b"), table(20, 34, [["Họ tên", "Toán", "TB"], ["An", "8", "8,50"], ["Bình", "7", "7,25"]], [100, 70, 70]),
     R(282, 40, 60, 24, "s"), T(312, 57, "#####", "t sm"), T(312, 82, "cột hẹp", "t sm g"), T(312, 98, "→ nới rộng", "t sm g"), cap="Tiêu đề gộp ô, kẻ viền; số hiện ##### khi cột quá hẹp"),
  [(r"Chọn lệnh trình bày phù hợp", r"Xác định yêu cầu (tiêu đề giữa bảng, kẻ khung, số chữ số thập phân, thêm hàng…) rồi chọn đúng lệnh.",
    [(r"Tiêu đề «DANH SÁCH LỚP 7A» ở ô A1 cần nằm giữa bảng rộng từ cột A đến E; cột điểm trung bình cần hiện 1 chữ số thập phân. Làm thế nào?", [
      r"Chọn vùng A1:E1 → Merge &amp; Center để gộp ô, căn giữa tiêu đề.",
      r"Chọn cột điểm trung bình → Decrease (hoặc Increase) Decimal đến khi còn 1 chữ số thập phân.",
      r"Chọn toàn bộ bảng → Borders → All Borders để kẻ khung.",
      r"Vậy dùng Merge &amp; Center, Increase/Decrease Decimal và Borders."])]),
   (r"Giải thích hiện tượng #####", r"Ô số hiện ##### do cột không đủ rộng để hiển thị số; dữ liệu vẫn còn nguyên.",
    [(r"Ô C5 chứa 1250000 nhưng hiện #####. Dữ liệu có bị mất không? Khắc phục thế nào?", [
      r"Thanh công thức vẫn hiện 1250000 ⇒ dữ liệu không mất.",
      r"Nguyên nhân: cột C quá hẹp so với số có 7 chữ số.",
      r"Nháy đúp vào đường biên phải của tên cột C để tự nới rộng.",
      r"Vậy chỉ cần nới rộng cột C là số hiện lại bình thường."])]),
  ]),
 U(r"Bài 10. Hoàn thiện bảng tính", [
   r"<b>Quản lí trang tính</b>: chèn trang tính mới (nút + cạnh các thẻ tên); đổi tên (nháy đúp vào thẻ tên hoặc chuột phải → Rename); xoá (chuột phải → Delete); di chuyển, sao chép (chuột phải → Move or Copy, hoặc kéo thả thẻ tên).",
   r"Nên đặt tên trang tính gợi nhớ nội dung (Lop7A, HocKi1…) để dễ quản lí khi tệp có nhiều trang. Công thức có thể dùng dữ liệu ở trang tính khác, ví dụ =Lop7A!B2.",
   r"<b>In bảng tính</b>: File → Print. Trước khi in nên xem trước (Print Preview); chọn khổ giấy (A4), hướng giấy dọc (Portrait) hoặc ngang (Landscape — hợp với bảng có nhiều cột), căn lề (Margins), chọn vùng cần in, chọn số bản in.",
   r"Hoàn thiện bảng tính trước khi nộp hoặc in: kiểm tra dữ liệu, công thức, định dạng; đặt tên tệp rõ ràng và lưu (Ctrl+S).",
  ], S(360, 140, R(20, 14, 70, 24, "s f1", 4), T(55, 30, "Lop7A", "t sm b"), R(94, 14, 70, 24, "s", 4), T(129, 30, "Lop7B", "t sm"), R(168, 14, 70, 24, "s", 4), T(203, 30, "HocKi1", "t sm"), C(256, 26, 11, "s"), T(256, 31, "+", "t b"),
     T(180, 60, "Nháy đúp thẻ để đổi tên; nút + để chèn trang tính", "t sm g"),
     R(90, 74, 40, 54, "s f2", 2), T(110, 105, "Dọc", "t sm"), R(200, 84, 74, 44, "s f2", 2), T(237, 110, "Ngang", "t sm"), cap="Các thẻ trang tính và hai hướng giấy in"),
  [(r"Thao tác với trang tính", r"Xác định yêu cầu (chèn, đổi tên, xoá, sao chép) rồi dùng chuột phải vào thẻ tên trang tính.",
    [(r"Tệp có trang Sheet1 chứa điểm lớp 7A. Em muốn có thêm trang cho lớp 7B với cùng mẫu bảng. Làm thế nào nhanh nhất?", [
      r"Đổi tên Sheet1 thành Lop7A (nháy đúp vào thẻ tên).",
      r"Chuột phải vào thẻ Lop7A → Move or Copy → đánh dấu Create a copy → OK.",
      r"Đổi tên trang mới thành Lop7B, xoá dữ liệu cũ, giữ lại tiêu đề và công thức.",
      r"Vậy dùng lệnh sao chép trang tính để tận dụng mẫu bảng có sẵn."])]),
   (r"Chọn thiết đặt in phù hợp", r"Bảng nhiều cột → hướng ngang; luôn xem trước khi in để tránh tốn giấy.",
    [(r"Bảng điểm có 14 cột, in hướng dọc thì bị tràn sang trang thứ hai. Nên chỉnh gì?", [
      r"Bảng rộng nhiều cột ⇒ chọn hướng ngang (Landscape).",
      r"Có thể giảm lề trang hoặc chọn Fit All Columns on One Page.",
      r"Xem trước (Print Preview) đến khi vừa một trang rồi mới in.",
      r"Vậy chuyển sang hướng giấy ngang và xem trước khi in."])]),
  ]),
 ]),
CH(r"Chủ đề 4 (phần 2). Ứng dụng tin học: Phần mềm trình chiếu", [
  r"Tạo bài trình chiếu có cấu trúc phân cấp; trang tiêu đề, bố cục, mẫu thiết kế.",
  r"Chèn và định dạng hình ảnh; hiệu ứng chuyển trang, hiệu ứng động.",
  r"Thực hành tổng hợp: hoàn thiện bài trình chiếu.",
 ], [
 U(r"Bài 11. Tạo bài trình chiếu", [
   r"Bài trình chiếu (PowerPoint, Google Slides…; tệp .pptx) gồm nhiều <b>trang chiếu</b>. <b>Trang tiêu đề</b> (trang đầu) có tên bài trình bày, tên người trình bày; các trang sau là <b>trang nội dung</b>, mỗi trang có tiêu đề trang và phần nội dung.",
   r"Nội dung nên trình bày theo <b>cấu trúc phân cấp</b> bằng danh sách dấu đầu dòng: ý chính ở mức 1, ý chi tiết ở mức 2… Nhấn <b>Tab</b> để hạ một mức, <b>Shift+Tab</b> để nâng một mức. Cấu trúc phân cấp giúp người xem dễ theo dõi, thấy rõ ý nào thuộc ý nào.",
   r"<b>Bố cục</b> (Layout) quy định vị trí các khung tiêu đề, nội dung, hình ảnh; <b>mẫu thiết kế</b> (Design – Themes) có sẵn màu nền, phông chữ thống nhất cho mọi trang.",
   r"Thao tác với trang chiếu: thêm (New Slide hoặc Ctrl+M), xoá, sao chép, thay đổi thứ tự (kéo thả ở ngăn bên trái). Trình chiếu từ đầu: F5; từ trang hiện tại: Shift+F5; thoát: Esc.",
  ], S(360, 140, R(20, 14, 150, 96, "s f1", 4), T(95, 56, "Tên bài trình bày", "t b"), T(95, 78, "Người trình bày", "t sm"),
     R(190, 14, 150, 96, "s", 4), T(200, 34, "Tiêu đề trang", "t b", "start"), T(204, 56, "• Ý mức 1", "t sm", "start"), T(220, 74, "– Ý mức 2 (Tab)", "t sm", "start"), T(204, 94, "• Ý mức 1", "t sm", "start"),
     T(95, 130, "Trang tiêu đề", "t sm g"), T(265, 130, "Trang nội dung", "t sm g"), cap="Trang tiêu đề và trang nội dung có cấu trúc phân cấp"),
  [(r"Tổ chức nội dung theo cấu trúc phân cấp", r"Xác định các ý chính (mức 1), sau đó các ý con của từng ý chính (mức 2); mỗi trang chỉ nên có vài ý, viết ngắn gọn bằng cụm từ.",
    [(r"Sắp xếp các ý sau thành danh sách phân cấp cho trang «Thiết bị máy tính»: Thiết bị vào; bàn phím; chuột; Thiết bị ra; màn hình; loa.", [
      r"Ý mức 1: Thiết bị vào; Thiết bị ra.",
      r"Ý mức 2 của Thiết bị vào: bàn phím, chuột (nhấn Tab để hạ mức).",
      r"Ý mức 2 của Thiết bị ra: màn hình, loa.",
      r"Vậy trang có 2 ý mức 1, mỗi ý có 2 ý mức 2."])]),
  ]),
 U(r"Bài 12. Định dạng đối tượng trên trang chiếu", [
   r"<b>Chèn hình ảnh</b>: Insert → Pictures (ảnh từ máy) hoặc Online Pictures/Stock Images. Hình ảnh minh hoạ giúp trang chiếu sinh động, dễ hiểu; nên chọn ảnh rõ nét, đúng nội dung, ghi nguồn và tôn trọng bản quyền.",
   r"<b>Định dạng hình ảnh</b>: thay đổi kích thước (kéo nút tròn ở góc để giữ tỉ lệ), di chuyển, xoay; cắt bớt phần thừa (<b>Crop</b>); thêm khung, hiệu ứng (Picture Styles). Thứ tự lớp: <b>Bring to Front</b> (đưa lên trên), <b>Send to Back</b> (đưa xuống dưới) khi các đối tượng chồng lên nhau.",
   r"<b>Hiệu ứng chuyển trang</b> (Transitions): cách một trang chiếu xuất hiện thay cho trang trước. <b>Hiệu ứng động</b> (Animations): cách một đối tượng (chữ, hình) xuất hiện, nhấn mạnh hoặc biến mất trên trang. Có thể chỉnh thời gian (Duration) và thời điểm bắt đầu (On Click, After Previous…).",
   r"Dùng hiệu ứng <b>vừa phải</b>, thống nhất; quá nhiều hiệu ứng làm người xem phân tán, mất thời gian.",
  ], S(360, 120, two("Chuyển trang", "Transitions", "Hiệu ứng động", "Animations"), T(95, 108, "cả một trang chiếu", "t sm g"), T(265, 108, "từng đối tượng trên trang", "t sm g"), cap="Hai loại hiệu ứng trong bài trình chiếu"),
  [(r"Phân biệt hiệu ứng chuyển trang và hiệu ứng động", r"Áp dụng cho cả trang chiếu ⇒ Transitions; áp dụng cho một đối tượng trên trang ⇒ Animations.",
    [(r"Em muốn: (1) dòng chữ «Cảm ơn!» bay vào từ bên phải; (2) trang 3 hiện ra kiểu lật trang. Chọn loại hiệu ứng nào?", [
      r"(1) Dòng chữ là một đối tượng trên trang ⇒ hiệu ứng động (Animations → Fly In, hướng From Right).",
      r"(2) Cả trang 3 xuất hiện ⇒ hiệu ứng chuyển trang (Transitions → Page Curl hoặc tương tự).",
      r"Vậy (1) dùng Animations, (2) dùng Transitions."])]),
   (r"Xử lí các đối tượng chồng lên nhau", r"Chọn đối tượng cần hiện rõ → Bring to Front; đối tượng làm nền → Send to Back.",
    [(r"Chèn ảnh nền vào trang thì ảnh che mất dòng tiêu đề. Khắc phục thế nào?", [
      r"Ảnh nền đang nằm ở lớp trên cùng nên che tiêu đề.",
      r"Chọn ảnh → chuột phải → Send to Back để đưa ảnh xuống dưới cùng.",
      r"Vậy dùng lệnh Send to Back, tiêu đề sẽ hiện lên trên ảnh."])]),
  ]),
 U(r"Bài 13. Thực hành tổng hợp: Hoàn thiện bài trình chiếu", [
   r"Quy trình tạo bài trình chiếu: (1) xác định chủ đề, người xem, mục đích; (2) lập dàn ý (có thể dùng sơ đồ tư duy); (3) soạn từng trang chiếu theo dàn ý; (4) chèn hình ảnh, bảng, hiệu ứng; (5) trình chiếu thử, sửa lỗi rồi lưu.",
   r"Nguyên tắc trình bày: mỗi trang một ý chính, chữ ngắn gọn (cụm từ, không chép cả đoạn văn); cỡ chữ đủ lớn (tiêu đề khoảng 32–44, nội dung từ 24 trở lên); màu chữ tương phản với nền; phông chữ thống nhất; không quá 2–3 phông.",
   r"Khi thuyết trình: nói rõ ràng, nhìn người nghe, không đọc nguyên văn trang chiếu; trang chiếu chỉ là công cụ hỗ trợ lời nói. Sử dụng tư liệu (ảnh, video) cần ghi nguồn, tôn trọng bản quyền.",
  ], S(360, 110, boxes([("Dàn ý", "nội dung chính"), ("Soạn trang", "chữ, ảnh, bảng"), ("Trình chiếu", "kiểm tra, sửa")], y=24), cap="Các bước hoàn thiện một bài trình chiếu"),
  [(r"Nhận xét và sửa một trang chiếu", r"Đối chiếu với các nguyên tắc: lượng chữ, cỡ chữ, màu sắc, hình ảnh, hiệu ứng.",
    [(r"Một trang chiếu có 12 dòng chữ cỡ 14, chữ vàng trên nền trắng, mỗi dòng một hiệu ứng khác nhau. Hãy nêu cách sửa.", [
      r"12 dòng là quá nhiều ⇒ rút gọn thành 3–5 ý ngắn, có thể tách thành 2 trang.",
      r"Cỡ 14 quá nhỏ ⇒ tăng lên từ 24 trở lên.",
      r"Chữ vàng trên nền trắng khó đọc ⇒ đổi sang chữ màu tối (xanh đậm, đen).",
      r"Mỗi dòng một hiệu ứng gây rối ⇒ dùng một kiểu hiệu ứng thống nhất hoặc bỏ bớt.",
      r"Vậy cần giảm chữ, tăng cỡ chữ, chọn màu tương phản và dùng hiệu ứng vừa phải."])]),
  ]),
 ]),
CH(r"Chủ đề 5. Giải quyết vấn đề với sự trợ giúp của máy tính", [
  r"Thuật toán tìm kiếm tuần tự và tìm kiếm nhị phân.",
  r"Thuật toán sắp xếp nổi bọt, sắp xếp chọn; ý tưởng chia bài toán lớn thành bài toán nhỏ.",
 ], [
 U(r"Bài 14. Thuật toán tìm kiếm tuần tự", [
   r"Bài toán tìm kiếm: cho một dãy (danh sách) và một giá trị cần tìm; xác định giá trị đó có trong dãy không, nếu có thì ở vị trí nào.",
   r"<b>Tìm kiếm tuần tự</b>: lần lượt so sánh giá trị cần tìm với từng phần tử, <b>từ đầu đến cuối dãy</b>. Nếu bằng thì thông báo tìm thấy (và vị trí), dừng lại; nếu đã xét hết dãy mà không có thì thông báo không tìm thấy.",
   r"Thuật toán dùng cấu trúc <b>lặp</b> (duyệt từng phần tử) kết hợp <b>rẽ nhánh</b> (nếu bằng thì dừng). Áp dụng được cho mọi dãy, <b>không cần sắp xếp</b>. Với dãy $n$ phần tử, số lần so sánh nhiều nhất là $n$.",
  ], S(360, 120, cells(28, 22, [5, 9, 2, 7, 4, 8, 1, 6], w=38, hi=(3,)), *[T(28 + 19 + i * 38, 70, s, "t sm a" if i == 3 else "t sm") for i, s in enumerate(["≠", "≠", "≠", "="])], T(180, 100, "Tìm 7: so sánh 4 lần, thấy ở vị trí 4", "t sm"), cap="Tìm kiếm tuần tự: so sánh lần lượt từ đầu dãy"),
  [(r"Thực hiện thuật toán tìm kiếm tuần tự", r"Lập bảng: mỗi bước ghi phần tử đang xét và kết quả so sánh; dừng khi bằng hoặc hết dãy.",
    [(r"Dãy số: 5, 9, 2, 7, 4, 8, 1, 6. Tìm số 7 và số 3. Mỗi trường hợp cần bao nhiêu lần so sánh?", [
      r"#Tìm số 7",
      r"Lần 1: 5 ≠ 7; lần 2: 9 ≠ 7; lần 3: 2 ≠ 7; lần 4: 7 = 7 ⇒ tìm thấy ở vị trí 4, dừng.",
      r"#Tìm số 3",
      r"So sánh 3 lần lượt với cả 8 phần tử, không có phần tử nào bằng 3.",
      r"Vậy tìm 7 mất 4 lần so sánh (vị trí 4); tìm 3 mất 8 lần và kết luận không có trong dãy."])]),
   (r"Mô tả thuật toán bằng các bước", r"Nêu đầu vào, đầu ra; viết các bước có vòng lặp duyệt dãy và điều kiện dừng.",
    [(r"Mô tả thuật toán tìm tên «Hà» trong danh sách lớp gồm $n$ bạn.", [
      r"Đầu vào: danh sách $n$ tên và tên cần tìm «Hà». Đầu ra: vị trí của «Hà» hoặc thông báo không có.",
      r"Bước 1: xét tên thứ nhất.",
      r"Bước 2: nếu tên đang xét là «Hà» thì thông báo vị trí, kết thúc.",
      r"Bước 3: nếu chưa hết danh sách thì xét tên tiếp theo, quay lại bước 2; nếu hết thì thông báo không có «Hà», kết thúc.",
      r"Vậy thuật toán lặp lại việc so sánh từng tên cho đến khi tìm thấy hoặc hết danh sách."])]),
  ]),
 U(r"Bài 15. Thuật toán tìm kiếm nhị phân", [
   r"<b>Tìm kiếm nhị phân</b> chỉ áp dụng cho dãy <b>đã được sắp xếp</b> (tăng dần hoặc giảm dần).",
   r"Ý tưởng (dãy tăng dần): so sánh giá trị cần tìm với <b>phần tử ở giữa</b> vùng tìm kiếm. Nếu bằng ⇒ tìm thấy, dừng. Nếu nhỏ hơn ⇒ chỉ cần tìm ở <b>nửa trước</b>; nếu lớn hơn ⇒ tìm ở <b>nửa sau</b>. Lặp lại với vùng mới cho đến khi tìm thấy hoặc vùng tìm kiếm rỗng.",
   r"Vị trí giữa của vùng từ vị trí <i>đầu</i> đến vị trí <i>cuối</i> có thể lấy là phần nguyên của $\dfrac{\text{đầu} + \text{cuối}}{2}$.",
   r"Mỗi lần so sánh, vùng tìm kiếm giảm khoảng một nửa nên tìm kiếm nhị phân <b>nhanh hơn nhiều</b> tìm kiếm tuần tự khi dãy dài: dãy 1000 phần tử chỉ cần tối đa khoảng 10 lần so sánh (vì $2^{10} = 1024$), trong khi tuần tự có thể cần 1000 lần.",
  ], S(360, 130, T(12, 42, "L1", "t sm b", "start"), cells(40, 22, [3, 7, 12, 18, 25, 31, 40, 46], w=38, hi=(3,)), T(12, 92, "L2", "t sm b", "start"), cells(40, 72, [3, 7, 12, 18, 25, 31, 40, 46], w=38, hi=(5,), dim=(0, 1, 2, 3), idx=False), T(190, 120, "Tìm 31: 31 &gt; 18 → bỏ nửa trước; lần 2 thấy 31", "t sm a"), cap="Tìm kiếm nhị phân: mỗi lần loại bỏ một nửa dãy"),
  [(r"Thực hiện thuật toán tìm kiếm nhị phân", r"Ghi vùng tìm kiếm [đầu, cuối], tính vị trí giữa, so sánh rồi thu hẹp vùng; dừng khi bằng hoặc vùng rỗng.",
    [(r"Dãy tăng dần: 3, 7, 12, 18, 25, 31, 40, 46 (vị trí 1 đến 8). Tìm số 31 và số 10.", [
      r"#Tìm số 31",
      r"Lần 1: vùng [1, 8], giữa là vị trí 4 (số 18); 31 &gt; 18 ⇒ vùng mới [5, 8].",
      r"Lần 2: giữa là vị trí 6 (số 31) ⇒ tìm thấy.",
      r"#Tìm số 10",
      r"Lần 1: giữa vị trí 4 (18); 10 &lt; 18 ⇒ vùng [1, 3]. Lần 2: giữa vị trí 2 (7); 10 &gt; 7 ⇒ vùng [3, 3].",
      r"Lần 3: giữa vị trí 3 (12); 10 ≠ 12 ⇒ vùng rỗng, dừng.",
      r"Vậy số 31 ở vị trí 6 (2 lần so sánh); số 10 không có trong dãy (3 lần so sánh)."])]),
   (r"So sánh hai thuật toán tìm kiếm", r"Tuần tự: dùng cho mọi dãy, tối đa $n$ lần. Nhị phân: cần dãy đã sắp xếp, mỗi lần giảm một nửa nên ít lần so sánh hơn.",
    [(r"Danh sách 64 học sinh đã xếp theo thứ tự chữ cái. Tìm một tên bằng tìm kiếm nhị phân cần tối đa khoảng bao nhiêu lần so sánh? Tuần tự thì sao?", [
      r"Nhị phân: vùng tìm kiếm 64 → 32 → 16 → 8 → 4 → 2 → 1, tối đa khoảng 7 lần so sánh.",
      r"Tuần tự: có thể phải so sánh với cả 64 tên.",
      r"Vậy với danh sách đã sắp xếp, tìm kiếm nhị phân nhanh hơn nhiều (khoảng 7 lần so với 64 lần)."])]),
  ]),
 U(r"Bài 16. Thuật toán sắp xếp", [
   r"Sắp xếp là đưa các phần tử của dãy về đúng thứ tự (tăng dần hoặc giảm dần). Dãy đã sắp xếp giúp tìm kiếm nhanh hơn (ví dụ dùng tìm kiếm nhị phân).",
   r"<b>Sắp xếp nổi bọt</b> (tăng dần): duyệt dãy, so sánh <b>hai phần tử liền kề</b>, nếu phần tử trước lớn hơn phần tử sau thì <b>đổi chỗ</b>. Sau mỗi lượt duyệt, phần tử lớn nhất còn lại «nổi» về cuối. Lặp lại các lượt cho đến khi một lượt không còn đổi chỗ nào.",
   r"<b>Sắp xếp chọn</b> (tăng dần): ở lượt thứ $i$, <b>chọn phần tử nhỏ nhất</b> trong phần dãy từ vị trí $i$ đến cuối rồi đổi chỗ nó với phần tử ở vị trí $i$. Dãy $n$ phần tử cần $n - 1$ lượt.",
   r"Cả hai thuật toán đều dùng ý tưởng <b>chia bài toán thành các bài toán nhỏ hơn</b>: mỗi lượt chỉ giải quyết việc đặt đúng một phần tử, lặp lại nhiều lượt sẽ giải quyết xong bài toán lớn.",
  ], S(360, 140, table(30, 10, [["Bước", "a1", "a2", "a3", "a4"], ["Ban đầu", "5", "3", "8", "1"], ["Sau lượt 1", "3", "5", "1", "8"], ["Sau lượt 2", "3", "1", "5", "8"], ["Sau lượt 3", "1", "3", "5", "8"]], [100, 50, 50, 50, 50]), cap="Sắp xếp nổi bọt dãy 5, 3, 8, 1 theo thứ tự tăng dần"),
  [(r"Thực hiện sắp xếp nổi bọt", r"Trong mỗi lượt, đi từ đầu đến cuối, so sánh từng cặp liền kề và đổi chỗ nếu sai thứ tự; ghi lại dãy sau mỗi lượt.",
    [(r"Sắp xếp tăng dần dãy 5, 3, 8, 1 bằng thuật toán nổi bọt.", [
      r"Lượt 1: (5, 3) đổi ⇒ 3, 5, 8, 1; (5, 8) giữ; (8, 1) đổi ⇒ 3, 5, 1, 8.",
      r"Lượt 2: (3, 5) giữ; (5, 1) đổi ⇒ 3, 1, 5, 8; (5, 8) giữ.",
      r"Lượt 3: (3, 1) đổi ⇒ 1, 3, 5, 8; các cặp còn lại đúng thứ tự.",
      r"Lượt 4: không còn cặp nào phải đổi chỗ ⇒ dừng.",
      r"Vậy dãy sau khi sắp xếp là 1, 3, 5, 8."])]),
   (r"Thực hiện sắp xếp chọn", r"Lượt $i$: tìm phần tử nhỏ nhất từ vị trí $i$ đến cuối, đổi chỗ với phần tử ở vị trí $i$.",
    [(r"Sắp xếp tăng dần dãy 5, 3, 8, 1 bằng thuật toán sắp xếp chọn.", [
      r"Lượt 1: nhỏ nhất trong cả dãy là 1, đổi chỗ với 5 ⇒ 1, 3, 8, 5.",
      r"Lượt 2: nhỏ nhất từ vị trí 2 là 3, đã đúng chỗ ⇒ 1, 3, 8, 5.",
      r"Lượt 3: nhỏ nhất từ vị trí 3 là 5, đổi chỗ với 8 ⇒ 1, 3, 5, 8.",
      r"Vậy sau $4 - 1 = 3$ lượt, dãy được sắp xếp thành 1, 3, 5, 8."])]),
  ]),
 ]),
]

G = {"7": G7}
