# Sổ tay Tin học 12 (Kết nối tri thức với cuộc sống, GDPT 2018 – phần chung và định hướng Khoa học máy tính). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
# Mã HTML/CSS/Python viết giữa hai dấu `...` trong chuỗi; cuối tệp tự đổi thành <code> đã thoát kí tự (&lt;p&gt;).
from ku_common import *
import re as _re, textwrap as _tw
SUBJ = "Tin học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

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

def tbl(x0, y0, rows, cw, rh=24, head=True):
    """Bảng có thoát kí tự &lt; &gt; trong ô."""
    return table(x0, y0, [[_esc(c) for c in r] for r in rows], cw, rh, head)

def dev(x, y, name, sub="", w=70, h=34, c="s f1"):
    """Một thiết bị (hộp) có tên ở giữa."""
    out = R(x - w / 2, y - h / 2, w, h, c, 6) + T(x, y + (0 if sub else 4), name, "t b" if not sub else "t sm b")
    if sub: out += T(x, y + 12, sub, "t sm")
    return out

def pc(x, y, name=""):
    """Máy tính nhỏ: màn hình + chân đế + nhãn bên dưới."""
    out = R(x - 14, y - 12, 28, 18, "s f2", 2) + L(x, y + 6, x, y + 11, "s") + L(x - 8, y + 11, x + 8, y + 11, "s")
    if name: out += T(x, y + 25, name, "t sm")
    return out

G12 = [
# ======================================================================
CH(r"Chủ đề 1. Máy tính và xã hội tri thức – Trí tuệ nhân tạo", [
  r"Khái niệm trí tuệ nhân tạo (AI), các khả năng đặc trưng: học, suy luận, nhận thức, hiểu ngôn ngữ, giải quyết vấn đề.",
  r"AI hẹp (AI yếu) và AI tổng quát (AI mạnh); một số mốc phát triển của AI.",
  r"Các lĩnh vực và ứng dụng của AI trong khoa học, đời sống; nguy cơ và cảnh báo khi sử dụng AI.",
 ], [
 U(r"Bài 1. Làm quen với trí tuệ nhân tạo", [
   r"<b>Trí tuệ nhân tạo</b> (Artificial Intelligence – AI) là khả năng của máy tính (hệ thống máy) thực hiện được những công việc vốn đòi hỏi trí tuệ con người: học từ kinh nghiệm, suy luận, nhận thức môi trường (nhìn, nghe), hiểu và sinh ngôn ngữ, giải quyết vấn đề, ra quyết định. AI cũng là tên một lĩnh vực của khoa học máy tính nghiên cứu cách tạo ra các hệ thống như vậy.",
   r"Các <b>khả năng đặc trưng</b> của hệ thống AI: <b>học</b> (tự cải thiện từ dữ liệu, ví dụ lọc thư rác ngày càng chính xác); <b>suy luận</b> (rút ra kết luận từ tri thức đã có, ví dụ hệ chuyên gia chẩn đoán bệnh); <b>nhận thức</b> (nhận dạng khuôn mặt, giọng nói, biển báo); <b>hiểu ngôn ngữ</b> (dịch máy, trợ lí ảo, chatbot); <b>giải quyết vấn đề</b> (tìm đường đi, chơi cờ, lập kế hoạch).",
   r"<b>AI hẹp</b> (AI yếu) chỉ giỏi một nhiệm vụ cụ thể: nhận dạng ảnh, dịch văn bản, chơi cờ vây… Hầu hết AI hiện nay là AI hẹp. <b>AI tổng quát</b> (AI mạnh) là hệ thống có thể học và làm tốt mọi nhiệm vụ trí tuệ như con người – hiện vẫn là mục tiêu nghiên cứu, chưa đạt được.",
   r"Một số mốc: năm 1950, A. Turing đề xuất “phép thử Turing” để đánh giá máy có “thông minh” hay không; năm 1956, thuật ngữ “trí tuệ nhân tạo” ra đời tại hội thảo Dartmouth (Mỹ); thập niên 1970–1980 phát triển các <b>hệ chuyên gia</b> (như MYCIN chẩn đoán bệnh nhiễm khuẩn); năm 1997 máy Deep Blue thắng nhà vô địch cờ vua thế giới; năm 2016 AlphaGo thắng một kì thủ cờ vây hàng đầu; từ năm 2022 các mô hình ngôn ngữ lớn và AI tạo sinh (sinh văn bản, hình ảnh) phổ biến rộng rãi.",
   r"<b>Lưu ý hay nhầm</b>: không phải chương trình nào chạy tự động cũng là AI. Một chương trình chỉ làm đúng theo các lệnh cố định (máy tính bỏ túi, đèn hẹn giờ) không có khả năng học hay suy luận nên không được coi là AI.",
  ], S(420, 150, tree("Trí tuệ nhân tạo", [("Học", "cải thiện", "từ dữ liệu"), ("Suy luận", "rút ra", "kết luận"), ("Nhận thức", "nhìn, nghe", "nhận dạng"), ("Ngôn ngữ", "hiểu, dịch,", "trò chuyện"), ("Giải quyết", "tìm đường,", "lập kế hoạch")], W=420, w=78), cap="Các khả năng đặc trưng của một hệ thống AI"),
  [(r"Nhận biết hệ thống có ứng dụng AI", r"Kiểm tra hệ thống có thể hiện ít nhất một khả năng đặc trưng (học, suy luận, nhận thức, hiểu ngôn ngữ, giải quyết vấn đề) hay chỉ thực hiện lệnh cố định.",
    [(r"Hệ thống nào có ứng dụng AI: (a) camera nhận diện khuôn mặt mở khoá điện thoại; (b) máy giặt chạy chương trình giặt 45 phút đã cài sẵn; (c) ứng dụng gợi ý video theo sở thích người xem; (d) máy tính cầm tay giải phương trình bậc hai?", [
      r"(a) Nhận dạng khuôn mặt là khả năng <b>nhận thức</b> (thị giác máy tính) ⇒ có AI.",
      r"(b) Chạy chương trình cố định, không học, không suy luận ⇒ không phải AI.",
      r"(c) Học từ lịch sử xem để dự đoán sở thích ⇒ có AI (học máy).",
      r"(d) Áp dụng công thức nghiệm cố định ⇒ không phải AI.",
      r"Vậy (a) và (c) có ứng dụng AI; (b) và (d) không."])]),
   (r"Phân biệt AI hẹp và AI tổng quát", r"AI hẹp: giỏi một nhiệm vụ xác định. AI tổng quát: tự học và làm được mọi việc trí tuệ như con người, linh hoạt chuyển sang nhiệm vụ mới.",
    [(r"Một chương trình chơi cờ vây thắng mọi kì thủ nhưng không biết chơi cờ vua nếu không được huấn luyện lại. Đây là AI hẹp hay AI tổng quát? Giải thích.", [
      r"Chương trình chỉ giỏi đúng một nhiệm vụ (cờ vây).",
      r"Muốn làm nhiệm vụ khác phải huấn luyện lại, không tự khái quát sang nhiệm vụ mới.",
      r"Vậy đó là AI hẹp, dù trong nhiệm vụ của mình nó vượt trội con người."])]),
  ]),
 U(r"Bài 2. Trí tuệ nhân tạo trong khoa học và đời sống", [
   r"Các <b>lĩnh vực chính</b> của AI: <b>học máy</b> (máy tự rút ra quy luật từ dữ liệu); <b>xử lí ngôn ngữ tự nhiên</b> (dịch máy, chatbot, tóm tắt văn bản, nhận dạng tiếng nói); <b>thị giác máy tính</b> (nhận dạng ảnh, video, khuôn mặt, biển số); <b>robot học</b> (robot tự hành, cánh tay robot thông minh); <b>hệ chuyên gia</b> (mô phỏng tri thức chuyên gia để tư vấn, chẩn đoán).",
   r"<b>Ứng dụng</b>: y tế (đọc ảnh X-quang, CT phát hiện bệnh sớm, hỗ trợ tìm thuốc mới); giáo dục (hệ thống học tập thích ứng, chấm bài, trợ giảng ảo); giao thông (xe tự lái, điều khiển đèn tín hiệu thông minh, bản đồ dự báo ùn tắc); tài chính (phát hiện giao dịch gian lận, chấm điểm tín dụng); nông nghiệp (nhận diện sâu bệnh qua ảnh, tưới tiêu thông minh); sản xuất (kiểm tra lỗi sản phẩm, bảo trì dự đoán); khoa học (dự đoán cấu trúc protein, dự báo thời tiết).",
   r"<b>Nguy cơ và cảnh báo</b>: (1) mất việc làm ở các công việc lặp lại; (2) xâm phạm quyền riêng tư do thu thập dữ liệu cá nhân quy mô lớn; (3) <b>deepfake</b> – video, giọng nói giả mạo dùng để lừa đảo, bôi nhọ; (4) <b>thiên kiến</b> – AI học từ dữ liệu lệch nên đưa ra quyết định bất công; (5) AI có thể đưa thông tin sai nhưng trình bày rất thuyết phục; (6) khó xác định trách nhiệm khi AI gây hại; (7) lạm dụng cho mục đích xấu (vũ khí tự động, tấn công mạng).",
   r"Sử dụng AI có trách nhiệm: kiểm chứng thông tin AI đưa ra với nguồn tin cậy; không đưa dữ liệu cá nhân, bí mật lên công cụ AI; ghi rõ khi sử dụng sản phẩm do AI tạo; không dùng AI để gian lận học tập hay tạo nội dung giả mạo người khác.",
  ], S(420, 150, table(10, 8, [["Lĩnh vực AI", "Ví dụ ứng dụng"], ["Học máy", "Lọc thư rác, gợi ý sản phẩm"], ["Xử lí ngôn ngữ tự nhiên", "Dịch máy, chatbot, trợ lí ảo"], ["Thị giác máy tính", "Nhận dạng khuôn mặt, biển số xe"], ["Robot học", "Robot hút bụi, xe tự lái"], ["Hệ chuyên gia", "Tư vấn chẩn đoán bệnh"]], [160, 240]), cap="Các lĩnh vực chính của trí tuệ nhân tạo và ví dụ ứng dụng"),
  [(r"Xác định lĩnh vực AI của một ứng dụng", r"Xem dữ liệu đầu vào chính: ảnh/video → thị giác máy tính; văn bản/lời nói → xử lí ngôn ngữ tự nhiên; điều khiển chuyển động trong môi trường thật → robot học; học quy luật từ bảng dữ liệu → học máy.",
    [(r"Xác định lĩnh vực AI chủ yếu: (1) ứng dụng chụp lá cây để biết cây bị bệnh gì; (2) phụ đề tự động cho video bài giảng; (3) ngân hàng cảnh báo giao dịch thẻ bất thường.", [
      r"(1) Đầu vào là ảnh lá cây ⇒ thị giác máy tính (kết hợp học máy).",
      r"(2) Chuyển lời nói thành chữ ⇒ xử lí ngôn ngữ tự nhiên (nhận dạng tiếng nói).",
      r"(3) Học mẫu giao dịch bình thường từ dữ liệu lịch sử để phát hiện bất thường ⇒ học máy.",
      r"Vậy ba ứng dụng lần lượt thuộc thị giác máy tính, xử lí ngôn ngữ tự nhiên và học máy."])]),
   (r"Nhận diện nguy cơ và cách ứng xử với AI", r"Chỉ ra nguy cơ (giả mạo, riêng tư, sai lệch, gian lận) rồi nêu biện pháp: kiểm chứng, bảo vệ dữ liệu, báo cáo, tuân thủ pháp luật.",
    [(r"Bạn nhận được cuộc gọi video, hình ảnh và giọng nói giống hệt người thân, nhờ chuyển gấp 10 triệu đồng. Đây có thể là nguy cơ gì và nên xử lí thế nào?", [
      r"Hình ảnh, giọng nói có thể bị làm giả bằng công nghệ deepfake để lừa đảo.",
      r"Không chuyển tiền ngay; gọi lại cho người thân bằng số điện thoại quen thuộc hoặc hỏi người nhà khác để xác minh.",
      r"Nếu là lừa đảo, báo cho gia đình và cơ quan công an.",
      r"Vậy đây là nguy cơ lừa đảo bằng deepfake; cần xác minh qua kênh khác trước khi làm theo yêu cầu."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 2. Mạng máy tính và Internet", [
  r"Thiết bị mạng thông dụng: card mạng, hub, switch, router, modem, điểm truy cập không dây (access point).",
  r"Giao thức mạng; bộ giao thức TCP/IP; địa chỉ IP, tên miền và hệ thống DNS; các giao thức ứng dụng HTTP, HTTPS, SMTP, DHCP.",
  r"Thực hành kết nối và chia sẻ tài nguyên (thư mục, máy in) trong mạng cục bộ.",
 ], [
 U(r"Bài 3. Một số thiết bị mạng thông dụng", [
   r"<b>Card mạng</b> (NIC – Network Interface Card) giúp máy tính kết nối vào mạng (có dây qua cổng RJ45 hoặc không dây Wi-Fi). Mỗi card mạng có một <b>địa chỉ MAC</b> 48 bit duy nhất do nhà sản xuất gán, viết dạng 6 cặp số hệ 16, ví dụ <code>3C:52:82:1A:F0:7B</code>.",
   r"<b>Hub</b> (bộ tập trung): nhận tín hiệu ở một cổng rồi phát lại cho <b>tất cả</b> các cổng còn lại, gây lãng phí đường truyền và dễ xung đột – nay ít dùng. <b>Switch</b> (bộ chuyển mạch): ghi nhớ địa chỉ MAC của thiết bị ở từng cổng nên chỉ chuyển dữ liệu tới <b>đúng cổng</b> của máy nhận; dùng để kết nối các máy trong cùng một mạng LAN.",
   r"<b>Router</b> (bộ định tuyến): kết nối các mạng khác nhau (ví dụ LAN gia đình với Internet), dựa vào <b>địa chỉ IP</b> để chọn đường đi cho gói tin. <b>Modem</b> chuyển đổi giữa tín hiệu số của máy tính và tín hiệu trên đường truyền của nhà cung cấp dịch vụ Internet (cáp đồng, cáp quang – modem quang gọi là ONT). <b>Điểm truy cập không dây</b> (Access Point – AP) cho phép thiết bị kết nối mạng bằng sóng Wi-Fi.",
   r"Thiết bị gia đình thường là <b>router Wi-Fi</b> tích hợp nhiều chức năng: modem + router + switch (vài cổng LAN) + access point. Trong trường học, công ty, các chức năng thường tách thành thiết bị riêng để dễ mở rộng và quản lí.",
  ], S(420, 170,
       C(48, 50, 26, "s g") + T(48, 54, "Internet", "t sm b"),
       L(74, 50, 112, 50, "s"), dev(140, 50, "Modem", w=56),
       L(168, 50, 200, 50, "s"), dev(230, 50, "Router", w=60),
       L(260, 50, 290, 50, "s"), dev(325, 50, "AP", "Wi-Fi", w=56, c="s f2"),
       L(230, 67, 230, 92, "s"), dev(230, 108, "Switch", w=70, c="s f2"),
       L(200, 125, 120, 138, "s"), L(230, 125, 230, 138, "s"), L(260, 125, 340, 138, "s"),
       pc(120, 148), pc(230, 148), pc(340, 148),
       P([(365, 45), (372, 50), (365, 55)], "s a", False), P([(373, 40), (382, 50), (373, 60)], "s a", False),
       T(378, 82, "laptop,", "t sm"), T(378, 96, "điện thoại", "t sm"),
       cap="Mô hình mạng gia đình/trường học: modem – router – switch, access point"),
  [(r"Chọn thiết bị mạng phù hợp", r"Cần nối nhiều máy trong cùng mạng → switch; nối mạng nội bộ với mạng khác/Internet → router; nối với đường truyền nhà mạng → modem; cho thiết bị không dây kết nối → access point.",
    [(r"Phòng máy có 30 máy tính cần nối với nhau và truy cập Internet qua đường cáp quang của nhà mạng; giáo viên muốn dùng thêm laptop không dây. Cần những thiết bị nào?", [
      r"Nối 30 máy trong phòng thành mạng LAN ⇒ switch (ví dụ switch 48 cổng hoặc hai switch 24 cổng).",
      r"Kết nối với đường cáp quang của nhà mạng ⇒ modem quang (ONT).",
      r"Đưa mạng LAN ra Internet, chia sẻ một đường truyền ⇒ router.",
      r"Laptop kết nối không dây ⇒ access point (hoặc router có Wi-Fi).",
      r"Vậy cần switch, modem quang, router và access point (mỗi máy có card mạng)."])]),
   (r"Phân biệt hub và switch", r"Hub phát dữ liệu tới mọi cổng; switch chỉ gửi tới cổng có địa chỉ MAC đích (sau khi đã học bảng địa chỉ MAC).",
    [(r"Máy A gửi tệp cho máy C trong mạng có 5 máy A, B, C, D, E. Những máy nào nhận được tín hiệu nếu dùng hub? Nếu dùng switch đã biết vị trí C?", [
      r"Dùng hub: tín hiệu được phát lại ra mọi cổng trừ cổng vào ⇒ B, C, D, E đều nhận (chỉ C xử lí, các máy khác bỏ qua).",
      r"Dùng switch: tra bảng MAC, chỉ chuyển tới cổng của C.",
      r"Vậy với hub có 4 máy nhận tín hiệu; với switch chỉ máy C nhận, mạng ít tắc nghẽn và an toàn hơn."])]),
  ]),
 U(r"Bài 4. Giao thức mạng", [
   r"<b>Giao thức mạng</b> là tập hợp các quy tắc, quy ước về khuôn dạng, cách gửi, nhận, kiểm soát lỗi của dữ liệu để các thiết bị trao đổi được với nhau. Internet dùng <b>bộ giao thức TCP/IP</b>, trong đó hai giao thức cốt lõi là <b>IP</b> và <b>TCP</b>.",
   r"<b>IP</b> (Internet Protocol) quy định <b>địa chỉ IP</b> và cách chuyển gói tin qua các mạng. Địa chỉ <b>IPv4</b> dài 32 bit, viết thành 4 số thập phân (mỗi số từ 0 đến 255, ứng với 8 bit) cách nhau dấu chấm, ví dụ <code>192.168.1.10</code>; có khoảng $2^{32} \approx 4{,}3$ tỉ địa chỉ. <b>IPv6</b> dài 128 bit, viết thành 8 nhóm 4 chữ số hệ 16. <b>TCP</b> (Transmission Control Protocol) chia dữ liệu thành các <b>gói tin</b> có đánh số thứ tự, máy nhận gửi xác nhận, gói nào lỗi/mất thì gửi lại, cuối cùng ghép đúng thứ tự ⇒ truyền tin cậy. <b>UDP</b> gửi nhanh, không xác nhận, dùng cho gọi video, trò chơi trực tuyến.",
   r"<b>Tên miền</b> (ví dụ <code>moet.gov.vn</code>) dễ nhớ hơn địa chỉ IP. Hệ thống <b>DNS</b> (Domain Name System) chuyển tên miền thành địa chỉ IP. Các phần của tên miền đọc từ phải sang trái: <code>.vn</code> (tên miền quốc gia cấp cao nhất) → <code>.gov</code> (cấp 2) → <code>moet</code>.",
   r"Một số giao thức ứng dụng: <b>HTTP</b> (truyền trang web, cổng 80) và <b>HTTPS</b> (HTTP có mã hoá, cổng 443 – trình duyệt hiện biểu tượng ổ khoá); <b>SMTP</b> (gửi thư điện tử), <b>POP3/IMAP</b> (nhận thư); <b>FTP</b> (truyền tệp); <b>DHCP</b> (tự động cấp địa chỉ IP cho thiết bị khi vào mạng).",
  ], S(420, 130,
       boxes([("Gõ tên miền", "trình duyệt"), ("DNS", "tên → IP"), ("Router", "chuyển gói IP"), ("Máy chủ web", "trả trang HTML")], y=14, w=88, gap=16, W=420),
       T(210, 90, "Dữ liệu trang web được TCP chia thành gói tin đánh số 1, 2, 3, …", "t sm"),
       T(210, 108, "gói lỗi/mất được gửi lại; máy nhận ghép lại đúng thứ tự", "t sm g"),
       cap="Quá trình truy cập một trang web nhờ DNS, IP, TCP và HTTP"),
  [(r"Kiểm tra địa chỉ IPv4 hợp lệ", r"Địa chỉ IPv4 hợp lệ có đúng 4 số, cách nhau bằng dấu chấm, mỗi số là số nguyên từ 0 đến 255.",
    [(r"Địa chỉ nào là IPv4 hợp lệ: (a) <code>192.168.1.256</code>; (b) <code>10.0.0.1</code>; (c) <code>172.16.5</code>; (d) <code>8.8.8.8</code>?", [
      r"(a) Số cuối 256 &gt; 255 ⇒ không hợp lệ.",
      r"(b) Bốn số 10, 0, 0, 1 đều trong đoạn [0; 255] ⇒ hợp lệ.",
      r"(c) Chỉ có 3 số ⇒ không hợp lệ.",
      r"(d) Bốn số đều bằng 8 ⇒ hợp lệ.",
      r"Vậy chỉ (b) và (d) là địa chỉ IPv4 hợp lệ."])]),
   (r"Xác định giao thức được dùng", r"Gắn mỗi hoạt động với giao thức: duyệt web → HTTP/HTTPS; gửi thư → SMTP; nhận thư → POP3/IMAP; tên miền → DNS; nhận IP tự động → DHCP; truyền tin cậy → TCP.",
    [(r"Khi bật laptop, kết nối Wi-Fi rồi mở trang <code>https://vi.wikipedia.org</code>, những giao thức nào lần lượt được sử dụng?", [
      r"Kết nối Wi-Fi, laptop được router cấp địa chỉ IP ⇒ DHCP.",
      r"Đổi tên miền <code>vi.wikipedia.org</code> thành địa chỉ IP ⇒ DNS.",
      r"Tải trang web có mã hoá ⇒ HTTPS, chạy trên TCP và IP.",
      r"Vậy các giao thức là DHCP → DNS → HTTPS (trên nền TCP/IP)."])]),
  ]),
 U(r"Bài 5. Thực hành chia sẻ tài nguyên trên mạng", [
   r"Trong mạng LAN, có thể <b>chia sẻ thư mục, tệp, máy in</b> để nhiều người cùng dùng. Trên Windows: nháy phải vào thư mục → <b>Properties</b> → thẻ <b>Sharing</b> → <b>Advanced Sharing</b> → chọn <b>Share this folder</b> → <b>Permissions</b> để đặt quyền cho người dùng: <b>Read</b> (chỉ đọc), <b>Change</b> (đọc, sửa, xoá), <b>Full Control</b> (toàn quyền, kể cả đổi quyền).",
   r"Máy khác truy cập thư mục chia sẻ bằng đường dẫn mạng dạng <code>\\TenMay\TenThuMuc</code> hoặc <code>\\192.168.1.5\TenThuMuc</code> trong File Explorer (mục <b>Network</b>). Để xem địa chỉ IP của máy, gõ lệnh <code>ipconfig</code> trong cửa sổ Command Prompt; kiểm tra hai máy có thông nhau không bằng lệnh <code>ping 192.168.1.5</code>.",
   r"<b>Chia sẻ máy in</b>: ở máy nối trực tiếp với máy in, vào Settings → Printers &amp; scanners → chọn máy in → Printer properties → Sharing → Share this printer; các máy khác thêm máy in qua mạng (Add a printer).",
   r"Lưu ý an toàn: chỉ chia sẻ đúng thư mục cần thiết, cấp quyền tối thiểu (thường là Read); không chia sẻ toàn bộ ổ đĩa; tắt chia sẻ khi dùng mạng công cộng; dùng tài khoản có mật khẩu.",
  ], S(400, 140,
       pc(70, 50, "Máy GV (192.168.1.5)"), R(18, 82, 104, 24, "s f1", 4), T(70, 98, "Thư mục BaiTap", "t sm"),
       pc(330, 50, "Máy HS"), Ar(300, 46, 110, 46),
       T(205, 36, "\\\\192.168.1.5\\BaiTap", "t sm a"),
       tbl(150, 66, [["Quyền", "Được phép"], ["Read", "xem, sao chép"], ["Change", "+ sửa, xoá"], ["Full Control", "+ đổi quyền"]], [90, 110], rh=17),
       cap="Chia sẻ thư mục trong mạng LAN và các mức quyền truy cập"),
  [(r"Thiết lập quyền chia sẻ phù hợp", r"Xác định người dùng cần làm gì với dữ liệu (chỉ xem hay cần sửa) rồi cấp quyền thấp nhất đáp ứng được yêu cầu.",
    [(r"Giáo viên muốn chia sẻ thư mục <i>DeKiemTra</i> cho cả lớp xem đề nhưng không ai được sửa, xoá; đồng thời chia sẻ thư mục <i>NopBai</i> để học sinh chép bài vào. Nên đặt quyền thế nào?", [
      r"<i>DeKiemTra</i>: học sinh chỉ cần xem ⇒ quyền Read.",
      r"<i>NopBai</i>: học sinh cần ghi tệp vào ⇒ quyền Change (không cấp Full Control để học sinh không đổi được quyền).",
      r"Vậy đặt Read cho <i>DeKiemTra</i> và Change cho <i>NopBai</i>."])]),
   (r"Xử lí sự cố không truy cập được thư mục chia sẻ", r"Kiểm tra lần lượt: kết nối mạng (ping), địa chỉ IP/tên máy, thư mục đã bật chia sẻ chưa, quyền truy cập, tường lửa/chế độ mạng (Private).",
    [(r"Máy học sinh gõ <code>\\192.168.1.5\BaiTap</code> nhưng báo không tìm thấy. Lệnh <code>ping 192.168.1.5</code> báo “Request timed out”. Nguyên nhân có thể là gì?", [
      r"Ping không nhận được phản hồi ⇒ hai máy chưa thông nhau ở mức mạng, chưa liên quan tới quyền thư mục.",
      r"Kiểm tra cáp mạng/Wi-Fi, hai máy có cùng mạng không (dùng <code>ipconfig</code> xem địa chỉ), địa chỉ máy giáo viên có đúng 192.168.1.5 không, tường lửa có chặn ping không.",
      r"Vậy cần xử lí kết nối mạng trước, sau khi ping thành công mới kiểm tra chia sẻ và quyền."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 3. Đạo đức, pháp luật và văn hoá trong môi trường số", [
  r"Giao tiếp, ứng xử có văn hoá trên không gian mạng; Bộ quy tắc ứng xử trên mạng xã hội.",
  r"Nhận diện và phòng tránh tin giả, bắt nạt trực tuyến, lừa đảo; trách nhiệm pháp lí khi sử dụng mạng.",
 ], [
 U(r"Bài 6. Giao tiếp và ứng xử trong không gian mạng", [
   r"<b>Không gian mạng</b> là môi trường kết nối của mạng Internet, mạng viễn thông, hệ thống thông tin nơi con người giao tiếp, trao đổi thông tin. Giao tiếp trên mạng có đặc điểm: nhanh, lan truyền rộng, khó xoá dấu vết, có thể ẩn danh, thiếu ngữ điệu và nét mặt nên dễ hiểu lầm.",
   r"Ứng xử có văn hoá trên mạng: tôn trọng người khác, dùng ngôn ngữ lịch sự; kiểm chứng thông tin trước khi chia sẻ; không đăng tải nội dung sai sự thật, xúc phạm, kích động bạo lực; tôn trọng quyền riêng tư và bản quyền; không chia sẻ thông tin cá nhân của người khác khi chưa được đồng ý. Việt Nam ban hành <b>Bộ quy tắc ứng xử trên mạng xã hội</b> (Quyết định số 874/QĐ-BTTTT năm 2021) với các nguyên tắc: tôn trọng pháp luật, lành mạnh, an toàn, trách nhiệm.",
   r"Hành vi tiêu cực thường gặp: <b>tin giả</b> (thông tin sai được lan truyền), <b>bắt nạt trực tuyến</b> (chế giễu, đe doạ, tung ảnh xấu), <b>lừa đảo trực tuyến</b> (giả danh, đường link giả, trúng thưởng), <b>xâm phạm quyền riêng tư</b>. <b>Luật An ninh mạng</b> (2018) nghiêm cấm việc đăng tải thông tin sai sự thật, xúc phạm danh dự người khác, lừa đảo trên mạng; người vi phạm có thể bị xử phạt hành chính hoặc truy cứu trách nhiệm hình sự.",
   r"Cách nhận diện tin giả: xem nguồn tin (trang chính thống hay không rõ nguồn), tác giả, thời gian; đối chiếu với nhiều nguồn tin cậy; cảnh giác với tiêu đề giật gân, ảnh bị cắt ghép; tìm ngược hình ảnh. Khi bị bắt nạt trên mạng: không đáp trả, lưu bằng chứng (chụp màn hình), chặn và báo cáo tài khoản, chia sẻ với người lớn tin cậy.",
  ], S(420, 120, boxes([("Nguồn tin", "chính thống?"), ("Tác giả", "thời gian"), ("Đối chiếu", "nhiều nguồn"), ("Quyết định", "chia sẻ/không")], y=20, w=88, gap=16, W=420),
       T(210, 100, "Kiểm chứng trước – chia sẻ sau: “Không chắc chắn thì không chia sẻ”", "t sm a"), cap="Các bước kiểm chứng thông tin trước khi chia sẻ"),
  [(r"Xử lí tình huống ứng xử trên mạng", r"Nhận diện hành vi (tin giả, bắt nạt, lừa đảo, xâm phạm riêng tư) → không hưởng ứng, không lan truyền → lưu bằng chứng → chặn, báo cáo, nhờ người lớn/cơ quan chức năng hỗ trợ.",
    [(r"Một tài khoản lạ đăng ảnh chế giễu một bạn cùng lớp, nhiều người vào bình luận, chia sẻ. Em nên làm gì?", [
      r"Đây là hành vi bắt nạt trực tuyến, xâm phạm danh dự của bạn.",
      r"Không bình luận, không thả cảm xúc hay chia sẻ bài viết để tránh lan rộng.",
      r"Chụp màn hình làm bằng chứng, báo cáo bài viết với mạng xã hội; động viên bạn và báo cho giáo viên chủ nhiệm, gia đình.",
      r"Vậy em không tham gia lan truyền, lưu bằng chứng, báo cáo và nhờ người lớn hỗ trợ bạn."])]),
   (r"Nhận diện tin giả, lừa đảo", r"Kiểm tra nguồn, đường link (tên miền có giống tên miền thật không), lời hứa hẹn bất thường (trúng thưởng, việc nhẹ lương cao), yêu cầu cung cấp mật khẩu/mã OTP hay chuyển tiền.",
    [(r"Tin nhắn: “Chúc mừng bạn trúng iPhone! Nhấn vào <code>http://vietcombank-qua-tang.xyz</code> và nhập mã OTP để nhận quà”. Đây là tin thật hay lừa đảo? Vì sao?", [
      r"Tên miền lạ <code>.xyz</code>, không phải tên miền chính thức của ngân hàng.",
      r"Hứa hẹn quà lớn bất ngờ và đòi mã OTP – ngân hàng không bao giờ yêu cầu khách cung cấp OTP.",
      r"Vậy đây là tin nhắn lừa đảo; không nhấn link, không cung cấp OTP, nên báo cho ngân hàng và chặn số gửi."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 4 (phần 1). Giải quyết vấn đề với sự trợ giúp của máy tính – Tạo trang web với HTML", [
  r"HTML là ngôn ngữ đánh dấu siêu văn bản; phần tử, thẻ, thuộc tính; cấu trúc tệp HTML.",
  r"Định dạng văn bản: tiêu đề, đoạn văn, chữ đậm, nghiêng, xuống dòng; danh sách có thứ tự, không thứ tự; bảng.",
  r"Siêu liên kết; chèn ảnh, âm thanh, video, khung nội tuyến; biểu mẫu nhập dữ liệu.",
 ], [
 U(r"Bài 7. HTML và cấu trúc trang web", [
   r"<b>HTML</b> (HyperText Markup Language – ngôn ngữ đánh dấu siêu văn bản) dùng để mô tả nội dung và cấu trúc trang web. HTML <b>không phải ngôn ngữ lập trình</b>: nó không có biến, vòng lặp, rẽ nhánh mà chỉ “đánh dấu” các thành phần cho trình duyệt hiển thị. Tệp HTML là tệp văn bản có phần mở rộng <code>.html</code> (hoặc <code>.htm</code>), soạn bằng trình soạn thảo bất kì (Notepad, Sublime Text, VS Code) và mở bằng trình duyệt.",
   r"<b>Phần tử HTML</b> thường gồm <b>thẻ mở</b>, nội dung và <b>thẻ đóng</b>: `<p>Xin chào</p>`. Thẻ đóng có thêm dấu gạch chéo. Một số <b>phần tử rỗng</b> không có nội dung và không có thẻ đóng: `<br>` (xuống dòng), `<hr>` (đường kẻ ngang), `<img>`. Thẻ mở có thể chứa <b>thuộc tính</b> dạng `tên='giá trị'`, ví dụ `<a href='https://moet.gov.vn'>`. Các phần tử có thể lồng nhau nhưng phải đóng đúng thứ tự: mở sau thì đóng trước.",
   r"Cấu trúc cơ bản của tệp HTML: dòng `<!DOCTYPE html>` khai báo HTML5; phần tử gốc `<html>` chứa hai phần: `<head>` (thông tin về trang: `<title>` tiêu đề hiện trên thẻ trình duyệt, `<meta charset='utf-8'>` để hiển thị đúng tiếng Việt, liên kết CSS) và `<body>` (toàn bộ nội dung hiển thị trên trang).",
   r"Lưu ý: tên thẻ không phân biệt chữ hoa, chữ thường nhưng nên viết chữ thường; trình duyệt bỏ qua các dấu cách, xuống dòng thừa trong mã (nhiều dấu cách liền nhau chỉ hiện một dấu cách); chú thích viết trong `<!-- ... -->` không hiển thị.",
  ], S(380, 190, codefig(["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <title>Trang của lớp 12A</title>", "  </head>", "  <body>", "    <h1>Lớp 12A</h1>", "    <p>Chào mừng các bạn!</p>", "  </body>"], x=24, y=22, dy=17, W=300),
       T(372, 63, "phần đầu", "t sm a", "end"), T(372, 148, "phần thân", "t sm a", "end"),
       cap="Cấu trúc cơ bản của một tệp HTML (thiếu dòng cuối &lt;/html&gt;)"),
  [(r"Xác định cấu trúc và lỗi của mã HTML", r"Kiểm tra: có đủ `<html>`, `<head>`, `<body>`; mỗi thẻ mở có thẻ đóng tương ứng (trừ phần tử rỗng); các thẻ lồng nhau đóng đúng thứ tự.",
    [(r"Tìm lỗi trong đoạn mã: `<p>Môn <b>Tin học</p></b>`", [
      r"Phần tử `<b>` được mở sau `<p>` (nằm bên trong `<p>`) nên phải đóng trước.",
      r"Mã viết sai thứ tự đóng: `</p>` đứng trước `</b>`.",
      r"Sửa lại: `<p>Môn <b>Tin học</b></p>`.",
      r"Vậy lỗi là đóng thẻ sai thứ tự; mở sau thì phải đóng trước."])]),
   (r"Phân biệt phần head và body", r"Thông tin cho trình duyệt/máy tìm kiếm (tiêu đề tab, bảng mã, liên kết CSS) đặt trong `<head>`; mọi nội dung người xem nhìn thấy trên trang đặt trong `<body>`.",
    [(r"Phần tử `<title>Câu lạc bộ Tin học</title>` nên đặt ở đâu và hiển thị ở vị trí nào?", [
      r"`<title>` là thông tin về trang, thuộc phần `<head>`.",
      r"Nội dung tiêu đề hiện trên thanh tiêu đề/thẻ (tab) của trình duyệt và trong kết quả tìm kiếm, không hiện trong vùng nội dung trang.",
      r"Vậy đặt `<title>` trong `<head>`; chữ “Câu lạc bộ Tin học” hiện trên tab trình duyệt."])]),
  ]),
 U(r"Bài 8. Định dạng văn bản", [
   r"<b>Tiêu đề mục</b>: sáu mức từ `<h1>` (lớn, quan trọng nhất) đến `<h6>` (nhỏ nhất). Mỗi trang nên có một `<h1>`. <b>Đoạn văn</b>: `<p>...</p>`, các đoạn tự cách nhau một khoảng. <b>Xuống dòng</b> trong đoạn: `<br>`. <b>Đường kẻ ngang</b>: `<hr>`.",
   r"Định dạng kí tự: `<b>` hoặc `<strong>` – chữ đậm (`<strong>` còn mang nghĩa “quan trọng”); `<i>` hoặc `<em>` – chữ nghiêng (`<em>` mang nghĩa nhấn mạnh); `<u>` – gạch chân; `<mark>` – tô nền nổi bật; `<sub>` – chỉ số dưới ($\mathrm{H_2O}$ viết `H<sub>2</sub>O`); `<sup>` – chỉ số trên ($x^2$ viết `x<sup>2</sup>`); `<del>` – gạch ngang.",
   r"`<pre>` giữ nguyên dấu cách, xuống dòng như khi gõ (dùng hiển thị thơ, mã nguồn). `<blockquote>` trích dẫn một khối văn bản (thường thụt lề). Kí tự đặc biệt dùng <b>thực thể</b>: `&lt;` cho dấu nhỏ hơn, `&gt;` cho dấu lớn hơn, `&amp;` cho dấu và, `&nbsp;` cho dấu cách không ngắt.",
  ], S(400, 150, tbl(10, 8, [["Mã HTML", "Hiển thị"], ["<h1>Tiêu đề</h1>", "tiêu đề mức 1 (to, đậm)"], ["<b>đậm</b>, <i>nghiêng</i>", "chữ đậm, chữ nghiêng"], ["x<sup>2</sup>", "x mũ 2 (số 2 nhỏ, ở trên)"], ["H<sub>2</sub>O", "H₂O (số 2 nhỏ, ở dưới)"], ["Dòng 1<br>Dòng 2", "xuống dòng trong đoạn"]], [190, 190]), cap="Một số thẻ định dạng văn bản và kết quả hiển thị"),
  [(r"Viết mã HTML định dạng văn bản", r"Xác định từng thành phần (tiêu đề, đoạn, chữ đậm/nghiêng, chỉ số) rồi bọc nội dung bằng thẻ tương ứng.",
    [(r"Viết mã HTML hiển thị tiêu đề mức 2 “Hoá học” và đoạn văn: “Công thức của axit sunfuric là $\mathrm{H_2SO_4}$” trong đó chữ “axit sunfuric” in đậm.", [
      r"Tiêu đề mức 2: `<h2>Hoá học</h2>`.",
      r"Đoạn văn dùng `<p>`, chữ đậm dùng `<b>`, chỉ số dưới dùng `<sub>`.",
      r"""Mã: `<h2>Hoá học</h2>
<p>Công thức của <b>axit sunfuric</b> là H<sub>2</sub>SO<sub>4</sub></p>`""",
      r"Vậy dùng các thẻ `<h2>`, `<p>`, `<b>`, `<sub>` như trên."])]),
   (r"Dự đoán kết quả hiển thị", r"Nhớ: trình duyệt gộp nhiều dấu cách/xuống dòng trong mã thành một dấu cách; chỉ `<br>`, `<p>` hoặc `<pre>` mới tạo xuống dòng.",
    [(r"""Đoạn mã sau hiển thị trên mấy dòng? `<p>Học
tập     tốt</p>`""", [
      r"Dấu xuống dòng và nhiều dấu cách trong mã bị trình duyệt coi là một dấu cách.",
      r"Không có `<br>` nên nội dung nằm trên cùng một dòng: “Học tập tốt”.",
      r"Vậy đoạn văn hiển thị trên một dòng; muốn xuống dòng phải dùng `<br>` (hoặc `<pre>`)."])]),
  ]),
 U(r"Bài 9. Tạo danh sách, bảng", [
   r"<b>Danh sách không thứ tự</b> `<ul>` (đầu dòng là dấu chấm tròn) và <b>danh sách có thứ tự</b> `<ol>` (đánh số 1, 2, 3…); mỗi mục là một phần tử `<li>`. Thuộc tính của `<ol>`: `type` (`1`, `A`, `a`, `I`, `i`) chọn kiểu số, `start` chọn số bắt đầu, ví dụ `<ol type='A' start='3'>` đánh C, D, E… <b>Danh sách mô tả</b> `<dl>` gồm cặp thuật ngữ `<dt>` và mô tả `<dd>`. Các danh sách có thể lồng nhau.",
   r"<b>Bảng</b>: `<table>` chứa các hàng `<tr>`; mỗi hàng chứa các ô `<td>` (ô dữ liệu) hoặc `<th>` (ô tiêu đề, mặc định in đậm, căn giữa). `<caption>` đặt tên bảng. Gộp ô: thuộc tính `colspan='n'` gộp n cột trên cùng hàng, `rowspan='n'` gộp n hàng trên cùng cột.",
   r"Bảng mặc định không có đường viền; có thể dùng thuộc tính `border='1'` hoặc tốt hơn là định dạng bằng CSS. Khi gộp ô, các hàng/cột bị chiếm chỗ phải bớt đi số ô tương ứng để bảng không bị lệch.",
  ], S(400, 170, codefig(["<table border=\"1\">", "  <tr><th>Họ tên</th><th>Điểm</th></tr>", "  <tr><td>An</td><td>9</td></tr>", "  <tr><td>Bình</td><td>8</td></tr>", "</table>"], x=20, y=24, dy=18, W=270),
       tbl(290, 12, [["Họ tên", "Điểm"], ["An", "9"], ["Bình", "8"]], [60, 44], rh=22),
       Ar(262, 50, 286, 40),
       codefig(["<ol type=\"A\">", "  <li>Toán</li> <li>Văn</li>", "</ol>"], x=20, y=128, dy=16, W=270),
       T(300, 128, "A. Toán", "t sm", "start"), T(300, 146, "B. Văn", "t sm", "start"),
       cap="Mã HTML tạo bảng, danh sách có thứ tự và kết quả hiển thị"),
  [(r"Viết mã danh sách", r"Chọn `<ul>` (không cần thứ tự) hay `<ol>` (có thứ tự, chọn `type`, `start`); mỗi mục bọc trong `<li>`.",
    [(r"Viết mã HTML hiển thị danh sách các bước nấu cơm đánh số i, ii, iii: Vo gạo; Đong nước; Bật nồi.", [
      r"Danh sách có thứ tự, kiểu số La Mã thường ⇒ `<ol type='i'>`.",
      r"""Mã: `<ol type='i'>
  <li>Vo gạo</li>
  <li>Đong nước</li>
  <li>Bật nồi</li>
</ol>`""",
      r"Vậy dùng `<ol type='i'>` với ba phần tử `<li>`."])]),
   (r"Tạo bảng có gộp ô", r"Vẽ phác bảng trên giấy, xác định ô nào gộp bao nhiêu cột (`colspan`) hay hàng (`rowspan`); hàng chứa ô gộp ít ô hơn tương ứng.",
    [(r"Viết mã bảng 2 hàng: hàng 1 là ô tiêu đề “Điểm học kì” trải rộng 2 cột; hàng 2 gồm hai ô “HK1”, “HK2”.", [
      r"Hàng 1 chỉ có một ô `<th>` chiếm 2 cột ⇒ `colspan='2'`.",
      r"""Mã: `<table border='1'>
  <tr><th colspan='2'>Điểm học kì</th></tr>
  <tr><td>HK1</td><td>HK2</td></tr>
</table>`""",
      r"Vậy dùng thuộc tính `colspan='2'` cho ô tiêu đề ở hàng 1."])]),
  ]),
 U(r"Bài 10. Tạo liên kết", [
   r"<b>Siêu liên kết</b> tạo bằng phần tử `<a>` với thuộc tính `href` chỉ địa chỉ đích: `<a href='https://vi.wikipedia.org'>Wikipedia</a>`. Nội dung giữa thẻ mở và đóng (chữ hoặc ảnh) là phần người dùng nháy chuột. Thuộc tính `target='_blank'` mở liên kết trong thẻ (tab) mới.",
   r"<b>Đường dẫn tuyệt đối</b>: địa chỉ đầy đủ có giao thức và tên miền, dùng khi liên kết tới trang web khác. <b>Đường dẫn tương đối</b>: tính từ vị trí tệp HTML hiện tại, dùng cho các trang trong cùng website: `gioithieu.html` (cùng thư mục), `baihoc/bai1.html` (thư mục con), `../index.html` (thư mục cha).",
   r"Liên kết tới một vị trí trong trang: đặt `id` cho phần tử đích, ví dụ `<h2 id='lienhe'>Liên hệ</h2>`, rồi tạo liên kết `<a href='#lienhe'>`. Liên kết gửi thư: `<a href='mailto:clbtin@truong.edu.vn'>`. Liên kết tải tệp: `href` trỏ tới tệp, có thể thêm thuộc tính `download`.",
  ], S(400, 160,
       R(20, 12, 360, 136, "s thin", 6), T(34, 32, "website/", "t b", "start"),
       T(54, 52, "index.html", "t sm", "start"), T(54, 70, "gioithieu.html", "t sm", "start"),
       T(54, 88, "baihoc/", "t sm b", "start"), T(74, 106, "bai1.html", "t sm", "start"), T(74, 124, "bai2.html", "t sm", "start"),
       T(370, 52, "từ index.html: baihoc/bai1.html", "t sm a", "end"),
       T(370, 106, "từ bai1.html: bai2.html", "t sm a", "end"),
       T(370, 124, "từ bai2.html: ../index.html", "t sm a", "end"),
       cap="Đường dẫn tương đối giữa các tệp trong một website"),
  [(r"Viết đường dẫn tương đối", r"Đứng ở thư mục chứa tệp hiện tại: vào thư mục con thì ghi `tên_thư_mục/`; lên thư mục cha thì ghi `../`; cùng thư mục thì chỉ ghi tên tệp.",
    [(r"Website có `index.html` ở thư mục gốc, `anh/logo.png` và `baihoc/bai1.html`. Trong `bai1.html`, viết mã chèn liên kết về trang chủ và chèn ảnh logo.", [
      r"Từ thư mục `baihoc` lên thư mục gốc dùng `../`.",
      r"Liên kết trang chủ: `<a href='../index.html'>Trang chủ</a>`.",
      r"Ảnh logo: lên gốc rồi vào `anh`: `<img src='../anh/logo.png' alt='Logo'>`.",
      r"Vậy đường dẫn cần dùng là `../index.html` và `../anh/logo.png`."])]),
   (r"Tạo liên kết trong trang và mở thẻ mới", r"Đích trong trang: đặt `id`, liên kết `href='#id'`. Mở tab mới: thêm `target='_blank'`.",
    [(r"Tạo mục lục ở đầu trang có liên kết tới phần “Thành viên” phía dưới, và liên kết tới trang của Bộ Giáo dục và Đào tạo mở trong thẻ mới.", [
      r"Đặt id cho phần đích: `<h2 id='thanhvien'>Thành viên</h2>`.",
      r"Liên kết trong trang: `<a href='#thanhvien'>Thành viên</a>`.",
      r"Liên kết ngoài: `<a href='https://moet.gov.vn' target='_blank'>Bộ GD&ĐT</a>`.",
      r"Vậy dùng `id` + `href='#...'` cho liên kết trong trang và `target='_blank'` để mở thẻ mới."])]),
  ]),
 U(r"Bài 11. Chèn tệp đa phương tiện và khung nội tuyến vào trang web", [
   r"<b>Ảnh</b>: `<img src='hoa.jpg' alt='Hoa sen' width='300'>`. Thuộc tính `src` là đường dẫn tệp ảnh, `alt` là văn bản thay thế (hiện khi ảnh lỗi, giúp người khiếm thị dùng trình đọc màn hình), `width`/`height` là kích thước (điểm ảnh). Nên chỉ đặt một trong hai để ảnh không bị méo. Định dạng phổ biến: JPG, PNG, GIF, SVG, WEBP.",
   r"<b>Âm thanh</b>: `<audio src='bai_hat.mp3' controls></audio>`; <b>video</b>: `<video src='clip.mp4' width='480' controls></video>`. Thuộc tính `controls` hiện nút phát/dừng, âm lượng; `autoplay` tự phát; `loop` lặp lại; `muted` tắt tiếng. Có thể dùng phần tử con `<source>` để khai báo nhiều định dạng dự phòng.",
   r"<b>Khung nội tuyến</b> `<iframe>` nhúng một trang web khác vào trang hiện tại: `<iframe src='https://www.openstreetmap.org/...' width='600' height='400'></iframe>` – thường dùng nhúng bản đồ, video từ trang chia sẻ video, biểu mẫu khảo sát.",
   r"Lưu ý: tôn trọng bản quyền khi dùng ảnh, nhạc, video của người khác; nén ảnh/video để trang tải nhanh; tên tệp nên không dấu, không dấu cách.",
  ], S(400, 150, tbl(10, 8, [["Phần tử", "Thuộc tính chính", "Công dụng"], ["<img>", "src, alt, width", "chèn ảnh"], ["<audio>", "src, controls, loop", "chèn âm thanh"], ["<video>", "src, controls, width", "chèn video"], ["<iframe>", "src, width, height", "nhúng trang khác"]], [80, 160, 140], rh=26), cap="Các phần tử chèn đa phương tiện và khung nội tuyến"),
  [(r"Viết mã chèn đa phương tiện", r"Chọn phần tử (`img`, `audio`, `video`, `iframe`), ghi đúng đường dẫn ở `src` và thêm thuộc tính cần thiết (`alt`, `controls`, kích thước).",
    [(r"Viết mã chèn video `gioithieu.mp4` rộng 640 điểm ảnh, có nút điều khiển, phát lặp lại; dưới video là ảnh `truong.jpg` với văn bản thay thế “Cổng trường”.", [
      r"Video: `<video src='gioithieu.mp4' width='640' controls loop></video>`.",
      r"Ảnh: `<img src='truong.jpg' alt='Cổng trường'>`.",
      r"Vậy dùng `video` với `controls`, `loop`, `width='640'` và `img` với thuộc tính `alt`."])]),
   (r"Giải thích vai trò thuộc tính", r"Nhớ vai trò từng thuộc tính: `alt` thay thế khi ảnh lỗi/khiếm thị; `controls` hiện nút; `autoplay` tự phát; `src` nguồn tệp.",
    [(r"Trang web có mã `<img src='anh/hoa.jpg' alt='Hoa sen'>` nhưng khi mở chỉ thấy chữ “Hoa sen”. Vì sao?", [
      r"Trình duyệt hiện văn bản `alt` khi không tải được ảnh.",
      r"Nguyên nhân thường gặp: sai đường dẫn (thiếu thư mục `anh`, sai tên tệp, sai chữ hoa/thường, sai phần mở rộng .JPG/.jpg).",
      r"Vậy ảnh không tải được, cần kiểm tra lại đường dẫn và tên tệp trong `src`."])]),
  ]),
 U(r"Bài 12. Tạo biểu mẫu", [
   r"<b>Biểu mẫu</b> `<form>` thu thập dữ liệu người dùng (đăng kí, đăng nhập, khảo sát). Thuộc tính `action` chỉ nơi nhận dữ liệu (trang xử lí trên máy chủ), `method` là cách gửi: `get` (dữ liệu nối vào địa chỉ URL) hoặc `post` (gửi ẩn trong nội dung yêu cầu, dùng cho mật khẩu, dữ liệu lớn).",
   r"Phần tử `<input>` với thuộc tính `type`: `text` (ô chữ), `password` (ô mật khẩu, hiện dấu chấm), `email`, `number`, `date`, `radio` (chọn một trong nhóm – các nút cùng `name`), `checkbox` (chọn nhiều), `submit` (nút gửi), `reset` (nút xoá dữ liệu). Thuộc tính `name` đặt tên dữ liệu gửi đi, `value` là giá trị, `placeholder` là chữ gợi ý, `required` bắt buộc nhập.",
   r"Các phần tử khác: `<label for='id'>` nhãn gắn với ô nhập (nháy vào nhãn sẽ chọn ô); `<textarea rows='4'>` ô nhập nhiều dòng; `<select>` danh sách thả xuống với các `<option>`; `<button>` nút bấm.",
  ], S(400, 170,
       R(20, 10, 360, 150, "s thin", 6),
       T(36, 36, "Họ tên:", "t sm", "start"), R(110, 22, 170, 20, "s", 3), T(118, 36, "Nguyễn Văn A", "t sm g", "start"),
       T(36, 66, "Giới tính:", "t sm", "start"), C(118, 62, 5, "s f1"), T(128, 66, "Nam", "t sm", "start"), C(178, 62, 5, "s"), T(188, 66, "Nữ", "t sm", "start"),
       T(36, 94, "Sở thích:", "t sm", "start"), R(113, 84, 10, 10, "s f1"), T(128, 94, "Đọc sách", "t sm", "start"), R(200, 84, 10, 10, "s"), T(215, 94, "Thể thao", "t sm", "start"),
       R(110, 116, 70, 24, "s f2", 4), T(145, 132, "Gửi", "t sm b"),
       T(372, 36, "text", "t sm a", "end"), T(372, 66, "radio", "t sm a", "end"), T(372, 94, "checkbox", "t sm a", "end"), T(372, 132, "submit", "t sm a", "end"),
       cap="Một biểu mẫu với các kiểu input thông dụng"),
  [(r"Chọn kiểu nhập liệu phù hợp", r"Chọn một trong nhiều phương án → `radio` (cùng `name`); chọn nhiều → `checkbox`; nhập chữ ngắn → `text`; nhiều dòng → `textarea`; danh sách dài → `select`; mật khẩu → `password`.",
    [(r"Biểu mẫu đăng kí câu lạc bộ cần: họ tên; khối lớp (10, 11 hoặc 12); các môn yêu thích (có thể chọn nhiều); lời nhắn. Chọn phần tử cho từng mục.", [
      r"Họ tên: `<input type='text' name='hoten' required>`.",
      r"Khối lớp chỉ chọn một: ba nút `<input type='radio' name='khoi' value='10'>` (tương tự 11, 12) – cùng `name`.",
      r"Môn yêu thích chọn nhiều: các `<input type='checkbox' name='mon' value='...'>`.",
      r"Lời nhắn nhiều dòng: `<textarea name='loinhan' rows='4'></textarea>`; cuối cùng là `<input type='submit' value='Đăng kí'>`.",
      r"Vậy dùng text, radio, checkbox, textarea và nút submit."])]),
   (r"Phát hiện lỗi biểu mẫu", r"Kiểm tra các nút radio cùng nhóm có cùng `name`; ô có `name` để gửi dữ liệu; mật khẩu dùng `type='password'` và `method='post'`.",
    [(r"Trong biểu mẫu, hai nút `<input type='radio' name='gt1'> Nam` và `<input type='radio' name='gt2'> Nữ` cho phép chọn cả hai cùng lúc. Vì sao và sửa thế nào?", [
      r"Trình duyệt chỉ coi các nút radio là một nhóm (chọn một) khi chúng có cùng thuộc tính `name`.",
      r"Hai nút có `name` khác nhau (`gt1`, `gt2`) nên thuộc hai nhóm riêng.",
      r"Sửa: `<input type='radio' name='gioitinh' value='nam'> Nam` và `<input type='radio' name='gioitinh' value='nu'> Nữ`.",
      r"Vậy phải đặt cùng `name` cho các nút radio của một câu hỏi."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 4 (phần 2). Giải quyết vấn đề với sự trợ giúp của máy tính – Định dạng trang web với CSS", [
  r"CSS và vai trò; cấu trúc quy tắc CSS (bộ chọn, thuộc tính, giá trị); ba cách đưa CSS vào trang web.",
  r"Định dạng văn bản, màu chữ, màu nền bằng CSS; mô hình hộp (content, padding, border, margin).",
  r"Bộ chọn phần tử, lớp (class), định danh (id), bộ chọn kết hợp; mức ưu tiên khi các quy tắc xung đột.",
  r"Thực hành tổng hợp thiết kế một website hoàn chỉnh.",
 ], [
 U(r"Bài 13. Khái niệm, vai trò của CSS", [
   r"<b>CSS</b> (Cascading Style Sheets – bảng định kiểu xếp chồng) là ngôn ngữ mô tả cách <b>trình bày</b> trang web: phông chữ, cỡ chữ, màu sắc, khoảng cách, bố cục. HTML lo <b>nội dung, cấu trúc</b>; CSS lo <b>hình thức</b>. Tách riêng giúp mã gọn, dễ sửa, một tệp CSS dùng chung cho nhiều trang, đổi giao diện cả website chỉ cần sửa một chỗ.",
   r"Một <b>quy tắc CSS</b> gồm <b>bộ chọn</b> (chọn phần tử cần định dạng) và <b>khối khai báo</b> trong cặp ngoặc nhọn; mỗi khai báo là <i>thuộc tính: giá trị;</i>. Ví dụ `h1 { color: blue; font-size: 32px; }` làm mọi tiêu đề `h1` màu xanh, cỡ 32 điểm ảnh. Chú thích CSS viết trong `/* ... */`.",
   r"Ba cách đưa CSS vào trang: (1) <b>CSS nội tuyến</b> – thuộc tính `style` của phần tử: `<p style='color: red'>`; (2) <b>CSS trong</b> – phần tử `<style>` đặt trong `<head>`; (3) <b>CSS ngoài</b> – tệp riêng <code>.css</code>, liên kết bằng `<link rel='stylesheet' href='style.css'>` trong `<head>`. Cách (3) được khuyến khích cho website nhiều trang.",
   r"“Xếp chồng” (cascading) nghĩa là một phần tử có thể chịu nhiều quy tắc; các quy tắc được kết hợp, khi xung đột thì áp dụng theo mức ưu tiên (Bài 17). Phần tử con <b>kế thừa</b> một số thuộc tính của phần tử cha (như màu chữ, phông chữ), không kế thừa các thuộc tính hộp (viền, lề).",
  ], S(400, 130,
       T(40, 40, "h1", "t b a", "middle"), T(96, 40, "{", "t b"), T(170, 40, "color", "t b"), T(214, 40, ":", "t b"), T(250, 40, "blue", "t b"), T(282, 40, ";", "t b"), T(310, 40, "}", "t b"),
       L(40, 50, 40, 78, "s a"), T(40, 94, "bộ chọn", "t sm a"),
       L(170, 50, 170, 78, "s"), T(170, 94, "thuộc tính", "t sm"),
       L(250, 50, 250, 78, "s"), T(250, 94, "giá trị", "t sm"),
       P([(150, 104), (150, 112), (290, 112), (290, 104)], "s g", False), T(220, 126, "một khai báo", "t sm g"),
       cap="Cấu trúc một quy tắc CSS"),
  [(r"Viết quy tắc CSS và chọn cách nhúng", r"Xác định phần tử cần định dạng (bộ chọn), các thuộc tính cần đặt; chọn cách nhúng: một phần tử riêng lẻ → nội tuyến; một trang → `<style>`; nhiều trang → tệp ngoài.",
    [(r"Website 10 trang muốn mọi đoạn văn có chữ màu xám đậm, cỡ 16px. Viết mã CSS và cách gắn vào các trang.", [
      r"Quy tắc: `p { color: #333333; font-size: 16px; }`.",
      r"Nhiều trang dùng chung ⇒ lưu quy tắc trong tệp `style.css`.",
      r"Trong `<head>` của mỗi trang thêm `<link rel='stylesheet' href='style.css'>`.",
      r"Vậy dùng CSS ngoài: sửa một tệp `style.css` là đổi được giao diện cả 10 trang."])]),
   (r"Tìm lỗi cú pháp CSS", r"Kiểm tra: dấu hai chấm giữa thuộc tính và giá trị, dấu chấm phẩy kết thúc khai báo, cặp ngoặc nhọn, tên thuộc tính đúng chính tả, không có dấu cách giữa số và đơn vị.",
    [(r"Tìm lỗi: `h2 { color = red; font-size: 20 px }`", [
      r"`color = red` sai, phải dùng dấu hai chấm: `color: red;`.",
      r"`20 px` sai do có dấu cách giữa số và đơn vị, phải viết `20px`.",
      r"Sửa: `h2 { color: red; font-size: 20px; }`.",
      r"Vậy có hai lỗi: dùng dấu bằng thay dấu hai chấm và tách rời giá trị với đơn vị."])]),
  ]),
 U(r"Bài 14. Định dạng văn bản bằng CSS", [
   r"Thuộc tính phông chữ: `font-family` (họ phông, liệt kê nhiều phông dự phòng, ví dụ `font-family: Arial, sans-serif;`); `font-size` (cỡ chữ: `px` điểm ảnh, `em` bội của cỡ chữ phần tử cha, `%`); `font-weight` (`normal`, `bold` hoặc số 100–900); `font-style` (`normal`, `italic`).",
   r"Thuộc tính văn bản: `text-align` (`left`, `right`, `center`, `justify` – căn đều hai bên); `text-decoration` (`underline`, `line-through`, `none` – hay dùng bỏ gạch chân liên kết); `text-transform` (`uppercase`, `lowercase`, `capitalize`); `text-indent` (thụt đầu dòng); `line-height` (khoảng cách dòng, ví dụ `1.5`); `letter-spacing` (khoảng cách chữ).",
   r"Đơn vị: `px` là tuyệt đối theo điểm ảnh; `em` và `%` là tương đối. Ví dụ phần tử cha có cỡ 16px thì `1.5em` = 24px. Đơn vị tương đối giúp trang co giãn tốt trên các thiết bị.",
  ], S(400, 150, tbl(10, 8, [["Thuộc tính", "Ví dụ giá trị", "Tác dụng"], ["font-family", "Arial, sans-serif", "họ phông chữ"], ["font-size", "18px; 1.2em", "cỡ chữ"], ["font-weight", "bold", "độ đậm"], ["text-align", "center; justify", "căn lề"], ["text-indent", "30px", "thụt đầu dòng"]], [110, 140, 130]), cap="Một số thuộc tính định dạng văn bản bằng CSS"),
  [(r"Viết CSS định dạng văn bản theo yêu cầu", r"Liệt kê từng yêu cầu → thuộc tính tương ứng → viết các khai báo trong một quy tắc.",
    [(r"Viết CSS cho mọi đoạn văn: phông Times New Roman (dự phòng serif), cỡ 18px, căn đều hai bên, thụt đầu dòng 30px, giãn dòng 1,5.", [
      r"Phông: `font-family: 'Times New Roman', serif;` (tên phông có dấu cách đặt trong dấu nháy).",
      r"Cỡ, căn lề, thụt dòng, giãn dòng: `font-size: 18px; text-align: justify; text-indent: 30px; line-height: 1.5;`.",
      r"""Quy tắc: `p {
  font-family: 'Times New Roman', serif;
  font-size: 18px; text-align: justify;
  text-indent: 30px; line-height: 1.5;
}`""",
      r"Vậy dùng bộ chọn `p` với năm khai báo trên."])]),
   (r"Tính cỡ chữ với đơn vị tương đối", r"`em` nhân với cỡ chữ của phần tử cha; `%` lấy phần trăm cỡ chữ của phần tử cha.",
    [(r"`body` có `font-size: 16px`, `h1` bên trong có `font-size: 2em`, `span` trong `h1` có `font-size: 50%`. Tính cỡ chữ của `h1` và `span`.", [
      r"Cỡ chữ `h1` = $2 \times 16 = 32$ px.",
      r"Cỡ chữ `span` = $50\% \times 32 = 16$ px (tính theo cha là `h1`).",
      r"Vậy `h1` cỡ 32px và `span` cỡ 16px."])]),
  ]),
 U(r"Bài 15. Tạo màu cho chữ và nền", [
   r"Thuộc tính `color` đặt <b>màu chữ</b>; `background-color` đặt <b>màu nền</b>; `background-image: url('nen.jpg')` đặt ảnh nền (kèm `background-repeat`, `background-size`).",
   r"Cách ghi màu: (1) <b>tên màu</b> tiếng Anh: `red`, `blue`, `green`, `yellow`, `white`, `black`, `gray`, `orange`…; (2) <b>mã hệ 16</b> `#RRGGBB`: mỗi cặp chữ số hệ 16 (00 đến FF, tức 0 đến 255) là cường độ đỏ, lục, lam – `#FF0000` đỏ, `#00FF00` lục, `#0000FF` lam, `#FFFFFF` trắng, `#000000` đen; dạng rút gọn `#F00`; (3) hàm `rgb(255, 165, 0)` (cam); `rgba(0, 0, 0, 0.5)` thêm độ trong suốt từ 0 (trong suốt hoàn toàn) đến 1 (đặc).",
   r"Hệ màu RGB là hệ màu cộng: cộng đỏ và lục được vàng (`#FFFF00`), lục và lam được lục lam (`#00FFFF`), đỏ và lam được hồng tím (`#FF00FF`); ba thành phần bằng nhau cho màu xám (`#808080`). Có $256^3 = 16\,777\,216$ màu.",
   r"Lưu ý thiết kế: màu chữ và màu nền phải tương phản đủ để dễ đọc; không dùng quá nhiều màu; chọn màu nhất quán cho cả website.",
  ], S(400, 130,
       R(20, 14, 70, 44, "s f1", 4), T(55, 76, "#FF0000", "t sm"), T(55, 92, "đỏ", "t sm g"),
       R(110, 14, 70, 44, "s f2", 4), T(145, 76, "#00FF00", "t sm"), T(145, 92, "lục", "t sm g"),
       R(200, 14, 70, 44, "s", 4), T(235, 76, "#0000FF", "t sm"), T(235, 92, "lam", "t sm g"),
       R(290, 14, 90, 44, "s thin", 4), T(335, 76, "#RRGGBB", "t sm b"), T(335, 92, "mỗi cặp 00–FF", "t sm g"),
       T(200, 118, "rgb(255, 0, 0) = #FF0000 = red", "t sm a"),
       cap="Các cách ghi màu trong CSS (hệ màu RGB)"),
  [(r"Chuyển đổi mã màu hệ 16 và rgb()", r"Tách `#RRGGBB` thành ba cặp; đổi mỗi cặp hệ 16 sang hệ 10: $\overline{ab}_{16} = a \times 16 + b$ (A=10, …, F=15).",
    [(r"Mã màu `#1E90FF` tương ứng với `rgb(?, ?, ?)`?", [
      r"Cặp đỏ `1E`: $1 \times 16 + 14 = 30$.",
      r"Cặp lục `90`: $9 \times 16 + 0 = 144$.",
      r"Cặp lam `FF`: $15 \times 16 + 15 = 255$.",
      r"Vậy `#1E90FF` = `rgb(30, 144, 255)` (màu xanh dương sáng)."])]),
   (r"Viết CSS màu chữ, màu nền", r"Màu chữ dùng `color`, màu nền dùng `background-color`; chọn cặp màu tương phản.",
    [(r"Viết CSS cho trang: nền toàn trang màu vàng nhạt `#FFFFE0`; tiêu đề `h1` chữ trắng trên nền xanh lam đậm `rgb(0, 0, 139)`.", [
      r"Nền trang: `body { background-color: #FFFFE0; }`.",
      r"Tiêu đề: `h1 { color: white; background-color: rgb(0, 0, 139); }`.",
      r"Vậy dùng hai quy tắc cho `body` và `h1` như trên; chữ trắng trên nền xanh đậm tương phản tốt."])]),
  ]),
 U(r"Bài 16. Định dạng khung (mô hình hộp)", [
   r"Trong CSS, mỗi phần tử được coi là một <b>hộp</b> gồm 4 lớp từ trong ra ngoài: <b>content</b> (nội dung, kích thước `width`, `height`); <b>padding</b> (vùng đệm giữa nội dung và viền, cùng màu nền phần tử); <b>border</b> (đường viền); <b>margin</b> (lề ngoài, khoảng cách tới phần tử khác, trong suốt).",
   r"Viền: `border: 2px solid red;` (độ dày, kiểu `solid`/`dashed`/`dotted`/`double`, màu); bo góc `border-radius: 10px;`. Padding và margin nhận 1 đến 4 giá trị theo thứ tự <b>trên – phải – dưới – trái</b> (chiều kim đồng hồ): `padding: 10px 20px;` nghĩa là trên/dưới 10px, phải/trái 20px. Căn giữa một khối có độ rộng xác định: `margin: 0 auto;`.",
   r"Mặc định (`box-sizing: content-box`) chiều rộng hiển thị của hộp = `width` + 2 × padding + 2 × border (chưa tính margin). Với `box-sizing: border-box` thì `width` đã gồm cả padding và border.",
   r"Phần tử <b>khối</b> (`div`, `p`, `h1`, `ul`…) chiếm hết chiều ngang và bắt đầu dòng mới; phần tử <b>nội tuyến</b> (`span`, `a`, `b`, `img`…) nằm trên cùng dòng. Thuộc tính `display` (`block`, `inline`, `inline-block`, `none`) thay đổi kiểu hiển thị; `div` thường dùng làm khung bố cục.",
  ], S(400, 180,
       R(10, 10, 260, 160, "s d"), R(30, 30, 220, 120, "s a"), R(36, 36, 208, 108, "s f2"), R(70, 70, 140, 40, "s f1"),
       T(140, 95, "content", "t sm b"),
       L(270, 20, 296, 20, "s g"), T(300, 24, "margin (lề ngoài)", "t sm", "start"),
       L(250, 50, 296, 50, "s a"), T(300, 54, "border (viền)", "t sm a", "start"),
       L(240, 80, 296, 80, "s g"), T(300, 84, "padding (đệm)", "t sm", "start"),
       L(210, 100, 296, 110, "s g"), T(300, 114, "content:", "t sm", "start"), T(300, 130, "width × height", "t sm", "start"),
       cap="Mô hình hộp CSS: content – padding – border – margin"),
  [(r"Tính kích thước hộp", r"Với `content-box`: rộng hiển thị = width + padding trái + padding phải + viền trái + viền phải; cộng thêm margin hai bên ra khoảng chiếm chỗ.",
    [(r"`div { width: 300px; padding: 10px 20px; border: 5px solid black; margin: 15px; }`. Tính chiều rộng hiển thị (tính cả viền) và chiều ngang chiếm chỗ của khối.", [
      r"`padding: 10px 20px` ⇒ trái = phải = 20px.",
      r"Rộng hiển thị: $300 + 2 \times 20 + 2 \times 5 = 350$ px.",
      r"Chiếm chỗ (thêm margin trái, phải 15px): $350 + 2 \times 15 = 380$ px.",
      r"Vậy khối hiển thị rộng 350px và chiếm 380px theo chiều ngang."])]),
   (r"Viết CSS tạo khung", r"Đặt `width`, `border`, `padding`, `margin`, `border-radius`, `background-color` theo yêu cầu; nhớ thứ tự trên – phải – dưới – trái.",
    [(r"Tạo lớp khung `.hop`: rộng 600px, căn giữa trang, viền nét đứt 2px màu xám, bo góc 8px, cách nội dung 15px mọi phía.", [
      r"Rộng và căn giữa: `width: 600px; margin: 0 auto;`.",
      r"Viền và bo góc: `border: 2px dashed gray; border-radius: 8px;`.",
      r"Vùng đệm: `padding: 15px;`.",
      r"Vậy `.hop { width: 600px; margin: 0 auto; border: 2px dashed gray; border-radius: 8px; padding: 15px; }`."])]),
  ]),
 U(r"Bài 17. Các mức ưu tiên của bộ chọn", [
   r"Các loại bộ chọn: <b>bộ chọn phần tử</b> `p` (mọi đoạn văn); <b>bộ chọn lớp</b> `.canhbao` (phần tử có `class='canhbao'` – nhiều phần tử dùng chung một lớp, một phần tử có thể có nhiều lớp); <b>bộ chọn định danh</b> `#menu` (phần tử có `id='menu'` – id là duy nhất trong trang); bộ chọn tất cả `*`; nhóm bộ chọn `h1, h2` (dùng chung khai báo); bộ chọn con cháu `nav a` (mọi `a` nằm trong `nav`); bộ chọn con trực tiếp `ul > li`; giả lớp `a:hover` (khi di chuột qua).",
   r"Khi nhiều quy tắc cùng đặt một thuộc tính cho một phần tử, trình duyệt chọn theo <b>độ ưu tiên</b>: CSS nội tuyến (`style`) &gt; bộ chọn id &gt; bộ chọn lớp (và giả lớp) &gt; bộ chọn phần tử. Có thể tính độ đặc hiệu dạng bộ ba (a, b, c) = (số id, số lớp/giả lớp, số phần tử) rồi so sánh từ trái sang phải.",
   r"Nếu hai quy tắc có cùng độ ưu tiên thì quy tắc <b>viết sau</b> thắng. Khai báo có `!important` thắng mọi khai báo thường (nên hạn chế dùng). Thuộc tính kế thừa từ cha có độ ưu tiên thấp nhất: quy tắc chọn trực tiếp phần tử con luôn thắng giá trị kế thừa.",
  ], S(400, 150,
       R(20, 12, 360, 26, "s f1", 4), T(200, 30, "!important", "t b"),
       R(40, 44, 320, 24, "s f2", 4), T(200, 61, "nội tuyến style='...'", "t sm b"),
       R(60, 74, 280, 24, "s", 4), T(200, 91, "#id  (1, 0, 0)", "t sm b"),
       R(80, 104, 240, 18, "s thin", 4), T(200, 117, ".lop, :hover  (0, 1, 0)", "t sm"),
       R(100, 126, 200, 18, "s thin", 4), T(200, 139, "phần tử p, h1  (0, 0, 1)", "t sm"),
       Ar(370, 140, 370, 20), T(392, 84, "cao", "t sm a"), T(392, 100, "dần", "t sm a"),
       cap="Thứ tự ưu tiên của các khai báo CSS (trên cao nhất)"),
  [(r"Xác định quy tắc được áp dụng", r"Liệt kê các quy tắc khớp phần tử; tính độ đặc hiệu (id, lớp, phần tử); quy tắc lớn hơn thắng; bằng nhau thì quy tắc viết sau thắng.",
    [(r"""CSS: `p { color: red; }
.chu { color: green; }
#doan1 { color: blue; }
p.chu { color: orange; }`<br>Phần tử `<p id='doan1' class='chu'>` có màu gì? Phần tử `<p class='chu'>` có màu gì?""", [
      r"Độ đặc hiệu: `p` (0,0,1); `.chu` (0,1,0); `#doan1` (1,0,0); `p.chu` (0,1,1).",
      r"`<p id='doan1' class='chu'>` khớp cả bốn quy tắc; `#doan1` có độ đặc hiệu lớn nhất ⇒ màu xanh lam.",
      r"`<p class='chu'>` khớp `p`, `.chu`, `p.chu`; lớn nhất là `p.chu` (0,1,1) ⇒ màu cam.",
      r"Vậy đoạn thứ nhất màu xanh lam (blue), đoạn thứ hai màu cam (orange)."])]),
   (r"Chọn bộ chọn phù hợp", r"Định dạng chung một loại phần tử → bộ chọn phần tử; một nhóm phần tử bất kì → lớp; một phần tử duy nhất → id; phần tử nằm trong vùng nào đó → bộ chọn con cháu.",
    [(r"Chỉ các liên kết trong thanh điều hướng `<nav>` mới bỏ gạch chân và có chữ trắng; khi di chuột qua thì chữ vàng. Viết CSS.", [
      r"Liên kết trong `nav` ⇒ bộ chọn con cháu `nav a`.",
      r"Khi di chuột ⇒ giả lớp `nav a:hover`.",
      r"""CSS: `nav a { color: white; text-decoration: none; }
nav a:hover { color: yellow; }`""",
      r"Vậy dùng `nav a` và `nav a:hover`; các liên kết khác trong trang không bị ảnh hưởng."])]),
  ]),
 U(r"Bài 18. Thực hành tổng hợp thiết kế trang web", [
   r"Quy trình xây dựng website: (1) <b>xác định mục đích</b>, đối tượng người xem, nội dung chính; (2) <b>thiết kế cấu trúc</b>: sơ đồ các trang và liên kết (trang chủ, giới thiệu, tin tức, liên hệ…), phác thảo bố cục; (3) <b>chuẩn bị tư liệu</b>: văn bản, ảnh, video (đúng bản quyền, đã nén); (4) <b>viết mã</b> HTML cho từng trang, một tệp CSS chung; (5) <b>kiểm thử</b> trên nhiều trình duyệt, nhiều kích thước màn hình, kiểm tra liên kết; (6) <b>xuất bản</b> lên máy chủ/dịch vụ lưu trữ web và cập nhật thường xuyên.",
   r"Bố cục trang thường gặp: phần đầu `<header>` (logo, tên website), thanh điều hướng `<nav>` (menu liên kết), nội dung chính `<main>` (các `<section>`, `<article>`), thanh bên `<aside>`, chân trang `<footer>` (liên hệ, bản quyền). Đây là các phần tử ngữ nghĩa của HTML5, giúp mã dễ đọc và máy tìm kiếm hiểu trang tốt hơn.",
   r"Gợi ý: đặt tên tệp không dấu, chữ thường; các trang dùng chung `header`, `nav`, `footer` và cùng tệp CSS để giao diện thống nhất; trang chủ đặt tên `index.html`; tổ chức thư mục `css/`, `anh/`.",
  ], S(400, 170,
       R(40, 8, 320, 26, "s f1", 4), T(200, 26, "header – logo, tên website", "t sm b"),
       R(40, 38, 320, 20, "s f2", 4), T(200, 52, "nav – Trang chủ | Giới thiệu | Liên hệ", "t sm"),
       R(40, 62, 220, 72, "s", 4), T(150, 94, "main", "t b"), T(150, 112, "section, article", "t sm"),
       R(266, 62, 94, 72, "s thin", 4), T(313, 94, "aside", "t b"), T(313, 112, "thanh bên", "t sm"),
       R(40, 138, 320, 24, "s f1", 4), T(200, 155, "footer – liên hệ, bản quyền", "t sm b"),
       cap="Bố cục thường gặp của một trang web"),
  [(r"Lập kế hoạch website", r"Trả lời: website để làm gì, cho ai; gồm những trang nào; mỗi trang có nội dung gì; liên kết giữa các trang thế nào; tệp CSS chung gồm những quy tắc nào.",
    [(r"Lập kế hoạch website giới thiệu câu lạc bộ Tin học của trường.", [
      r"Mục đích: giới thiệu câu lạc bộ, thông báo hoạt động, nhận đăng kí thành viên; người xem: học sinh, giáo viên.",
      r"Các trang: `index.html` (giới thiệu chung), `hoatdong.html` (tin, ảnh, video hoạt động), `dangki.html` (biểu mẫu đăng kí), `lienhe.html` (bản đồ nhúng bằng iframe, thư điện tử).",
      r"Mỗi trang có `header`, `nav` liên kết đủ 4 trang, `footer`; dùng chung `css/style.css`; ảnh lưu trong `anh/`.",
      r"Vậy website gồm 4 trang liên kết qua thanh điều hướng, dùng chung một tệp CSS và cấu trúc thư mục rõ ràng."])]),
   (r"Viết khung mã trang có bố cục", r"Dùng các phần tử ngữ nghĩa `header`, `nav`, `main`, `footer`; định dạng bằng CSS ngoài.",
    [(r"Viết phần `<body>` của trang chủ có tiêu đề, menu 2 liên kết, một đoạn giới thiệu và chân trang.", [
      r"""Mã: `<body>
  <header><h1>CLB Tin học</h1></header>
  <nav><a href='index.html'>Trang chủ</a> | <a href='dangki.html'>Đăng kí</a></nav>
  <main><p>Nơi giao lưu, học lập trình.</p></main>
  <footer>Liên hệ: clbtin@truong.edu.vn</footer>
</body>`""",
      r"CSS chung (trong `style.css`): `nav { background-color: navy; padding: 8px; } nav a { color: white; }`.",
      r"Vậy trang có bốn khối header, nav, main, footer và được định dạng bằng CSS ngoài."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 5. Hướng nghiệp với tin học", [
  r"Dịch vụ sửa chữa và bảo trì máy tính: công việc, yêu cầu, nơi làm việc.",
  r"Nhóm nghề quản trị thuộc ngành Công nghệ thông tin: quản trị mạng, quản trị hệ thống, quản trị cơ sở dữ liệu, an toàn thông tin.",
  r"Tìm hiểu thông tin tuyển sinh, đào tạo và thị trường lao động ngành tin học.",
 ], [
 U(r"Bài 19. Dịch vụ sửa chữa và bảo trì máy tính", [
   r"<b>Bảo trì</b> là kiểm tra, vệ sinh, cập nhật định kì để máy hoạt động ổn định, kéo dài tuổi thọ: vệ sinh bụi, tra keo tản nhiệt, kiểm tra quạt, cập nhật hệ điều hành và phần mềm diệt virus, sao lưu dữ liệu, dọn ổ đĩa. <b>Sửa chữa</b> là chẩn đoán và khắc phục khi máy hỏng: thay linh kiện (RAM, ổ cứng, nguồn, màn hình), cài lại hệ điều hành, gỡ phần mềm độc hại, khôi phục dữ liệu.",
   r"Công việc của kĩ thuật viên: tiếp nhận, hỏi người dùng về hiện tượng lỗi; <b>chẩn đoán</b> nguyên nhân (phần cứng hay phần mềm); báo giá; sửa chữa; kiểm tra lại; bàn giao và hướng dẫn sử dụng. Phương pháp chẩn đoán phổ biến: thay thế thử linh kiện, kiểm tra từ đơn giản đến phức tạp (nguồn điện, dây cáp trước).",
   r"Yêu cầu: hiểu cấu tạo máy tính, thiết bị ngoại vi, hệ điều hành, mạng; khéo léo, cẩn thận, kiên nhẫn; trung thực (bảo mật dữ liệu khách hàng, không thay linh kiện kém chất lượng); giao tiếp tốt; tuân thủ an toàn điện, chống tĩnh điện. Nơi làm việc: cửa hàng, trung tâm bảo hành, bộ phận IT của cơ quan, trường học, doanh nghiệp, hoặc tự kinh doanh. Đào tạo: trung cấp, cao đẳng nghề Kĩ thuật sửa chữa, lắp ráp máy tính; ngành Công nghệ thông tin.",
  ], S(420, 100, boxes([("Tiếp nhận", "hỏi lỗi"), ("Chẩn đoán", "tìm lỗi"), ("Sửa chữa", "thay, cài"), ("Kiểm tra", "chạy thử"), ("Bàn giao", "hướng dẫn")], y=24, w=76, gap=8, W=420), cap="Quy trình làm việc của dịch vụ sửa chữa máy tính"),
  [(r"Chẩn đoán sơ bộ sự cố máy tính", r"Từ hiện tượng đoán nhóm nguyên nhân; kiểm tra từ đơn giản (nguồn, cáp, kết nối) đến phức tạp (linh kiện bên trong, phần mềm).",
    [(r"Máy tính để bàn bật nguồn quạt vẫn quay nhưng màn hình không hiện gì và loa máy kêu “bíp” dài liên tục. Hãy nêu hướng xử lí.", [
      r"Quạt quay ⇒ nguồn cấp điện cơ bản vẫn hoạt động.",
      r"Tiếng bíp dài liên tục khi khởi động thường báo lỗi bộ nhớ RAM (tuỳ loại BIOS).",
      r"Tắt máy, rút điện, tháo RAM vệ sinh chân tiếp xúc, cắm lại hoặc thử thanh RAM khác/khe khác.",
      r"Vậy nghi ngờ lỗi RAM; xử lí bằng vệ sinh, cắm lại hoặc thay thử RAM."])]),
   (r"Lập kế hoạch bảo trì định kì", r"Phân chia công việc theo tần suất: hằng tuần (cập nhật, quét virus), hằng tháng (dọn ổ đĩa, sao lưu), 6–12 tháng (vệ sinh phần cứng).",
    [(r"Lập kế hoạch bảo trì cho phòng máy của trường.", [
      r"Hằng tuần: cập nhật hệ điều hành, phần mềm diệt virus, quét virus, kiểm tra kết nối mạng.",
      r"Hằng tháng: dọn tệp rác, kiểm tra dung lượng ổ đĩa, sao lưu dữ liệu quan trọng.",
      r"Mỗi học kì: vệ sinh bụi, kiểm tra quạt, chuột, bàn phím, dây cáp; thay keo tản nhiệt khi cần.",
      r"Vậy kế hoạch chia theo tuần, tháng, học kì giúp phòng máy luôn ổn định."])]),
  ]),
 U(r"Bài 20–21. Nhóm nghề quản trị thuộc ngành Công nghệ thông tin; hội thảo hướng nghiệp", [
   r"<b>Quản trị mạng</b>: thiết kế, lắp đặt, cấu hình thiết bị mạng (switch, router, tường lửa), theo dõi hoạt động, khắc phục sự cố, bảo đảm an toàn cho mạng của cơ quan. <b>Quản trị hệ thống</b>: cài đặt, vận hành máy chủ, hệ điều hành, dịch vụ (thư điện tử, web, lưu trữ), quản lí tài khoản người dùng, sao lưu, phục hồi.",
   r"<b>Quản trị cơ sở dữ liệu</b>: thiết kế, cài đặt, tối ưu hiệu năng CSDL, phân quyền truy cập, sao lưu, bảo đảm an toàn dữ liệu. <b>An toàn thông tin</b> (an ninh mạng): đánh giá lỗ hổng, giám sát, phát hiện và ứng phó tấn công, xây dựng chính sách bảo mật.",
   r"Yêu cầu chung: kiến thức vững về mạng, hệ điều hành (Windows Server, Linux), CSDL; tư duy hệ thống, cẩn thận, chịu áp lực (sự cố có thể xảy ra bất cứ lúc nào); trách nhiệm và đạo đức nghề nghiệp vì nắm giữ quyền truy cập cao; đọc tài liệu tiếng Anh; các chứng chỉ quốc tế là lợi thế. Đào tạo: ngành Mạng máy tính và truyền thông dữ liệu, Hệ thống thông tin, An toàn thông tin, Công nghệ thông tin.",
   r"<b>Hội thảo hướng nghiệp</b>: học sinh tìm hiểu, trình bày về một nghề (công việc, yêu cầu, nơi đào tạo, cơ hội việc làm, thu nhập) qua tìm kiếm thông tin trên website tuyển sinh của các trường, trang tuyển dụng, phỏng vấn người làm nghề; tự đánh giá sở thích, năng lực của bản thân để chọn hướng đi phù hợp.",
  ], S(420, 150, tree("Nhóm nghề quản trị", [("Quản trị", "mạng", "router, switch"), ("Quản trị", "hệ thống", "máy chủ"), ("Quản trị", "CSDL", "dữ liệu, sao lưu"), ("An toàn", "thông tin", "chống tấn công")], W=420, w=98), cap="Các nghề trong nhóm nghề quản trị ngành Công nghệ thông tin"),
  [(r"Xác định nghề theo mô tả công việc", r"Đối tượng chính được quản lí: thiết bị và kết nối mạng → quản trị mạng; máy chủ, dịch vụ, tài khoản → quản trị hệ thống; dữ liệu trong CSDL → quản trị CSDL; phòng chống tấn công → an toàn thông tin.",
    [(r"Xác định nghề: (1) cấu hình router để chi nhánh mới kết nối với trụ sở; (2) tạo tài khoản và phân quyền máy chủ cho 50 nhân viên mới; (3) tối ưu truy vấn chậm, sao lưu dữ liệu khách hàng hằng đêm; (4) phân tích nhật kí để phát hiện truy cập trái phép.", [
      r"(1) Thiết bị và kết nối mạng ⇒ quản trị mạng.",
      r"(2) Tài khoản người dùng trên máy chủ ⇒ quản trị hệ thống.",
      r"(3) Hiệu năng và sao lưu CSDL ⇒ quản trị cơ sở dữ liệu.",
      r"(4) Phát hiện xâm nhập ⇒ an toàn thông tin.",
      r"Vậy bốn việc lần lượt thuộc quản trị mạng, quản trị hệ thống, quản trị CSDL, an toàn thông tin."])]),
   (r"Chuẩn bị bài trình bày hướng nghiệp", r"Bố cục: giới thiệu nghề → công việc cụ thể → yêu cầu phẩm chất, năng lực → nơi đào tạo, điều kiện tuyển sinh → cơ hội việc làm → tự đánh giá mức độ phù hợp.",
    [(r"Lập dàn ý bài trình bày 5 phút về nghề quản trị mạng.", [
      r"Mở đầu: vai trò của mạng máy tính trong mọi cơ quan, doanh nghiệp.",
      r"Công việc: lắp đặt, cấu hình thiết bị, giám sát, xử lí sự cố, bảo mật mạng.",
      r"Yêu cầu: kiến thức mạng, tư duy hệ thống, cẩn thận, trung thực; nơi đào tạo: các trường có ngành Mạng máy tính và truyền thông dữ liệu.",
      r"Cơ hội: doanh nghiệp, ngân hàng, cơ quan nhà nước, nhà cung cấp dịch vụ Internet; kết luận bằng tự đánh giá của bản thân.",
      r"Vậy dàn ý gồm: giới thiệu – công việc – yêu cầu – đào tạo – cơ hội – tự đánh giá."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 6 (định hướng Khoa học máy tính). Mạng máy tính: thiết bị, đường truyền, thiết kế mạng", [
  r"Tìm hiểu chức năng, thông số của thiết bị mạng: switch, router, access point; chuẩn Wi-Fi.",
  r"Đường truyền hữu tuyến (cáp xoắn đôi, cáp đồng trục, cáp quang) và vô tuyến (Wi-Fi, Bluetooth, di động 4G/5G).",
  r"Các bước thiết kế sơ bộ một mạng LAN nhỏ: khảo sát, thiết kế, dự toán, lắp đặt, kiểm thử.",
 ], [
 U(r"Bài 22. Tìm hiểu thiết bị mạng", [
   r"Thông số của <b>switch</b>: số cổng (8, 16, 24, 48), tốc độ cổng (100 Mbps, 1 Gbps, 10 Gbps), loại <b>không quản lí</b> (cắm là chạy, dùng cho mạng nhỏ) hay <b>có quản lí</b> (cấu hình được VLAN, giám sát, bảo mật), có hỗ trợ cấp nguồn qua cáp mạng (PoE – cho camera, access point) hay không.",
   r"<b>Router</b>: có cổng WAN (nối modem/nhà mạng) và các cổng LAN; chức năng định tuyến, <b>NAT</b> (nhiều máy trong mạng dùng chung một địa chỉ IP công cộng), cấp IP tự động bằng DHCP, tường lửa. Router gia đình thường cấp địa chỉ dạng <code>192.168.x.y</code> (địa chỉ riêng) cho các máy trong mạng. Trang quản trị router thường truy cập qua địa chỉ như <code>192.168.1.1</code>.",
   r"<b>Access point / Wi-Fi</b>: các chuẩn IEEE 802.11: 802.11n (Wi-Fi 4), 802.11ac (Wi-Fi 5), 802.11ax (Wi-Fi 6/6E), 802.11be (Wi-Fi 7); băng tần 2,4 GHz (phủ xa, xuyên tường tốt, chậm hơn, dễ nhiễu) và 5 GHz (nhanh, phủ gần hơn). Tốc độ ghi trên hộp là tốc độ lí thuyết tối đa, tốc độ thực tế thấp hơn nhiều.",
   r"Khi chọn mua thiết bị cần dựa vào: số người dùng, diện tích phủ sóng, tốc độ đường truyền Internet, nhu cầu (camera, máy chủ), ngân sách. Bảo mật Wi-Fi: dùng chuẩn mã hoá WPA2 hoặc WPA3, đổi mật khẩu mặc định của trang quản trị, đặt mật khẩu Wi-Fi mạnh.",
  ], S(420, 150, tbl(10, 8, [["Thiết bị", "Thông số chính cần xem"], ["Switch", "số cổng, tốc độ cổng, có quản lí, PoE"], ["Router", "cổng WAN/LAN, NAT, DHCP, tường lửa"], ["Access point", "chuẩn Wi-Fi, băng tần, số người dùng"], ["Card mạng", "có dây/không dây, tốc độ, chuẩn"]], [110, 290], rh=26), cap="Các thông số cần quan tâm khi tìm hiểu, chọn mua thiết bị mạng"),
  [(r"Chọn thiết bị theo nhu cầu", r"Đếm số thiết bị có dây cần nối (cộng dự phòng) để chọn số cổng switch; xét có camera/AP cần PoE không; chọn chuẩn và băng tần Wi-Fi theo số người và diện tích.",
    [(r"Văn phòng có 18 máy tính bàn, 2 máy in mạng, 2 camera cần cấp nguồn qua cáp mạng và 1 access point. Nên chọn switch thế nào?", [
      r"Tổng thiết bị nối dây: $18 + 2 + 2 + 1 = 23$ thiết bị, cộng 1 cổng nối lên router là 24 cổng.",
      r"Nên dự phòng để mở rộng ⇒ chọn switch 24 cổng là vừa khít, tốt hơn chọn loại 48 cổng hoặc 24 cổng + switch phụ.",
      r"Camera và AP cần nguồn qua cáp ⇒ switch có hỗ trợ PoE (ít nhất 3 cổng PoE); tốc độ cổng 1 Gbps.",
      r"Vậy chọn switch gigabit có PoE, từ 24 cổng trở lên (khuyến nghị 48 cổng để dự phòng)."])]),
   (r"Hiểu vai trò NAT và địa chỉ riêng", r"Máy trong LAN có địa chỉ riêng (192.168.x.y, 10.x.y.z, 172.16–31.x.y); khi ra Internet, router dùng NAT thay bằng địa chỉ IP công cộng của mình.",
    [(r"Ba máy trong mạng gia đình có địa chỉ 192.168.1.2, .3, .4 cùng truy cập một trang web. Máy chủ web thấy các yêu cầu đến từ địa chỉ nào?", [
      r"Địa chỉ 192.168.x.y là địa chỉ riêng, không định tuyến được trên Internet.",
      r"Router dùng NAT đổi địa chỉ nguồn thành địa chỉ IP công cộng do nhà mạng cấp, ghi nhớ để trả kết quả về đúng máy.",
      r"Vậy máy chủ web chỉ thấy một địa chỉ IP công cộng của router cho cả ba máy."])]),
  ]),
 U(r"Bài 23. Đường truyền hữu tuyến và vô tuyến", [
   r"<b>Cáp xoắn đôi</b> (UTP/STP): 8 sợi đồng xoắn thành 4 cặp để giảm nhiễu, đầu nối <b>RJ45</b>; các loại Cat5e (1 Gbps), Cat6 (1 Gbps, đến 10 Gbps ở khoảng ngắn), Cat6a (10 Gbps); chiều dài tối đa một đoạn khoảng <b>100 m</b>. Bấm đầu theo chuẩn T568A hoặc T568B (T568B: trắng cam, cam, trắng lục, lam, trắng lam, lục, trắng nâu, nâu); cáp <b>thẳng</b> (hai đầu cùng chuẩn) nối máy với switch.",
   r"<b>Cáp đồng trục</b>: lõi đồng, lớp cách điện, lưới chống nhiễu, vỏ bọc – dùng cho truyền hình cáp, mạng cũ. <b>Cáp quang</b>: truyền tín hiệu ánh sáng trong sợi thuỷ tinh; tốc độ rất cao, đi xa (hàng chục km), không bị nhiễu điện từ, bảo mật tốt nhưng đắt, thi công cần thiết bị chuyên dụng; dùng làm đường trục, nối giữa các toà nhà, cáp quang biển, Internet gia đình (FTTH).",
   r"<b>Vô tuyến</b>: <b>Wi-Fi</b> (mạng LAN không dây, phạm vi vài chục mét); <b>Bluetooth</b> (kết nối gần khoảng 10 m: tai nghe, chuột, đồng hồ); mạng di động <b>4G, 5G</b> (phủ rộng, kết nối mọi nơi); vệ tinh (vùng sâu, xa, trên biển). Ưu điểm: linh hoạt, không đi dây, dễ di chuyển; nhược điểm: dễ nhiễu, bị vật cản làm suy hao, tốc độ không ổn định, dễ bị nghe lén nếu không mã hoá.",
  ], S(420, 150, tbl(10, 8, [["Đường truyền", "Tốc độ", "Khoảng cách", "Ưu/nhược"], ["Cáp xoắn đôi", "1–10 Gbps", "≤ 100 m", "rẻ, dễ lắp"], ["Cáp quang", "rất cao", "hàng chục km", "không nhiễu, đắt"], ["Wi-Fi", "trung bình", "vài chục m", "linh hoạt, dễ nhiễu"], ["Bluetooth", "thấp", "≈ 10 m", "kết nối gần"], ["4G/5G", "cao", "rất rộng", "di động, mất phí"]], [100, 80, 100, 120], rh=22), cap="So sánh một số đường truyền hữu tuyến và vô tuyến"),
  [(r"Chọn đường truyền phù hợp", r"Xét khoảng cách, tốc độ cần, môi trường nhiễu, chi phí, nhu cầu di động.",
    [(r"Trường cần nối mạng giữa hai toà nhà cách nhau 300 m, gần trạm biến áp; trong mỗi phòng học, học sinh dùng máy tính bảng. Chọn đường truyền cho từng phần.", [
      r"Giữa hai toà nhà: 300 m &gt; 100 m (giới hạn cáp xoắn đôi), môi trường nhiễu điện từ ⇒ cáp quang.",
      r"Trong phòng học, thiết bị di động ⇒ Wi-Fi (access point trong mỗi phòng hoặc mỗi tầng).",
      r"Vậy dùng cáp quang nối hai toà nhà và Wi-Fi cho máy tính bảng trong phòng học."])]),
   (r"Tính số lượng cáp và đầu nối", r"Mỗi máy cần một sợi cáp từ máy về switch, mỗi sợi cần 2 đầu RJ45; cộng thêm dự phòng 10–20% vì bấm hỏng và đi dây vòng.",
    [(r"Phòng máy có 20 máy, khoảng cách trung bình từ máy tới switch là 8 m. Ước tính tổng chiều dài cáp và số đầu RJ45 (dự phòng 20%).", [
      r"Tổng cáp: $20 \times 8 = 160$ m; dự phòng 20%: $160 \times 1{,}2 = 192$ m ⇒ mua khoảng 200 m (gần một thùng 305 m).",
      r"Đầu RJ45: $20 \times 2 = 40$ đầu; dự phòng 20%: $40 \times 1{,}2 = 48$ đầu.",
      r"Vậy cần khoảng 192–200 m cáp và 48 đầu RJ45."])]),
  ]),
 U(r"Bài 24. Sơ bộ về thiết kế mạng", [
   r"Các bước thiết kế mạng LAN: (1) <b>khảo sát</b>: số người dùng, số máy, vị trí đặt máy, nhu cầu (chia sẻ tệp, máy in, Internet, camera), tốc độ, ngân sách; (2) <b>thiết kế</b>: chọn kiến trúc (thường là hình sao), vẽ sơ đồ logic (các thiết bị, kết nối, địa chỉ IP) và sơ đồ vật lí (vị trí thiết bị, đường đi dây trên mặt bằng); (3) <b>lập dự toán</b>: danh sách thiết bị, vật tư, chi phí; (4) <b>lắp đặt, cấu hình</b>; (5) <b>kiểm thử</b> (ping, tốc độ, vùng phủ Wi-Fi) và bàn giao, viết tài liệu.",
   r"Kiến trúc (topology) mạng: <b>hình sao</b> – mọi máy nối về một switch trung tâm (dễ lắp, dễ mở rộng, một máy hỏng không ảnh hưởng máy khác, nhưng switch hỏng thì cả mạng ngừng); <b>đường trục (bus)</b> – các máy cùng nối vào một cáp chính; <b>vòng</b> – các máy nối thành vòng khép kín. Mạng LAN hiện nay chủ yếu dùng hình sao hoặc hình sao mở rộng (nhiều switch phân cấp).",
   r"Nguyên tắc: dự phòng cổng và băng thông để mở rộng; đặt thiết bị trung tâm ở vị trí an toàn, thoáng mát, có ổ cắm (có thể dùng bộ lưu điện UPS); đi dây gọn trong ống/máng, dán nhãn hai đầu cáp; phân chia địa chỉ IP rõ ràng (máy in, máy chủ dùng IP tĩnh).",
  ], S(420, 160,
       C(55, 40, 22, "s g"), T(55, 44, "Internet", "t sm b"),
       L(77, 40, 120, 40, "s"), dev(150, 40, "Router", w=60),
       L(150, 57, 150, 80, "s"), dev(150, 94, "Switch", w=64, h=28, c="s f2"),
       L(118, 100, 50, 122, "s"), L(132, 108, 110, 122, "s"), L(168, 108, 190, 122, "s"), L(182, 100, 250, 122, "s"),
       pc(50, 134), pc(110, 134), pc(190, 134), R(236, 122, 28, 22, "s f1", 2), T(250, 156, "máy in", "t sm"),
       T(338, 40, "Sơ đồ hình sao:", "t sm b"), T(338, 60, "mỗi máy một cáp", "t sm"), T(338, 76, "nối về switch", "t sm"),
       T(338, 102, "máy in: IP tĩnh", "t sm a"), T(338, 118, "192.168.1.200", "t sm a"),
       cap="Sơ đồ logic một mạng LAN hình sao"),
  [(r"Lập dự toán thiết bị cho mạng nhỏ", r"Liệt kê thiết bị, vật tư theo sơ đồ; số lượng × đơn giá; cộng tổng (thêm dự phòng).",
    [(r"Thiết kế mạng cho phòng máy 24 máy, 1 máy in mạng, có Internet. Lập danh sách thiết bị chính (không tính máy tính) với giá giả định: switch 24 cổng 2 400 000 đồng; router 1 200 000 đồng; cáp mạng 5 000 đồng/m (dùng 250 m); đầu RJ45 3 000 đồng/cái (60 cái).", [
      r"Số cổng: 24 máy + 1 máy in + 1 cổng lên router = 26 cổng &gt; 24 ⇒ cần thêm một switch 8 cổng (giả sử 400 000 đồng) hoặc dùng switch 48 cổng.",
      r"Cáp: $250 \times 5000 = 1\,250\,000$ đồng; đầu RJ45: $60 \times 3000 = 180\,000$ đồng.",
      r"Tổng: $2\,400\,000 + 400\,000 + 1\,200\,000 + 1\,250\,000 + 180\,000 = 5\,430\,000$ đồng.",
      r"Vậy dự toán thiết bị mạng khoảng 5 430 000 đồng (chưa tính công lắp đặt, ống máng)."])]),
   (r"Đánh giá kiến trúc mạng", r"So sánh hậu quả khi một máy, một đoạn cáp hay thiết bị trung tâm hỏng; khả năng mở rộng; chi phí.",
    [(r"Trong mạng hình sao, nếu cáp nối máy số 5 bị đứt thì sao? Nếu switch trung tâm hỏng thì sao? Cách giảm rủi ro?", [
      r"Cáp máy 5 đứt: chỉ máy 5 mất kết nối, các máy khác vẫn hoạt động bình thường.",
      r"Switch hỏng: toàn bộ các máy nối vào switch mất kết nối – đây là điểm yếu duy nhất của hình sao.",
      r"Giảm rủi ro: dùng switch chất lượng, đặt nơi an toàn, có UPS, chuẩn bị switch dự phòng.",
      r"Vậy hình sao chịu lỗi tốt ở từng máy nhưng phụ thuộc vào thiết bị trung tâm."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 7 (định hướng Khoa học máy tính). Học máy và khoa học dữ liệu", [
  r"Học máy: học có giám sát (phân loại, hồi quy), học không giám sát (phân cụm); dữ liệu huấn luyện, kiểm thử; một số thuật toán đơn giản (k láng giềng gần nhất, k-means).",
  r"Khoa học dữ liệu: khái niệm, quy trình; dữ liệu lớn và đặc trưng 5V.",
  r"Vai trò của máy tính trong khoa học dữ liệu: lưu trữ, tính toán song song, điện toán đám mây, công cụ phân tích.",
  r"Thực hành trích rút thông tin và tri thức từ dữ liệu bằng thống kê mô tả và trực quan hoá.",
 ], [
 U(r"Bài 25. Làm quen với học máy", [
   r"<b>Học máy</b> (Machine Learning) là lĩnh vực của AI nghiên cứu cách để máy tính <b>tự học từ dữ liệu</b>: thay vì lập trình từng quy tắc, ta cung cấp dữ liệu, thuật toán học máy tìm ra quy luật (gọi là <b>mô hình</b>) rồi dùng mô hình dự đoán cho dữ liệu mới. Ví dụ: cho máy hàng nghìn thư đã gắn nhãn “rác”/“không rác” để nó tự học cách lọc thư rác.",
   r"<b>Học có giám sát</b>: dữ liệu huấn luyện có <b>nhãn</b> (đáp án). Hai bài toán chính: <b>phân loại</b> – nhãn là các lớp rời rạc (thư rác/không rác, ảnh chó/mèo, chữ số 0–9); <b>hồi quy</b> – nhãn là số liên tục (dự đoán giá nhà, nhiệt độ ngày mai). <b>Học không giám sát</b>: dữ liệu không có nhãn, máy tự tìm cấu trúc – điển hình là <b>phân cụm</b> (chia khách hàng thành các nhóm có hành vi mua sắm giống nhau). Ngoài ra còn <b>học tăng cường</b>: tác tử học qua thử – sai, nhận thưởng/phạt (robot tập đi, chơi trò chơi).",
   r"Quy trình học có giám sát: thu thập dữ liệu có nhãn → chia thành <b>tập huấn luyện</b> (thường 70–80%) và <b>tập kiểm thử</b> → huấn luyện mô hình → đánh giá trên tập kiểm thử (ví dụ <b>độ chính xác</b> = số dự đoán đúng / tổng số mẫu) → sử dụng. Phải kiểm thử trên dữ liệu mô hình <b>chưa từng thấy</b>; mô hình thuộc lòng dữ liệu huấn luyện nhưng dự đoán kém dữ liệu mới gọi là <b>quá khớp</b>.",
   r"<b>Thuật toán k láng giềng gần nhất (k-NN)</b> cho phân loại: với điểm mới, tính khoảng cách tới mọi điểm huấn luyện (thường dùng khoảng cách Euclid $d = \sqrt{(x_1-x_2)^2 + (y_1-y_2)^2}$), lấy k điểm gần nhất, gán nhãn chiếm đa số. <b>Thuật toán k-means</b> cho phân cụm: chọn k tâm ban đầu; lặp lại: gán mỗi điểm vào cụm có tâm gần nhất, tính lại tâm = trung bình các điểm trong cụm; dừng khi tâm không đổi. <b>Mạng nơ-ron nhân tạo</b> gồm nhiều lớp “nơ-ron” nối nhau, là nền tảng của học sâu (nhận dạng ảnh, giọng nói, mô hình ngôn ngữ lớn).",
  ], S(400, 180,
       L(30, 160, 250, 160, "s"), L(30, 160, 30, 14, "s"), T(244, 176, "x", "t it"), T(20, 22, "y", "t it"),
       C(70, 130, 6, "s f1"), C(90, 145, 6, "s f1"), C(75, 100, 6, "s f1"), C(120, 112, 6, "s f1"), C(118, 82, 6, "s f1"),
       R(175, 85, 11, 11, "s f2"), R(200, 50, 11, 11, "s f2"), R(220, 75, 11, 11, "s f2"), R(225, 30, 11, 11, "s f2"),
       D(145, 95, "dot"), C(145, 95, 42, "s d"), T(145, 84, "?", "t b a"),
       C(276, 40, 6, "s f1"), T(288, 44, "lớp A", "t sm", "start"), R(270, 60, 11, 11, "s f2"), T(288, 70, "lớp B", "t sm", "start"),
       D(276, 92, "dot"), T(288, 96, "điểm mới", "t sm", "start"),
       T(270, 126, "k = 3 láng giềng", "t sm a", "start"), T(270, 142, "gần nhất: 2 A, 1 B", "t sm a", "start"), T(270, 158, "⇒ gán lớp A", "t sm b", "start"),
       cap="Thuật toán k láng giềng gần nhất (k-NN) phân loại một điểm mới"),
  [(r"Xác định loại bài toán học máy", r"Dữ liệu có nhãn? Có → học có giám sát (nhãn là lớp rời rạc → phân loại; nhãn là số → hồi quy). Không → học không giám sát (phân cụm). Học qua thưởng/phạt → học tăng cường.",
    [(r"Xác định loại bài toán: (1) dự đoán điểm thi tốt nghiệp môn Toán từ điểm các bài kiểm tra; (2) phân loại ảnh lá lúa là khoẻ hay bị bệnh từ 5000 ảnh đã gắn nhãn; (3) chia 10 000 khách hàng thành các nhóm có thói quen mua sắm tương tự (chưa biết trước nhóm).", [
      r"(1) Có nhãn là điểm thi – một số thực ⇒ học có giám sát, hồi quy.",
      r"(2) Có nhãn “khoẻ”/“bệnh” rời rạc ⇒ học có giám sát, phân loại.",
      r"(3) Không có nhãn, tự tìm nhóm ⇒ học không giám sát, phân cụm.",
      r"Vậy (1) hồi quy, (2) phân loại, (3) phân cụm."])]),
   (r"Thực hiện thuật toán k-NN bằng tay", r"Tính khoảng cách từ điểm mới tới từng điểm (có thể so sánh bình phương khoảng cách cho nhanh), sắp xếp tăng dần, lấy k điểm đầu, bỏ phiếu đa số.",
    [(r"Dữ liệu (chiều cao cm, cân nặng kg → cỡ áo): A(160, 50) → S; B(165, 55) → S; C(170, 65) → M; D(175, 70) → M; E(172, 68) → M. Dùng k-NN với k = 3 dự đoán cỡ áo cho người (168, 60).", [
      r"Bình phương khoảng cách: A: $8^2 + 10^2 = 164$; B: $3^2 + 5^2 = 34$; C: $2^2 + 5^2 = 29$; D: $7^2 + 10^2 = 149$; E: $4^2 + 8^2 = 80$.",
      r"Sắp xếp tăng dần: C (29), B (34), E (80), D (149), A (164) ⇒ 3 láng giềng gần nhất là C, B, E.",
      r"Nhãn: C → M, B → S, E → M ⇒ M chiếm đa số (2/3).",
      r"Vậy mô hình dự đoán người này mặc cỡ M."])]),
  ]),
 U(r"Bài 26. Làm quen với khoa học dữ liệu", [
   r"<b>Khoa học dữ liệu</b> (Data Science) là lĩnh vực liên ngành kết hợp toán học – thống kê, tin học và hiểu biết chuyên môn để <b>trích rút thông tin, tri thức có giá trị từ dữ liệu</b>, hỗ trợ ra quyết định. Người làm nghề gọi là nhà khoa học dữ liệu, chuyên viên phân tích dữ liệu.",
   r"<b>Quy trình</b>: (1) xác định câu hỏi/vấn đề; (2) <b>thu thập</b> dữ liệu (khảo sát, cảm biến, cơ sở dữ liệu, Internet); (3) <b>làm sạch, tiền xử lí</b> (xử lí giá trị thiếu, sai, trùng lặp, chuẩn hoá định dạng) – thường chiếm nhiều thời gian nhất; (4) <b>khám phá, phân tích</b> (thống kê mô tả, tìm mối liên hệ); (5) <b>xây dựng mô hình</b> (học máy, dự báo); (6) <b>trực quan hoá và truyền đạt</b> kết quả bằng biểu đồ, báo cáo.",
   r"<b>Dữ liệu lớn</b> (Big Data) là tập dữ liệu quá lớn, phức tạp mà công cụ truyền thống khó xử lí, với đặc trưng <b>5V</b>: <b>Volume</b> (khối lượng rất lớn), <b>Velocity</b> (tốc độ sinh ra và cần xử lí nhanh), <b>Variety</b> (đa dạng: bảng, văn bản, ảnh, video, cảm biến), <b>Veracity</b> (độ tin cậy, chính xác cần kiểm chứng), <b>Value</b> (giá trị khai thác được).",
   r"Ứng dụng: thương mại điện tử (gợi ý sản phẩm), y tế (phát hiện dịch bệnh, cá nhân hoá điều trị), giao thông (dự báo ùn tắc), tài chính (phát hiện gian lận), giáo dục (phân tích kết quả học tập để hỗ trợ học sinh), thể thao (phân tích chiến thuật). Lưu ý đạo đức: bảo vệ dữ liệu cá nhân, không phân biệt đối xử.",
  ], S(420, 130, boxes([("Câu hỏi", "vấn đề"), ("Thu thập", "dữ liệu"), ("Làm sạch", "tiền xử lí")], y=8, w=110, gap=16, W=420),
       P([(336, 54), (336, 64), (84, 64)], "s a", False), Ar(84, 64, 84, 76),
       boxes([("Phân tích", "khám phá"), ("Mô hình", "dự báo"), ("Trực quan", "báo cáo")], y=76, w=110, gap=16, W=420), cap="Quy trình khoa học dữ liệu"),
  [(r"Nhận diện các bước của quy trình khoa học dữ liệu", r"Gắn mỗi công việc với bước: lấy dữ liệu → thu thập; sửa lỗi, bỏ trùng, điền thiếu → làm sạch; tính thống kê, tìm quan hệ → phân tích; xây dựng dự đoán → mô hình; vẽ biểu đồ, viết báo cáo → trực quan hoá.",
    [(r"Nhóm học sinh tìm hiểu “thời gian dùng điện thoại có ảnh hưởng tới kết quả học tập không”. Sắp xếp các việc theo quy trình: (a) vẽ biểu đồ phân tán thời gian dùng điện thoại – điểm trung bình; (b) phát phiếu khảo sát 300 bạn; (c) loại phiếu ghi “30 giờ/ngày” và phiếu trùng; (d) tính hệ số tương quan.", [
      r"Thu thập: (b) khảo sát.",
      r"Làm sạch: (c) loại dữ liệu vô lí và trùng lặp.",
      r"Phân tích: (d) tính hệ số tương quan.",
      r"Trực quan hoá: (a) vẽ biểu đồ để trình bày kết quả.",
      r"Vậy thứ tự là (b) → (c) → (d) → (a)."])]),
   (r"Nhận diện đặc trưng 5V của dữ liệu lớn", r"Đọc mô tả, gắn với từng V: khối lượng (Volume), tốc độ (Velocity), đa dạng (Variety), độ tin cậy (Veracity), giá trị (Value).",
    [(r"Mạng xã hội mỗi phút nhận hàng trăm nghìn bài đăng gồm chữ, ảnh, video; nhiều bài chứa tin sai. Những đặc trưng V nào được thể hiện?", [
      r"Hàng trăm nghìn bài mỗi phút ⇒ Velocity (tốc độ) và tích luỹ thành Volume (khối lượng lớn).",
      r"Chữ, ảnh, video ⇒ Variety (đa dạng).",
      r"Có tin sai ⇒ Veracity (cần kiểm chứng độ tin cậy).",
      r"Vậy thể hiện các đặc trưng Volume, Velocity, Variety, Veracity."])]),
  ]),
 U(r"Bài 27. Máy tính và khoa học dữ liệu", [
   r"Máy tính đóng vai trò then chốt trong khoa học dữ liệu: <b>lưu trữ</b> khối dữ liệu khổng lồ (hệ quản trị CSDL, kho dữ liệu, <b>lưu trữ phân tán</b> trên nhiều máy); <b>tính toán</b> nhanh nhờ bộ xử lí nhiều nhân, <b>xử lí song song</b> trên nhiều máy (cụm máy tính), bộ xử lí đồ hoạ GPU cho học sâu; <b>điện toán đám mây</b> cho phép thuê tài nguyên lưu trữ, tính toán theo nhu cầu.",
   r"<b>Xử lí song song</b>: chia công việc lớn thành nhiều phần nhỏ, giao cho nhiều bộ xử lí làm đồng thời rồi tổng hợp kết quả. Nếu công việc chia đều cho p bộ xử lí thì thời gian lí tưởng giảm khoảng p lần (thực tế ít hơn vì tốn thời gian chia việc, truyền dữ liệu, tổng hợp).",
   r"<b>Công cụ</b>: bảng tính (Excel, Google Sheets) cho dữ liệu nhỏ; ngôn ngữ <b>Python</b> với các thư viện <b>pandas</b> (xử lí bảng dữ liệu), <b>NumPy</b> (tính toán số), <b>Matplotlib</b> (vẽ biểu đồ), <b>scikit-learn</b> (học máy); ngôn ngữ R; SQL để truy vấn CSDL; môi trường Jupyter Notebook, Google Colab.",
   r"Ví dụ mã pandas: `import pandas as pd` rồi `df = pd.read_csv('diem.csv')` đọc bảng điểm; `df['Toan'].mean()` tính điểm trung bình môn Toán; `df[df['Toan'] >= 8]` lọc các học sinh có điểm Toán từ 8 trở lên.",
  ], S(400, 170,
       R(20, 60, 90, 40, "s f1", 6), T(65, 78, "Dữ liệu lớn", "t sm b"), T(65, 93, "1 tỉ bản ghi", "t sm"),
       Ar(110, 80, 150, 30), Ar(110, 80, 150, 80), Ar(110, 80, 150, 130),
       dev(190, 30, "Máy 1", w=74, h=28, c="s f2"), dev(190, 80, "Máy 2", w=74, h=28, c="s f2"), dev(190, 130, "Máy 3", w=74, h=28, c="s f2"),
       Ar(227, 30, 280, 80), Ar(227, 80, 280, 80), Ar(227, 130, 280, 80),
       R(282, 60, 100, 40, "s f1", 6), T(332, 78, "Tổng hợp", "t sm b"), T(332, 93, "kết quả", "t sm"),
       T(200, 162, "mỗi máy xử lí 1/3 dữ liệu đồng thời", "t sm g"),
       cap="Xử lí song song: chia dữ liệu cho nhiều máy cùng tính rồi tổng hợp"),
  [(r"Ước lượng thời gian khi xử lí song song", r"Thời gian song song ≈ thời gian tuần tự / số bộ xử lí + thời gian chia và tổng hợp.",
    [(r"Một máy xử lí 1 tỉ bản ghi mất 12 giờ. Nếu chia đều cho 8 máy cùng xử lí, mỗi máy cần thêm 15 phút để nhận dữ liệu và gửi kết quả, thì mất khoảng bao lâu?", [
      r"Phần tính toán của mỗi máy: $12 : 8 = 1{,}5$ giờ = 90 phút.",
      r"Cộng thời gian truyền dữ liệu, tổng hợp: $90 + 15 = 105$ phút.",
      r"Vậy mất khoảng 105 phút (1 giờ 45 phút), nhanh hơn gần 7 lần so với một máy."])]),
   (r"Đọc hiểu mã phân tích dữ liệu bằng pandas", r"Nhớ: `pd.read_csv` đọc tệp; `df['cột']` chọn cột; `.mean()`, `.max()`, `.count()` thống kê; `df[điều kiện]` lọc hàng.",
    [(r"""Bảng `diem.csv` có cột `Ten`, `Toan`, `Tin`. Đoạn mã sau in ra gì? `df = pd.read_csv('diem.csv')
print(df['Tin'].max())
print(len(df[df['Toan'] < 5]))`""", [
      r"Dòng 2 đọc bảng vào biến `df`.",
      r"`df['Tin'].max()` là điểm Tin học cao nhất trong bảng.",
      r"`df[df['Toan'] < 5]` lọc các hàng có điểm Toán dưới 5; `len(...)` đếm số hàng đó.",
      r"Vậy chương trình in điểm Tin cao nhất và số học sinh có điểm Toán dưới 5."])]),
  ]),
 U(r"Bài 28. Thực hành trải nghiệm trích rút thông tin và tri thức", [
   r"<b>Thống kê mô tả</b> tóm tắt dữ liệu: số trung bình (cộng các giá trị chia cho số giá trị), trung vị (giá trị đứng giữa khi sắp xếp), mốt (giá trị xuất hiện nhiều nhất), giá trị lớn nhất, nhỏ nhất, khoảng biến thiên. Trung vị ít bị ảnh hưởng bởi giá trị ngoại lai hơn số trung bình.",
   r"<b>Trực quan hoá</b>: biểu đồ cột (so sánh các nhóm), biểu đồ đường (xu hướng theo thời gian), biểu đồ tròn (tỉ lệ thành phần), biểu đồ phân tán (mối liên hệ giữa hai đại lượng), biểu đồ tần số (histogram – phân bố). Chọn đúng loại biểu đồ giúp phát hiện quy luật nhanh.",
   r"Từ <b>dữ liệu</b> → <b>thông tin</b> (con số tóm tắt, biểu đồ) → <b>tri thức</b> (quy luật, kết luận dùng để ra quyết định). Ví dụ: dữ liệu bán hàng từng ngày → doanh thu theo tháng → tri thức “tháng 9 bán nhiều đồ dùng học tập nhất, cần nhập hàng từ tháng 8”. Khi kết luận cần thận trọng: tương quan chưa chắc là quan hệ nhân quả; mẫu dữ liệu phải đủ lớn và đại diện.",
  ], S(400, 170, bars(40, 140, 320, 110, [35, 48, 42, 80, 60], ["T6", "T7", "T8", "T9", "T10"]), T(200, 166, "Doanh thu đồ dùng học tập (triệu đồng)", "t sm g"), cap="Biểu đồ cột giúp nhận ra tháng 9 có doanh thu cao nhất"),
  [(r"Tính các số đặc trưng và rút ra kết luận", r"Sắp xếp dữ liệu; tính trung bình, trung vị, mốt; so sánh để nhận xét (chú ý giá trị ngoại lai).",
    [(r"Thời gian (phút) tự học mỗi ngày của 9 bạn: 30, 45, 60, 45, 40, 45, 50, 35, 300. Tính trung bình, trung vị, mốt và nhận xét số nào đại diện tốt hơn.", [
      r"Sắp xếp: 30, 35, 40, 45, 45, 45, 50, 60, 300.",
      r"Trung bình: $\dfrac{650}{9} \approx 72{,}2$ phút.",
      r"Trung vị: giá trị thứ 5 là 45 phút; mốt: 45 phút (xuất hiện 3 lần).",
      r"Giá trị 300 là ngoại lai, kéo trung bình lên cao hơn hẳn đa số các bạn.",
      r"Vậy trung bình ≈ 72,2; trung vị = mốt = 45 phút; trung vị đại diện tốt hơn cho nhóm này."])]),
   (r"Chọn biểu đồ phù hợp", r"So sánh nhóm → cột; xu hướng theo thời gian → đường; cơ cấu phần trăm → tròn; quan hệ hai biến → phân tán.",
    [(r"Chọn biểu đồ cho: (1) nhiệt độ trung bình 12 tháng của Hà Nội; (2) tỉ lệ học sinh chọn các khối thi; (3) mối liên hệ giữa số giờ ngủ và điểm kiểm tra của 100 học sinh.", [
      r"(1) Biến đổi theo thời gian ⇒ biểu đồ đường.",
      r"(2) Cơ cấu thành phần của một tổng thể ⇒ biểu đồ tròn.",
      r"(3) Quan hệ giữa hai đại lượng ⇒ biểu đồ phân tán.",
      r"Vậy lần lượt dùng biểu đồ đường, tròn và phân tán."])]),
  ]),
 ]),
# ======================================================================
CH(r"Chủ đề 8 (định hướng Khoa học máy tính). Mô phỏng trong giải quyết vấn đề", [
  r"Mô hình và mô phỏng; lợi ích của mô phỏng bằng máy tính; các bước xây dựng mô phỏng.",
  r"Mô phỏng ngẫu nhiên (Monte Carlo); ứng dụng mô phỏng trong khoa học, kĩ thuật, đào tạo và giáo dục.",
 ], [
 U(r"Bài 29. Mô phỏng trong giải quyết vấn đề", [
   r"<b>Mô hình</b> là sự biểu diễn đơn giản hoá một đối tượng hay hệ thống thực, giữ lại các đặc điểm quan trọng (mô hình vật lí, sơ đồ, công thức toán học). <b>Mô phỏng</b> là cho mô hình “vận hành” trên máy tính để quan sát, dự đoán hành vi của hệ thống thực theo thời gian hoặc trong các điều kiện khác nhau.",
   r"<b>Lợi ích</b>: thử nghiệm điều <b>nguy hiểm</b> (cháy nổ, va chạm ô tô, động đất), <b>tốn kém</b> (thử thiết kế máy bay, cầu), <b>không thể làm thật</b> (va chạm thiên thể, biến đổi khí hậu hàng trăm năm), quá nhanh hoặc quá chậm (phản ứng hoá học, tiến hoá); có thể lặp lại nhiều lần, thay đổi tham số dễ dàng. Ví dụ: dự báo thời tiết, mô phỏng giao thông, buồng lái giả lập đào tạo phi công, thử va chạm ô tô ảo, mô phỏng lây lan dịch bệnh.",
   r"<b>Các bước</b>: (1) xác định vấn đề, mục tiêu; (2) xây dựng mô hình (các đại lượng, quy luật, giả thiết đơn giản hoá); (3) lập trình mô hình; (4) chạy mô phỏng với các bộ tham số; (5) phân tích kết quả, <b>kiểm định</b> mô hình bằng cách so sánh với số liệu thực; (6) sử dụng để dự báo, ra quyết định. Hạn chế: kết quả chỉ đúng trong phạm vi giả thiết của mô hình.",
   r"<b>Mô phỏng ngẫu nhiên (Monte Carlo)</b>: dùng số ngẫu nhiên lặp lại rất nhiều lần để ước lượng xác suất hay đại lượng. Ví dụ ước lượng $\pi$: gieo ngẫu nhiên N điểm trong hình vuông cạnh 1, đếm số điểm M nằm trong phần tư hình tròn bán kính 1 ($x^2 + y^2 \le 1$); tỉ lệ $\dfrac{M}{N} \approx \dfrac{\pi}{4}$ nên $\pi \approx \dfrac{4M}{N}$. N càng lớn ước lượng càng chính xác.",
  ], S(400, 180,
       R(30, 20, 140, 140, "s"), arc(30, 160, 140, 0, 90, "s a"),
       D(60, 140), D(90, 110), D(120, 80), D(50, 60), D(140, 130), D(100, 50), D(150, 40), D(160, 30), D(80, 150),
       T(30, 174, "0", "t sm"), T(170, 174, "1", "t sm"), T(20, 24, "1", "t sm"),
       T(285, 50, "Điểm trong phần tư", "t sm"), T(285, 66, "hình tròn: M", "t sm"), T(285, 92, "Tổng số điểm: N", "t sm"),
       T(285, 126, r"$\pi \approx \dfrac{4M}{N}$", "t a"),
       cap="Mô phỏng Monte Carlo ước lượng số π"),
  [(r"Ước lượng bằng mô phỏng Monte Carlo", r"Đếm số lần sự kiện xảy ra trong N lần thử ngẫu nhiên; xác suất ≈ tỉ lệ; suy ra đại lượng cần tìm.",
    [(r"Gieo ngẫu nhiên 10 000 điểm trong hình vuông $[0;1] \times [0;1]$, có 7 852 điểm thoả $x^2 + y^2 \le 1$. Ước lượng $\pi$.", [
      r"Tỉ lệ $\dfrac{M}{N} = \dfrac{7852}{10000} = 0{,}7852 \approx \dfrac{\pi}{4}$.",
      r"$\pi \approx 4 \times 0{,}7852 = 3{,}1408$.",
      r"Vậy ước lượng $\pi \approx 3{,}14$ (giá trị đúng $3{,}14159\ldots$; tăng N sẽ chính xác hơn)."])]),
   (r"Viết chương trình mô phỏng đơn giản", r"Dùng thư viện `random` của Python, lặp N lần, đếm số lần sự kiện xảy ra, tính tỉ lệ.",
    [(r"Viết chương trình Python mô phỏng tung đồng thời hai con xúc xắc 100 000 lần để ước lượng xác suất tổng hai mặt bằng 7.", [
      r"""Mã: `import random
N = 100000; dem = 0
for i in range(N):
    if random.randint(1, 6) + random.randint(1, 6) == 7:
        dem += 1
print(dem / N)`""",
      r"Lí thuyết: có 6 cặp cho tổng 7 trong 36 cặp ⇒ xác suất $\dfrac{6}{36} = \dfrac{1}{6} \approx 0{,}167$.",
      r"Vậy chương trình in giá trị xấp xỉ 0,167, gần với xác suất lí thuyết $\dfrac{1}{6}$."])]),
  ]),
 U(r"Bài 30. Ứng dụng mô phỏng trong giáo dục", [
   r"Phần mềm mô phỏng giúp học sinh <b>quan sát hiện tượng khó thấy</b> (chuyển động phân tử, dòng điện, sóng), <b>làm thí nghiệm ảo</b> an toàn, không tốn hoá chất, thiết bị, có thể thay đổi tham số và lặp lại nhiều lần, từ đó tự khám phá quy luật.",
   r"Ví dụ: <b>PhET Interactive Simulations</b> (Đại học Colorado, miễn phí) mô phỏng vật lí, hoá học, sinh học, toán (mạch điện, con lắc, cân bằng phương trình hoá học, chọn lọc tự nhiên); <b>GeoGebra</b> mô phỏng hình học động, đồ thị hàm số; phòng thí nghiệm ảo hoá học; mô hình 3D cơ thể người, hệ Mặt Trời; phần mềm học lái xe, buồng lái giả lập; trò chơi mô phỏng quản lí kinh tế, thành phố.",
   r"Cách khai thác hiệu quả: xác định mục tiêu (quy luật cần tìm); dự đoán trước kết quả; thay đổi <b>một tham số</b> mỗi lần, giữ nguyên các tham số khác; ghi chép số liệu thành bảng; rút ra kết luận và đối chiếu với lí thuyết, thực tế. Lưu ý: mô phỏng là mô hình đơn giản hoá, không thay thế hoàn toàn thí nghiệm thật.",
  ], S(400, 170,
       L(80, 20, 300, 20, "s"), L(190, 20, 230, 120, "s"), C(230, 126, 10, "s f1"), L(190, 20, 190, 130, "s d"),
       arc(190, 20, 40, -90, -68, "s a"), T(199, 80, "α", "t it a"), T(220, 62, "ℓ", "t it", "start"),
       table(30, 136, [["ℓ (m)", "0,25", "0,5", "1,0"], ["T (s)", "1,0", "1,4", "2,0"]], [60, 50, 50, 50], rh=16),
       T(330, 60, "Thay đổi ℓ,", "t sm"), T(330, 76, "giữ nguyên α", "t sm"), T(330, 92, "và khối lượng", "t sm"),
       cap="Mô phỏng con lắc đơn: thay đổi một tham số, ghi số liệu thành bảng"),
  [(r"Thiết kế hoạt động học với phần mềm mô phỏng", r"Nêu câu hỏi cần trả lời → chọn tham số thay đổi và tham số giữ nguyên → ghi bảng số liệu → nhận xét quy luật → đối chiếu lí thuyết.",
    [(r"Dùng mô phỏng con lắc đơn, đo được chu kì T ứng với chiều dài ℓ: 0,25 m → 1,0 s; 1,0 m → 2,0 s (giữ nguyên biên độ nhỏ, khối lượng). Khi ℓ tăng 4 lần thì T thay đổi thế nào? Dự đoán T khi ℓ = 4 m.", [
      r"Khi ℓ tăng từ 0,25 m lên 1 m (gấp 4 lần), T tăng từ 1,0 s lên 2,0 s (gấp 2 lần) ⇒ T tỉ lệ với $\sqrt{\ell}$.",
      r"Phù hợp công thức lí thuyết $T = 2\pi\sqrt{\dfrac{\ell}{g}}$.",
      r"ℓ = 4 m gấp 4 lần 1 m ⇒ T ≈ $2 \times 2{,}0 = 4{,}0$ s.",
      r"Vậy chiều dài tăng 4 lần thì chu kì tăng 2 lần; với ℓ = 4 m, T ≈ 4,0 s."])]),
   (r"Đánh giá ưu, nhược điểm của mô phỏng", r"Ưu: an toàn, rẻ, lặp lại, quan sát được điều khó thấy. Nhược: đơn giản hoá, phụ thuộc giả thiết của mô hình, thiếu kĩ năng thao tác thật.",
    [(r"Có nên thay hoàn toàn thí nghiệm thật về điện phân dung dịch bằng phòng thí nghiệm ảo không?", [
      r"Ưu điểm của thí nghiệm ảo: an toàn với hoá chất, tiết kiệm, có thể lặp lại, quan sát được chuyển động của ion.",
      r"Hạn chế: học sinh không rèn kĩ năng thao tác dụng cụ, không gặp sai số thực tế; mô hình có thể bỏ qua một số yếu tố.",
      r"Vậy không nên thay hoàn toàn; nên kết hợp: dùng mô phỏng để chuẩn bị, giải thích và thí nghiệm thật để rèn kĩ năng."])]),
  ]),
 ]),
]

# ---- đổi `mã` thành <code> đã thoát kí tự; trong mã, dấu ' hiển thị thành " ----
def _code(m):
    s = m.group(1).strip("\n")
    if "\n" in s:
        first, rest = (s.split("\n", 1) + [""])[:2]
        s = first + "\n" + _tw.dedent(rest)
    out = []
    for l in s.split("\n"):
        n = len(l) - len(l.lstrip(" "))
        out.append("&nbsp;" * n + _esc(l.lstrip(" ").replace("'", '"')))
    return "<code>" + "<br>".join(out) + "</code>"

def _fix(o):
    if isinstance(o, str): return o if o.startswith("<svg") else _re.sub(r"`([^`]+)`", _code, o)
    if isinstance(o, list): return [_fix(x) for x in o]
    if isinstance(o, tuple): return tuple(_fix(x) for x in o)
    if isinstance(o, dict): return {k: _fix(v) for k, v in o.items()}
    return o

G12 = _fix(G12)
G = {"12": G12}
