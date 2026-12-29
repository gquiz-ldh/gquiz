# Sổ tay Khoa học tự nhiên 7 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Khoa học tự nhiên"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def atom(cx, cy, shells, lab=""):
    """Mô hình Rutherford–Bohr: shells = số electron mỗi lớp."""
    out = C(cx, cy, 13, "s f1") + T(cx, cy + 4, lab, "t sm b")
    for i, n in enumerate(shells):
        r = 26 + i * 18; out += C(cx, cy, r, "s thin")
        for k in range(n):
            a = 2 * math.pi * k / n - math.pi / 2
            out += D(cx + r * math.cos(a), cy + r * math.sin(a))
    return out

def leaf(x, y, w, h, c="s f2"):
    return E(x, y, w, h, c) + L(x - w, y, x + w, y, "s thin")

G7 = [
CH(r"Mở đầu. Phương pháp và kĩ năng học tập môn Khoa học tự nhiên", [
  r"Phương pháp tìm hiểu tự nhiên gồm 5 bước: <b>đề xuất vấn đề → đưa ra dự đoán → lập kế hoạch kiểm tra → thực hiện kế hoạch → viết báo cáo</b>.",
  r"Các kĩ năng: quan sát, phân loại, liên kết, đo, dự báo; dùng đồng hồ đo thời gian hiện số và cổng quang điện.",
 ], [
 U(r"Phương pháp và kĩ năng học tập môn KHTN", [
   r"<b>Phương pháp tìm hiểu tự nhiên</b> là cách thức tìm hiểu các sự vật, hiện tượng trong tự nhiên và đời sống, chứng minh được các vấn đề bằng các dẫn chứng khoa học.",
   r"5 bước: (1) <b>Đề xuất vấn đề</b> cần tìm hiểu; (2) <b>Đưa ra dự đoán</b> khoa học; (3) <b>Lập kế hoạch</b> kiểm tra dự đoán; (4) <b>Thực hiện kế hoạch</b>; (5) <b>Viết báo cáo</b>, thảo luận và trình bày.",
   r"Kĩ năng: <b>quan sát, phân loại</b> (chỉ ra đặc điểm giống, khác); <b>liên kết</b> (tìm mối liên hệ); <b>đo</b> (dùng dụng cụ, đọc kết quả); <b>dự báo</b> (dựa vào dữ liệu để đoán điều sắp xảy ra).",
   r"<b>Đồng hồ đo thời gian hiện số</b> kết hợp <b>cổng quang điện</b> đo được khoảng thời gian rất ngắn (đến 0,001 s): vật chắn tia sáng ở cổng A thì đồng hồ bắt đầu đếm, chắn cổng B thì dừng.",
  ], S(400, 110, R(10, 35, 66, 40, "s f1", 8), T(43, 52, "Đề xuất", "t sm"), T(43, 66, "vấn đề", "t sm"),
      Ar(76, 55, 88, 55), R(88, 35, 66, 40, "s f1", 8), T(121, 59, "Dự đoán", "t sm"),
      Ar(154, 55, 166, 55), R(166, 35, 66, 40, "s f1", 8), T(199, 52, "Lập", "t sm"), T(199, 66, "kế hoạch", "t sm"),
      Ar(232, 55, 244, 55), R(244, 35, 66, 40, "s f1", 8), T(277, 52, "Thực hiện", "t sm"), T(277, 66, "kế hoạch", "t sm"),
      Ar(310, 55, 322, 55), R(322, 35, 70, 40, "s f2", 8), T(357, 52, "Viết", "t sm"), T(357, 66, "báo cáo", "t sm"),
      T(200, 100, "5 bước của phương pháp tìm hiểu tự nhiên", "t sm it"), cap="Các bước của phương pháp tìm hiểu tự nhiên"),
  [(r"Sắp xếp các bước của phương pháp tìm hiểu tự nhiên", r"Nhận ra mỗi hoạt động thuộc bước nào: câu hỏi → vấn đề; câu trả lời có thể đúng → dự đoán; thiết kế thí nghiệm → kế hoạch; làm thí nghiệm → thực hiện; ghi lại, trình bày → báo cáo.",
    [(r"Bạn An thắc mắc: “Muối tan nhanh hơn trong nước nóng hay nước lạnh?”. An đoán là nước nóng, rồi chuẩn bị 2 cốc nước, mỗi cốc cho 1 thìa muối, khuấy như nhau và đo thời gian tan. Hãy chỉ ra các bước An đã làm.", [
      r"Câu hỏi “Muối tan nhanh hơn trong nước nóng hay lạnh?” là bước (1) đề xuất vấn đề.",
      r"“Nước nóng làm muối tan nhanh hơn” là bước (2) đưa ra dự đoán.",
      r"Chuẩn bị 2 cốc nước khác nhiệt độ, cùng lượng muối, khuấy như nhau là bước (3) lập kế hoạch kiểm tra (chỉ thay đổi một yếu tố là nhiệt độ).",
      r"Đo thời gian tan rồi ghi lại, so sánh là bước (4) thực hiện kế hoạch; sau đó An cần (5) viết báo cáo, kết luận.",
      r"Vậy An đã thực hiện các bước 1 → 2 → 3 → 4 và cần làm tiếp bước 5 là viết báo cáo."])]),
   (r"Chọn chế độ đo của đồng hồ hiện số", r"Vật đi qua 1 cổng: chọn chế độ A (hoặc B) — đo thời gian vật chắn cổng. Vật đi từ cổng này đến cổng kia: chọn chế độ A ↔ B.",
    [(r"Muốn đo thời gian viên bi lăn từ cổng quang điện thứ nhất đến cổng thứ hai, cần cắm và chọn chế độ đo như thế nào?", [
      r"Cắm cổng quang điện thứ nhất vào ổ A, cổng thứ hai vào ổ B của đồng hồ.",
      r"Chọn chế độ đo A ↔ B: đồng hồ bắt đầu đếm khi bi chắn tia sáng ở cổng A, dừng khi bi chắn tia sáng ở cổng B.",
      r"Nhấn nút Reset đưa số về 0 trước mỗi lần đo.",
      r"Vậy dùng chế độ A ↔ B với hai cổng cắm vào ổ A và ổ B."])]),
  ]),
 ]),
CH(r"Chương I. Nguyên tử. Sơ lược về bảng tuần hoàn các nguyên tố hoá học", [
  r"Nguyên tử gồm <b>hạt nhân</b> (proton $p$ mang điện dương, neutron $n$ không mang điện) và <b>vỏ nguyên tử</b> (electron $e$ mang điện âm); nguyên tử trung hoà điện: số $p$ = số $e$.",
  r"Nguyên tố hoá học là tập hợp các nguyên tử cùng số proton; bảng tuần hoàn xếp theo chiều tăng dần điện tích hạt nhân.",
 ], [
 U(r"Nguyên tử", [
   r"<b>Nguyên tử</b> là hạt vô cùng nhỏ, trung hoà về điện, tạo nên các chất.",
   r"Mô hình Rutherford – Bohr: nguyên tử có <b>hạt nhân</b> mang điện dương ở tâm, các <b>electron</b> mang điện âm chuyển động quanh hạt nhân theo từng <b>lớp</b>.",
   r"Hạt nhân gồm <b>proton</b> (điện tích $+1$, khối lượng ≈ 1 amu) và <b>neutron</b> (không mang điện, khối lượng ≈ 1 amu). <b>Electron</b> có điện tích $-1$, khối lượng ≈ 0,00055 amu (rất nhỏ).",
   r"Nguyên tử trung hoà điện nên <b>số $p$ = số $e$</b>. Khối lượng nguyên tử ≈ số $p$ + số $n$ (amu) vì khối lượng electron không đáng kể.",
   r"Các lớp electron: lớp 1 chứa tối đa <b>2</b> electron; lớp 2 chứa tối đa <b>8</b> electron; với 20 nguyên tố đầu, lớp 3 chứa tối đa 8 electron.",
  ], S(400, 170, atom(95, 85, [2, 6], "+8"), T(95, 165, "Nguyên tử oxygen (8p, 8e)", "t sm"),
      atom(285, 85, [2, 8, 1], "+11"), T(285, 165, "Nguyên tử sodium (11p, 11e)", "t sm"), cap="Mô hình nguyên tử oxygen và sodium"),
  [(r"Tính số hạt và khối lượng nguyên tử", r"Số $e$ = số $p$. Khối lượng nguyên tử ≈ số $p$ + số $n$ (amu). Tổng số hạt = $p+n+e = 2p+n$.",
    [(r"Nguyên tử aluminium có 13 proton và 14 neutron. Tính số electron, khối lượng nguyên tử và tổng số hạt.", [
      r"Nguyên tử trung hoà điện nên số $e$ = số $p$ = $13$.",
      r"Khối lượng nguyên tử ≈ $13+14=27$ amu.",
      r"Tổng số hạt = $p+n+e=13+14+13=40$.",
      r"Vậy aluminium có 13 electron, khối lượng ≈ 27 amu và 40 hạt."]),
     (r"Nguyên tử X có tổng số hạt là 28, trong đó số hạt không mang điện là 10. Tìm số proton của X.", [
      r"Hạt không mang điện là neutron: $n=10$.",
      r"Tổng số hạt: $2p+n=28 \Rightarrow 2p=18 \Rightarrow p=9$.",
      r"Vậy X có 9 proton (là nguyên tố fluorine)."])]),
   (r"Vẽ sơ đồ sắp xếp electron", r"Xếp electron lần lượt từ lớp trong ra lớp ngoài: lớp 1 tối đa 2, lớp 2 tối đa 8, lớp 3 tối đa 8 (với 20 nguyên tố đầu).",
    [(r"Nguyên tử magnesium có 12 proton. Hãy cho biết số lớp electron và số electron lớp ngoài cùng.", [
      r"Số $e$ = số $p$ = 12.",
      r"Lớp 1: 2 electron; lớp 2: 8 electron; còn lại $12-2-8=2$ electron ở lớp 3.",
      r"Vậy magnesium có 3 lớp electron, lớp ngoài cùng có 2 electron."])]),
  ]),
 U(r"Nguyên tố hoá học", [
   r"<b>Nguyên tố hoá học</b> là tập hợp những nguyên tử cùng loại, có <b>cùng số proton</b> trong hạt nhân. Số proton là số đặc trưng của một nguyên tố.",
   r"Hiện nay đã biết 118 nguyên tố; có 98 nguyên tố tự nhiên. Trong vỏ Trái Đất nhiều nhất là oxygen, silicon, aluminium, iron.",
   r"Mỗi nguyên tố có <b>tên gọi</b> (theo IUPAC) và <b>kí hiệu hoá học</b>: 1 hoặc 2 chữ cái, chữ đầu viết hoa, chữ sau viết thường. Ví dụ: H, O, C, Na, Cl, Fe, Ca.",
   r"Nguyên tố thiết yếu cho cơ thể: O, C, H, N, Ca, P…; vi lượng: Fe, I, Zn…",
  ], S(400, 120, table(20, 15, [["Tên", "Kí hiệu", "Số p"], ["Hydrogen", "H", "1"], ["Carbon", "C", "6"], ["Sodium", "Na", "11"]], [110, 90, 80], 24),
      R(320, 30, 66, 66, "s f1", 6), T(332, 46, "11", "t sm", "start"), T(353, 76, "Na", "t b"), T(353, 91, "Sodium", "t sm"), cap="Tên, kí hiệu và số proton của một số nguyên tố"),
  [(r"Xác định nguyên tố từ số proton", r"Hai nguyên tử thuộc cùng một nguyên tố khi và chỉ khi có cùng số proton (số neutron có thể khác).",
    [(r"Cho các nguyên tử: X (6p, 6n), Y (6p, 8n), Z (7p, 7n). Những nguyên tử nào thuộc cùng một nguyên tố?", [
      r"X và Y đều có 6 proton ⇒ cùng một nguyên tố (carbon).",
      r"Z có 7 proton, khác X và Y ⇒ thuộc nguyên tố khác (nitrogen).",
      r"Vậy X và Y thuộc cùng nguyên tố carbon."])]),
   (r"Viết đúng kí hiệu hoá học", r"Chữ cái đầu viết in hoa, chữ cái thứ hai (nếu có) viết thường, viết nhỏ hơn.",
    [(r"Các kí hiệu sau viết đúng hay sai, sửa lại nếu sai: na, CL, Fe, cA.", [
      r"“na” sai (chữ đầu phải hoa) ⇒ sửa thành Na.",
      r"“CL” sai (chữ thứ hai phải thường) ⇒ Cl.",
      r"“Fe” đúng. “cA” sai ⇒ Ca.",
      r"Vậy viết đúng là Na, Cl, Fe, Ca."])]),
  ]),
 U(r"Sơ lược về bảng tuần hoàn các nguyên tố hoá học", [
   r"Nguyên tắc sắp xếp: theo chiều <b>tăng dần điện tích hạt nhân</b>; các nguyên tố cùng <b>số lớp electron</b> xếp cùng hàng; có <b>tính chất hoá học tương tự</b> xếp cùng cột.",
   r"<b>Ô nguyên tố</b> cho biết: số hiệu nguyên tử (= số $p$ = số $e$), kí hiệu, tên, khối lượng nguyên tử.",
   r"<b>Chu kì</b> là dãy nguyên tố cùng số lớp electron (số thứ tự chu kì = số lớp electron); có 7 chu kì.",
   r"<b>Nhóm</b> là tập hợp các nguyên tố cùng cột, tính chất tương tự; với nhóm A, số thứ tự nhóm = số electron lớp ngoài cùng.",
   r"Phân loại: <b>kim loại</b> (đa số, ở bên trái và giữa), <b>phi kim</b> (bên phải), <b>khí hiếm</b> (nhóm VIIIA).",
  ], S(400, 140, *[R(20 + 40 * i, 20 + 30 * j, 40, 30, "s thin" + (" f1" if i < 2 else (" f2" if i < 7 else ""))) for j in range(3) for i in range(8)],
      T(40, 40, "H", "t sm"), T(320, 40, "He", "t sm"), T(40, 70, "Li", "t sm"), T(80, 70, "Be", "t sm"), T(240, 70, "O", "t sm"), T(40, 100, "Na", "t sm"), T(80, 100, "Mg", "t sm"), T(280, 100, "Cl", "t sm"),
      T(200, 132, "3 chu kì đầu · cột = nhóm, hàng = chu kì", "t sm it"), cap="Ba chu kì đầu của bảng tuần hoàn (rút gọn)"),
  [(r"Xác định vị trí nguyên tố trong bảng tuần hoàn", r"Viết sơ đồ electron: số lớp electron = số thứ tự chu kì; số electron lớp ngoài cùng = số thứ tự nhóm A.",
    [(r"Nguyên tố X có số hiệu nguyên tử 17. Xác định chu kì, nhóm và cho biết X là kim loại hay phi kim.", [
      r"X có 17 electron, sắp xếp: lớp 1 có 2, lớp 2 có 8, lớp 3 có 7.",
      r"Có 3 lớp electron ⇒ chu kì 3.",
      r"Lớp ngoài cùng có 7 electron ⇒ nhóm VIIA (nhóm halogen).",
      r"Vậy X (chlorine) ở chu kì 3, nhóm VIIA và là phi kim."])]),
  ]),
 ]),
CH(r"Chương II. Phân tử. Liên kết hoá học", [
  r"Phân tử là hạt đại diện cho chất; đơn chất do 1 nguyên tố tạo nên, hợp chất do từ 2 nguyên tố trở lên tạo nên.",
  r"Liên kết ion (cho – nhận electron) và liên kết cộng hoá trị (dùng chung electron); hoá trị dùng để lập công thức hoá học.",
 ], [
 U(r"Phân tử – Đơn chất – Hợp chất", [
   r"<b>Phân tử</b> là hạt đại diện cho chất, gồm một số nguyên tử liên kết với nhau và thể hiện đầy đủ tính chất hoá học của chất.",
   r"<b>Khối lượng phân tử</b> (amu) = tổng khối lượng các nguyên tử trong phân tử.",
   r"<b>Đơn chất</b> là chất được tạo nên từ <b>một nguyên tố</b>: kim loại (Fe, Cu), phi kim ($\mathrm{O_2}$, $\mathrm{H_2}$, S), khí hiếm (He, Ne).",
   r"<b>Hợp chất</b> là chất được tạo nên từ <b>hai hay nhiều nguyên tố</b>: nước $\mathrm{H_2O}$, muối ăn NaCl, khí carbon dioxide $\mathrm{CO_2}$.",
  ], S(400, 120, C(60, 55, 20, "s f1"), C(95, 55, 20, "s f1"), T(60, 60, "O", "t sm"), T(95, 60, "O", "t sm"), T(78, 105, "Đơn chất O₂", "t sm"),
      C(225, 60, 22, "s f1"), C(195, 38, 13, "s f2"), C(255, 38, 13, "s f2"), T(225, 65, "O", "t sm"), T(195, 42, "H", "t sm"), T(255, 42, "H", "t sm"), T(225, 105, "Hợp chất H₂O", "t sm"),
      C(330, 60, 18, "s f2"), C(358, 60, 14, "s f1"), C(302, 60, 14, "s f1"), T(330, 65, "C", "t sm"), T(358, 64, "O", "t sm"), T(302, 64, "O", "t sm"), T(330, 105, "Hợp chất CO₂", "t sm"), cap="Mô hình phân tử đơn chất và hợp chất"),
  [(r"Tính khối lượng phân tử", r"Khối lượng phân tử = tổng (khối lượng nguyên tử × số nguyên tử) của từng nguyên tố.",
    [(r"Tính khối lượng phân tử của $\mathrm{CO_2}$ và $\mathrm{H_2SO_4}$ (C = 12, O = 16, H = 1, S = 32).", [
      r"$\mathrm{CO_2}$: $12+2\cdot16=44$ amu.",
      r"$\mathrm{H_2SO_4}$: $2\cdot1+32+4\cdot16=98$ amu.",
      r"Vậy khối lượng phân tử của $\mathrm{CO_2}$ là 44 amu, của $\mathrm{H_2SO_4}$ là 98 amu."])]),
   (r"Phân biệt đơn chất, hợp chất", r"Đếm số nguyên tố (số loại kí hiệu) trong công thức: 1 nguyên tố → đơn chất; từ 2 trở lên → hợp chất.",
    [(r"Trong các chất $\mathrm{N_2}$, NaCl, Cu, $\mathrm{CH_4}$, $\mathrm{O_3}$, chất nào là đơn chất, chất nào là hợp chất?", [
      r"$\mathrm{N_2}$, Cu, $\mathrm{O_3}$ chỉ có một nguyên tố ⇒ đơn chất.",
      r"NaCl (Na, Cl) và $\mathrm{CH_4}$ (C, H) có hai nguyên tố ⇒ hợp chất.",
      r"Vậy đơn chất: $\mathrm{N_2}$, Cu, $\mathrm{O_3}$; hợp chất: NaCl, $\mathrm{CH_4}$."])]),
  ]),
 U(r"Giới thiệu về liên kết hoá học", [
   r"Các nguyên tử khí hiếm có lớp electron ngoài cùng bền vững (8 electron, riêng He có 2). Nguyên tử các nguyên tố khác liên kết với nhau để đạt cấu trúc bền như khí hiếm.",
   r"<b>Liên kết ion</b>: hình thành do lực hút giữa các ion trái dấu. Kim loại <b>nhường</b> electron thành ion dương, phi kim <b>nhận</b> electron thành ion âm. Ví dụ: NaCl gồm $\mathrm{Na^+}$ và $\mathrm{Cl^-}$.",
   r"<b>Liên kết cộng hoá trị</b>: hình thành do các nguyên tử <b>dùng chung</b> một hay nhiều cặp electron (thường giữa các phi kim). Ví dụ: $\mathrm{H_2}$, $\mathrm{H_2O}$, $\mathrm{CO_2}$.",
   r"Chất ion (muối ăn) thường ở thể rắn, nhiệt độ nóng chảy cao, tan trong nước tạo dung dịch dẫn điện. Chất cộng hoá trị có thể ở thể rắn, lỏng, khí; nóng chảy, sôi ở nhiệt độ thấp hơn.",
  ], S(400, 120, C(70, 55, 30, "s f1"), T(70, 60, "Na", "t b"), Ar(105, 55, 170, 55), T(137, 45, "1e", "t sm a"), C(205, 55, 30, "s f2"), T(205, 60, "Cl", "t b"),
      T(285, 50, "Na⁺  Cl⁻", "t b"), T(285, 72, "hút nhau", "t sm"), T(200, 108, "Liên kết ion: Na nhường 1 electron cho Cl", "t sm it"), cap="Sự hình thành liên kết ion trong NaCl"),
  [(r"Xác định loại liên kết trong chất", r"Kim loại + phi kim → thường là liên kết ion. Phi kim + phi kim → liên kết cộng hoá trị.",
    [(r"Xác định loại liên kết trong các chất: KCl, $\mathrm{H_2O}$, MgO, $\mathrm{CH_4}$.", [
      r"KCl: K là kim loại, Cl là phi kim ⇒ liên kết ion.",
      r"MgO: Mg là kim loại, O là phi kim ⇒ liên kết ion.",
      r"$\mathrm{H_2O}$ (H, O) và $\mathrm{CH_4}$ (C, H) đều gồm các phi kim ⇒ liên kết cộng hoá trị.",
      r"Vậy KCl, MgO có liên kết ion; $\mathrm{H_2O}$, $\mathrm{CH_4}$ có liên kết cộng hoá trị."])]),
   (r"Mô tả sự tạo thành ion", r"Kim loại có 1, 2, 3 electron lớp ngoài cùng thì nhường hết, tạo ion dương $+1, +2, +3$. Phi kim có 5, 6, 7 electron lớp ngoài cùng thì nhận thêm cho đủ 8, tạo ion âm.",
    [(r"Nguyên tử Mg (12p) và O (8p) tạo thành ion như thế nào?", [
      r"Mg: 2, 8, 2 ⇒ nhường 2 electron lớp ngoài cùng, tạo ion $\mathrm{Mg^{2+}}$ (giống khí hiếm Ne).",
      r"O: 2, 6 ⇒ nhận 2 electron, tạo ion $\mathrm{O^{2-}}$ (giống Ne).",
      r"Vậy Mg tạo $\mathrm{Mg^{2+}}$, O tạo $\mathrm{O^{2-}}$; hai ion hút nhau tạo liên kết ion trong MgO."])]),
  ]),
 U(r"Hoá trị và công thức hoá học", [
   r"<b>Hoá trị</b> là con số biểu thị khả năng liên kết của nguyên tử nguyên tố này với nguyên tử nguyên tố khác. Lấy hoá trị của H là I, của O là II làm đơn vị.",
   r"<b>Quy tắc hoá trị</b>: trong hợp chất $\mathrm{A_xB_y}$ (A hoá trị $a$, B hoá trị $b$): $x\cdot a=y\cdot b$.",
   r"<b>Công thức hoá học</b> gồm kí hiệu các nguyên tố và chỉ số ở chân. Công thức cho biết: nguyên tố tạo nên chất, số nguyên tử mỗi nguyên tố, khối lượng phân tử.",
   r"<b>Phần trăm khối lượng</b> nguyên tố trong hợp chất: $\%A=\dfrac{x\cdot M_A}{M}\cdot100\%$.",
  ], S(400, 110, T(120, 55, "$\\overset{a}{\\mathrm{A}}_x\\overset{b}{\\mathrm{B}}_y$", "t b"),
      Ar(160, 50, 230, 50), T(310, 55, "$x\\cdot a=y\\cdot b$", "t b a"), T(200, 95, "Quy tắc hoá trị: lập công thức bằng cách chéo hoá trị", "t sm it"), cap="Quy tắc hoá trị"),
  [(r"Tính hoá trị của một nguyên tố", r"Áp dụng $x\cdot a=y\cdot b$ với hoá trị đã biết của nguyên tố kia (O là II, H là I).",
    [(r"Tính hoá trị của Fe trong $\mathrm{Fe_2O_3}$.", [
      r"Gọi hoá trị của Fe là $a$; O có hoá trị II.",
      r"Theo quy tắc hoá trị: $2\cdot a=3\cdot\mathrm{II}=6 \Rightarrow a=3$.",
      r"Vậy Fe có hoá trị III trong $\mathrm{Fe_2O_3}$."])]),
   (r"Lập công thức hoá học theo hoá trị", r"Viết $\mathrm{A_xB_y}$ → lập tỉ lệ $\dfrac{x}{y}=\dfrac{b}{a}$ (tối giản) → chọn $x=b$, $y=a$ (sau khi rút gọn).",
    [(r"Lập công thức hoá học của hợp chất tạo bởi Al (III) và O (II); tính phần trăm khối lượng Al (Al = 27, O = 16).", [
      r"Gọi công thức $\mathrm{Al_xO_y}$. Theo quy tắc hoá trị: $x\cdot3=y\cdot2 \Rightarrow \dfrac{x}{y}=\dfrac{2}{3}$.",
      r"Chọn $x=2$, $y=3$: công thức $\mathrm{Al_2O_3}$.",
      r"Khối lượng phân tử: $2\cdot27+3\cdot16=102$ amu.",
      r"$\%\mathrm{Al}=\dfrac{54}{102}\cdot100\%\approx52{,}9\%$.",
      r"Vậy công thức là $\mathrm{Al_2O_3}$, Al chiếm khoảng 52,9% khối lượng."])]),
  ]),
 ]),
CH(r"Chương III. Tốc độ", [
  r"Tốc độ $v=\dfrac{s}{t}$; đơn vị m/s, km/h ($1\ \mathrm{m/s}=3{,}6\ \mathrm{km/h}$).",
  r"Đồ thị quãng đường – thời gian của chuyển động có tốc độ không đổi là đoạn thẳng; tuân thủ tốc độ giới hạn và khoảng cách an toàn.",
 ], [
 U(r"Tốc độ chuyển động", [
   r"<b>Tốc độ</b> đặc trưng cho mức độ nhanh hay chậm của chuyển động, được xác định bằng quãng đường đi được trong một đơn vị thời gian.",
   r"Công thức: $v=\dfrac{s}{t}$, trong đó $s$ là quãng đường, $t$ là thời gian. Suy ra $s=v\cdot t$, $t=\dfrac{s}{v}$.",
   r"Đơn vị: m/s, km/h. Đổi: $1\ \mathrm{m/s}=3{,}6\ \mathrm{km/h}$; $1\ \mathrm{km/h}=\dfrac{1}{3{,}6}\ \mathrm{m/s}$.",
   r"So sánh nhanh chậm: cùng quãng đường, ai mất ít thời gian hơn thì nhanh hơn; cùng thời gian, ai đi được quãng đường dài hơn thì nhanh hơn.",
  ], S(400, 100, L(30, 60, 370, 60, "s"), C(60, 60, 6, "s f1"), C(330, 60, 6, "s f1"), T(60, 85, "A", "t"), T(330, 85, "B", "t"),
      Ar(80, 40, 310, 40), T(195, 32, "quãng đường s, thời gian t", "t sm"), T(195, 90, "$v=\\dfrac{s}{t}$", "t b a"), cap="Tốc độ là quãng đường đi được trong một đơn vị thời gian"),
  [(r"Tính tốc độ, quãng đường, thời gian", r"Đổi đơn vị cho thống nhất (km với h, m với s) rồi dùng $v=\dfrac{s}{t}$, $s=vt$, $t=\dfrac{s}{v}$.",
    [(r"Một bạn đi xe đạp được 6 km trong 20 phút. Tính tốc độ theo km/h và m/s.", [
      r"Đổi $t=20$ phút $=\dfrac{1}{3}$ h.",
      r"$v=\dfrac{s}{t}=\dfrac{6}{1/3}=18$ km/h.",
      r"Đổi: $18:3{,}6=5$ m/s.",
      r"Vậy tốc độ của bạn là 18 km/h, tức 5 m/s."]),
     (r"Ô tô đi với tốc độ 60 km/h trong 1 giờ 30 phút. Tính quãng đường ô tô đi được.", [
      r"Đổi $t=1{,}5$ h.",
      r"$s=v\cdot t=60\cdot1{,}5=90$ km.",
      r"Vậy ô tô đi được 90 km."])]),
   (r"So sánh nhanh chậm", r"Đưa các tốc độ về cùng một đơn vị rồi so sánh.",
    [(r"Bạn A chạy với tốc độ 4 m/s, bạn B chạy với tốc độ 12 km/h. Ai chạy nhanh hơn?", [
      r"Đổi tốc độ của B: $12:3{,}6\approx3{,}33$ m/s.",
      r"So sánh: $4>3{,}33$.",
      r"Vậy bạn A chạy nhanh hơn bạn B."])]),
  ]),
 U(r"Đo tốc độ", [
   r"Đo tốc độ bằng <b>đồng hồ bấm giây</b>: đo quãng đường $s$ bằng thước, đo thời gian $t$ bằng đồng hồ, tính $v=\dfrac{s}{t}$. Sai số lớn do thời gian phản ứng của người bấm.",
   r"Đo bằng <b>đồng hồ hiện số và cổng quang điện</b>: chính xác hơn; đo khoảng thời gian vật đi qua quãng đường giữa hai cổng (chế độ A ↔ B).",
   r"<b>Thiết bị “bắn tốc độ”</b> (súng bắn tốc độ, camera) dùng để kiểm tra tốc độ phương tiện giao thông.",
   r"Nên đo nhiều lần rồi lấy giá trị trung bình để giảm sai số.",
  ], S(400, 110, L(30, 80, 370, 80, "s w"), R(90, 30, 14, 50, "s f1"), R(290, 30, 14, 50, "s f1"), T(97, 22, "Cổng A", "t sm"), T(297, 22, "Cổng B", "t sm"),
      C(50, 70, 10, "s f2"), Ar(65, 70, 85, 70), Ar(110, 95, 285, 95, "s"), Ar(285, 95, 110, 95, "s"), T(197, 107, "s (đo bằng thước)", "t sm"), cap="Đo tốc độ bằng hai cổng quang điện"),
  [(r"Tính tốc độ từ bảng số liệu đo", r"Tính $v$ cho mỗi lần đo hoặc tính thời gian trung bình rồi lấy $v=\dfrac{s}{\bar t}$.",
    [(r"Viên bi lăn qua quãng đường 0,5 m giữa hai cổng quang điện; ba lần đo thời gian được 0,48 s; 0,52 s; 0,50 s. Tính tốc độ trung bình của viên bi.", [
      r"Thời gian trung bình: $\bar t=\dfrac{0{,}48+0{,}52+0{,}50}{3}=0{,}50$ s.",
      r"Tốc độ: $v=\dfrac{s}{\bar t}=\dfrac{0{,}5}{0{,}5}=1$ m/s.",
      r"Vậy tốc độ của viên bi khoảng 1 m/s."])]),
  ]),
 U(r"Đồ thị quãng đường – thời gian", [
   r"Đồ thị quãng đường – thời gian: trục hoành là thời gian $t$, trục tung là quãng đường $s$; vẽ từ bảng số liệu bằng cách nối các điểm.",
   r"Vật chuyển động với tốc độ <b>không đổi</b>: đồ thị là <b>đoạn thẳng</b> đi lên; đường càng dốc thì tốc độ càng lớn.",
   r"Vật <b>đứng yên</b>: đồ thị là đoạn thẳng <b>nằm ngang</b> (s không đổi).",
   r"Từ đồ thị có thể đọc quãng đường, thời gian và tính tốc độ: $v=\dfrac{\Delta s}{\Delta t}$.",
  ], S(400, 180, *(lambda g: [g.axes("t (h)", "s (km)", ticks=False), L(g.X(0), g.Y(0), g.X(2), g.Y(60), "s a w"), L(g.X(2), g.Y(60), g.X(3), g.Y(60), "s a w"), L(g.X(3), g.Y(60), g.X(4), g.Y(100), "s a w"),
      g.dash(2, 60), g.dash(4, 100), T(g.X(1) - 18, g.Y(30), "chạy", "t sm"), T(g.X(2.5), g.Y(60) - 8, "nghỉ", "t sm"),
      T(g.X(2), g.Y(0) + 15, "2", "t sm"), T(g.X(3), g.Y(0) + 15, "3", "t sm"), T(g.X(4), g.Y(0) + 15, "4", "t sm"), T(g.X(0) - 14, g.Y(60) + 4, "60", "t sm"), T(g.X(0) - 16, g.Y(100) + 4, "100", "t sm")])(Ax(60, 150, 70, 1.2, 0, 4.4, 0, 112)),
      cap="Đồ thị quãng đường – thời gian của ô tô"),
  [(r"Đọc đồ thị và tính tốc độ", r"Chọn đoạn thẳng cần xét, đọc $s$ và $t$ ở hai đầu đoạn, tính $v=\dfrac{\Delta s}{\Delta t}$. Đoạn nằm ngang: vật đứng yên.",
    [(r"Dựa vào đồ thị trên: ô tô đi 60 km trong 2 giờ đầu, dừng 1 giờ, rồi đi tiếp đến km 100 lúc 4 giờ. Tính tốc độ ô tô trong từng giai đoạn chuyển động.", [
      r"Giai đoạn 0 – 2 h: $v_1=\dfrac{60}{2}=30$ km/h.",
      r"Giai đoạn 2 – 3 h: đồ thị nằm ngang ⇒ ô tô dừng, $v=0$.",
      r"Giai đoạn 3 – 4 h: $v_2=\dfrac{100-60}{4-3}=40$ km/h.",
      r"Vậy ô tô chạy 30 km/h, nghỉ 1 giờ, rồi chạy 40 km/h."])]),
  ]),
 U(r"Tốc độ và an toàn giao thông", [
   r"Tốc độ càng lớn thì <b>quãng đường dừng xe</b> (gồm quãng đường phản ứng và quãng đường phanh) càng dài, nguy cơ tai nạn càng cao.",
   r"Biển báo <b>tốc độ tối đa cho phép</b>: hình tròn, viền đỏ, nền trắng, số màu đen (km/h).",
   r"Cần giữ <b>khoảng cách an toàn</b> giữa các xe; ví dụ trên đường cao tốc với tốc độ 60 km/h giữ tối thiểu 35 m, 80 km/h giữ tối thiểu 55 m, 100 km/h tối thiểu 70 m.",
   r"Thiết bị bắn tốc độ giúp phát hiện xe vượt quá tốc độ để xử phạt.",
  ], S(400, 120, C(70, 60, 40, "s w a"), C(70, 60, 32, "s"), T(70, 69, "60", "t b"), T(70, 115, "tốc độ tối đa", "t sm"),
      R(150, 75, 40, 20, "s f1", 4), R(330, 75, 40, 20, "s f2", 4), Ar(195, 65, 325, 65, "s"), Ar(325, 65, 195, 65, "s"), T(260, 57, "khoảng cách an toàn", "t sm"), L(130, 97, 390, 97, "s"), cap="Biển báo tốc độ và khoảng cách an toàn"),
  [(r"Kiểm tra xe có vượt tốc độ", r"Tính tốc độ $v=\dfrac{s}{t}$, đổi về km/h rồi so với tốc độ giới hạn.",
    [(r"Camera ghi được một ô tô đi qua hai vạch cách nhau 10 m trong 0,5 s, trên đoạn đường giới hạn 60 km/h. Ô tô có vượt tốc độ không?", [
      r"Tốc độ ô tô: $v=\dfrac{10}{0{,}5}=20$ m/s.",
      r"Đổi: $20\cdot3{,}6=72$ km/h.",
      r"So sánh: $72>60$.",
      r"Vậy ô tô đã vượt quá tốc độ cho phép."])]),
  ]),
 ]),
CH(r"Chương IV. Âm thanh", [
  r"Âm thanh do vật dao động phát ra, truyền được trong rắn, lỏng, khí, không truyền được trong chân không.",
  r"Tần số càng lớn âm càng cao; biên độ càng lớn âm càng to. Âm phản xạ khi gặp vật cản; cần chống ô nhiễm tiếng ồn.",
 ], [
 U(r"Mô tả sóng âm", [
   r"Các vật phát ra âm gọi là <b>nguồn âm</b>; các nguồn âm đều <b>dao động</b> (chuyển động qua lại quanh vị trí cân bằng).",
   r"<b>Sóng âm</b> là các dao động lan truyền trong môi trường; các lớp không khí bị nén và dãn liên tiếp.",
   r"Âm truyền được trong <b>chất rắn, lỏng, khí</b>; <b>không</b> truyền được trong <b>chân không</b>. Tốc độ truyền âm: rắn > lỏng > khí (không khí khoảng 340 m/s, nước khoảng 1500 m/s, thép khoảng 6000 m/s).",
  ], S(400, 110, R(20, 30, 20, 50, "s f1"), *[L(60 + 14 * i, 25, 60 + 14 * i, 85, "s thin" if i % 3 else "s w") for i in range(22)], Ar(60, 100, 360, 100), T(210, 18, "lớp nén – lớp dãn", "t sm"), T(30, 100, "nguồn", "t sm"), cap="Sóng âm: các lớp không khí nén, dãn lan truyền"),
  [(r"Tính quãng đường, thời gian truyền âm", r"Âm truyền với tốc độ không đổi trong một môi trường: $s=v\cdot t$.",
    [(r"Thấy tia chớp, 3 giây sau mới nghe tiếng sấm. Tính khoảng cách từ nơi có sét đến người quan sát (tốc độ âm trong không khí 340 m/s).", [
      r"Ánh sáng truyền rất nhanh nên coi như thấy tia chớp ngay lúc sét đánh.",
      r"Âm truyền mất 3 s: $s=v\cdot t=340\cdot3=1020$ m.",
      r"Vậy nơi có sét cách người quan sát khoảng 1020 m."])]),
   (r"Giải thích hiện tượng truyền âm", r"Xác định môi trường giữa nguồn âm và tai: có chất (rắn, lỏng, khí) thì âm truyền được; chân không thì không.",
    [(r"Vì sao hai nhà du hành vũ trụ ngoài khoảng không không nói chuyện trực tiếp được mà phải dùng bộ đàm?", [
      r"Ngoài khoảng không vũ trụ là chân không, không có môi trường vật chất.",
      r"Âm thanh cần môi trường để truyền nên không truyền được trong chân không.",
      r"Bộ đàm dùng sóng vô tuyến (truyền được trong chân không) rồi chuyển lại thành âm trong mũ.",
      r"Vậy họ phải dùng bộ đàm vì âm không truyền qua chân không."])]),
  ]),
 U(r"Độ to và độ cao của âm", [
   r"<b>Tần số</b> là số dao động thực hiện được trong 1 giây, đơn vị hertz (Hz). $f=\dfrac{\text{số dao động}}{\text{thời gian}}$.",
   r"Tai người nghe được âm có tần số từ <b>20 Hz đến 20 000 Hz</b>. Dưới 20 Hz là <b>hạ âm</b>, trên 20 000 Hz là <b>siêu âm</b>.",
   r"<b>Độ cao</b> (bổng, trầm) phụ thuộc tần số: tần số càng lớn, âm càng cao (bổng).",
   r"<b>Biên độ</b> dao động là độ lệch lớn nhất so với vị trí cân bằng. <b>Độ to</b> phụ thuộc biên độ: biên độ càng lớn, âm càng to.",
  ], S(400, 160, *(lambda: [P([(20 + i * 2, 40 - 22 * math.sin(i * 0.12)) for i in range(80)], "s a", False), T(100, 80, "âm trầm (f nhỏ)", "t sm"),
      P([(220 + i * 2, 40 - 22 * math.sin(i * 0.36)) for i in range(80)], "s a", False), T(300, 80, "âm bổng (f lớn)", "t sm"),
      P([(20 + i * 2, 112 - 8 * math.sin(i * 0.2)) for i in range(80)], "s g", False), T(100, 150, "âm nhỏ (biên độ nhỏ)", "t sm"), P([(220 + i * 2, 112 - 20 * math.sin(i * 0.2)) for i in range(80)], "s g", False), T(300, 150, "âm to (biên độ lớn)", "t sm")])(),
      cap="Tần số quyết định độ cao, biên độ quyết định độ to"),
  [(r"Tính tần số và xác định âm nghe được", r"$f=\dfrac{N}{t}$ ($N$ dao động trong $t$ giây). So sánh với khoảng 20 – 20 000 Hz.",
    [(r"Một con muỗi vỗ cánh 6000 lần trong 10 s, một con ong vỗ cánh 4400 lần trong 20 s. Tính tần số; con nào vỗ cánh phát ra âm cao hơn? Tai người có nghe được không?", [
      r"Muỗi: $f_1=\dfrac{6000}{10}=600$ Hz.",
      r"Ong: $f_2=\dfrac{4400}{20}=220$ Hz.",
      r"$f_1>f_2$ nên âm do muỗi phát ra cao hơn; cả hai đều trong khoảng 20 – 20 000 Hz nên tai người nghe được.",
      r"Vậy muỗi 600 Hz, ong 220 Hz; tiếng muỗi cao hơn và ta nghe được cả hai."])]),
  ]),
 U(r"Phản xạ âm. Chống ô nhiễm tiếng ồn", [
   r"Âm gặp vật cản bị dội lại gọi là <b>âm phản xạ</b>. Vật cứng, nhẵn phản xạ âm tốt (tường gạch, kính, kim loại); vật mềm, xốp phản xạ âm kém (rèm, thảm, xốp, bông).",
   r"<b>Tiếng vang</b>: nghe được âm phản xạ tách biệt với âm phát ra khi âm phản xạ đến tai chậm hơn âm trực tiếp ít nhất $\dfrac{1}{15}$ s.",
   r"<b>Ô nhiễm tiếng ồn</b>: tiếng ồn to, kéo dài, ảnh hưởng xấu đến sức khoẻ và sinh hoạt.",
   r"Biện pháp chống ồn: giảm độ to của nguồn âm (quy định giờ, hạn chế còi), ngăn cản đường truyền âm (trồng cây, xây tường, dùng vật liệu cách âm), làm âm truyền theo hướng khác.",
  ], S(400, 120, R(340, 10, 16, 100, "s f2"), T(348, 116, "vách", "t sm"), C(40, 60, 12, "s f1"), T(40, 92, "nguồn", "t sm"),
      Ar(55, 52, 336, 30), Ar(336, 40, 60, 75, "s g"), T(190, 30, "âm tới", "t sm a"), T(190, 82, "âm phản xạ", "t sm"), cap="Âm phản xạ khi gặp vách cứng"),
  [(r"Tính khoảng cách nhờ âm phản xạ (tiếng vang, sonar)", r"Âm đi tới vật cản và dội lại: quãng đường âm đi gấp đôi khoảng cách, $2d=v\cdot t \Rightarrow d=\dfrac{v\cdot t}{2}$.",
    [(r"Tàu dùng sóng siêu âm đo độ sâu đáy biển; thời gian từ lúc phát đến lúc thu âm phản xạ là 0,8 s. Biết tốc độ siêu âm trong nước biển 1500 m/s. Tính độ sâu.", [
      r"Quãng đường siêu âm đi (xuống và lên): $s=v\cdot t=1500\cdot0{,}8=1200$ m.",
      r"Độ sâu bằng một nửa quãng đường: $d=\dfrac{1200}{2}=600$ m.",
      r"Vậy đáy biển sâu 600 m."]),
     (r"Một người đứng trước vách núi, cần đứng cách ít nhất bao nhiêu mét để nghe được tiếng vang (âm 340 m/s)?", [
      r"Để có tiếng vang, thời gian đi và về ít nhất là $\dfrac{1}{15}$ s.",
      r"$2d=340\cdot\dfrac{1}{15}\approx22{,}7$ m $\Rightarrow d\approx11{,}3$ m.",
      r"Vậy người phải đứng cách vách núi ít nhất khoảng 11,3 m."])]),
  ]),
 ]),
CH(r"Chương V. Ánh sáng", [
  r"Ánh sáng là một dạng năng lượng; tia sáng được biểu diễn bằng đường thẳng có mũi tên; có chùm song song, hội tụ, phân kì.",
  r"Định luật phản xạ ánh sáng: góc phản xạ bằng góc tới; ảnh qua gương phẳng là ảnh ảo, lớn bằng vật, đối xứng với vật qua gương.",
 ], [
 U(r"Năng lượng ánh sáng. Tia sáng, vùng tối", [
   r"<b>Ánh sáng là một dạng năng lượng</b>: có thể chuyển hoá thành nhiệt năng (làm nóng), điện năng (pin mặt trời), hoá năng (quang hợp).",
   r"<b>Tia sáng</b> được biểu diễn bằng đường thẳng có mũi tên chỉ hướng truyền. <b>Chùm sáng</b>: song song, hội tụ, phân kì.",
   r"Trong môi trường trong suốt và đồng tính, ánh sáng truyền theo <b>đường thẳng</b>.",
   r"<b>Vùng tối</b> sau vật cản sáng không nhận được ánh sáng từ nguồn; <b>vùng nửa tối</b> nhận được một phần ánh sáng (khi nguồn sáng rộng).",
  ], S(400, 130, C(40, 65, 10, "s f1"), T(40, 95, "nguồn", "t sm"), R(180, 45, 14, 40, "s f2"), T(187, 38, "vật", "t sm"),
      L(48, 60, 380, 20, "s d"), L(48, 70, 380, 110, "s d"), L(380, 10, 380, 120, "s w"), R(374, 30, 6, 70, "s f1"),
      T(330, 125, "vùng tối", "t sm a"), T(330, 15, "màn chắn", "t sm"), cap="Vùng tối sau vật cản sáng"),
  [(r"Vẽ tia sáng và xác định vùng tối", r"Vẽ các tia từ mép nguồn sáng đi sát mép vật cản; phần màn không có tia nào tới là vùng tối.",
    [(r"Vì sao khi đứng dưới ánh đèn, phía sau người lại có bóng tối? Bóng sẽ thay đổi thế nào khi người tiến lại gần đèn?", [
      r"Ánh sáng truyền thẳng; người là vật cản sáng nên phía sau người không nhận được ánh sáng ⇒ tạo vùng tối (bóng).",
      r"Khi người tiến lại gần đèn, các tia sáng sát mép người toả rộng hơn ⇒ vùng tối trên mặt đất (hoặc tường) to ra.",
      r"Vậy bóng tối do ánh sáng truyền thẳng bị người chắn lại, và bóng to hơn khi người lại gần đèn."])]),
  ]),
 U(r"Sự phản xạ ánh sáng", [
   r"Ánh sáng gặp bề mặt nhẵn bị hắt lại theo một hướng xác định gọi là <b>phản xạ</b>. Bề mặt nhẵn bóng (gương) cho <b>phản xạ</b>; bề mặt sần sùi cho <b>phản xạ khuếch tán</b>.",
   r"Các khái niệm: <b>tia tới</b> SI, <b>tia phản xạ</b> IR, <b>pháp tuyến</b> IN vuông góc với gương tại điểm tới I; <b>góc tới</b> $i=\widehat{SIN}$, <b>góc phản xạ</b> $i'=\widehat{NIR}$.",
   r"<b>Định luật phản xạ ánh sáng</b>: tia phản xạ nằm trong mặt phẳng chứa tia tới và pháp tuyến tại điểm tới; <b>góc phản xạ bằng góc tới</b>: $i'=i$.",
  ], S(400, 150, L(60, 120, 340, 120, "s w"), *[L(70 + 14 * k, 120, 62 + 14 * k, 130, "s thin") for k in range(20)], L(200, 120, 200, 20, "s d"), T(200, 14, "N", "t"),
      Ar(110, 30, 198, 118), Ar(202, 118, 290, 30, "s g"), T(105, 25, "S", "t"), T(296, 25, "R", "t"), T(200, 140, "I", "t"),
      arc(200, 120, 32, 90, 135), arc(200, 120, 40, 45, 90, "s g"), T(185, 82, "i", "t it"), T(217, 76, "i'", "t it"), cap="Định luật phản xạ ánh sáng: i' = i"),
  [(r"Tính góc tới, góc phản xạ", r"Góc tới đo giữa tia tới và pháp tuyến (không phải giữa tia tới và mặt gương): $i=90^\circ-\alpha$ với $\alpha$ là góc giữa tia tới và mặt gương. Góc phản xạ $i'=i$.",
    [(r"Chiếu tia sáng SI lên gương phẳng, tia tới hợp với mặt gương một góc $30^\circ$. Tính góc tới, góc phản xạ và góc tạo bởi tia tới và tia phản xạ.", [
      r"Pháp tuyến vuông góc với mặt gương nên góc tới $i=90^\circ-30^\circ=60^\circ$.",
      r"Theo định luật phản xạ: $i'=i=60^\circ$.",
      r"Góc giữa tia tới và tia phản xạ: $i+i'=120^\circ$.",
      r"Vậy góc tới bằng $60^\circ$, góc phản xạ bằng $60^\circ$, góc giữa hai tia là $120^\circ$."])]),
  ]),
 U(r"Ảnh của vật tạo bởi gương phẳng", [
   r"Ảnh tạo bởi gương phẳng là <b>ảnh ảo</b> (không hứng được trên màn chắn), <b>lớn bằng vật</b>.",
   r"Khoảng cách từ một điểm của vật đến gương <b>bằng</b> khoảng cách từ ảnh của điểm đó đến gương: ảnh và vật <b>đối xứng</b> nhau qua gương.",
   r"Cách vẽ ảnh: lấy điểm đối xứng của từng điểm trên vật qua mặt gương rồi nối lại (vẽ nét đứt cho ảnh).",
   r"Ứng dụng: gương soi, gương chiếu hậu (gương cầu lồi), kính tiềm vọng (hai gương phẳng đặt nghiêng $45^\circ$).",
  ], S(400, 140, L(200, 10, 200, 130, "s w"), *[L(200, 14 + 12 * k, 208, 8 + 12 * k, "s thin") for k in range(10)],
      Ar(110, 115, 110, 40), T(110, 32, "A", "t"), T(110, 130, "B", "t"), L(290, 115, 290, 40, "s d"), P([(290, 40), (285, 50), (295, 50)], "s"), T(290, 32, "A'", "t"), T(290, 130, "B'", "t"),
      L(110, 115, 290, 115, "s thin d"), T(155, 110, "d", "t it"), T(245, 110, "d", "t it"), cap="Ảnh A'B' đối xứng với vật AB qua gương phẳng"),
  [(r"Tính khoảng cách vật – ảnh", r"Ảnh cách gương bằng vật cách gương ⇒ khoảng cách vật – ảnh bằng 2 lần khoảng cách vật – gương. Vật dịch lại gần gương $x$ thì ảnh cũng dịch lại gần gương $x$.",
    [(r"Một bạn đứng cách gương phẳng 1,5 m. a) Ảnh của bạn cách bạn bao nhiêu? b) Bạn bước lại gần gương 0,5 m thì ảnh cách bạn bao nhiêu?", [
      r"#a) Ban đầu",
      r"Ảnh cách gương 1,5 m ⇒ ảnh cách bạn $1{,}5+1{,}5=3$ m.",
      r"#b) Sau khi bước lại gần",
      r"Bạn cách gương $1{,}5-0{,}5=1$ m, ảnh cũng cách gương 1 m ⇒ ảnh cách bạn $2$ m.",
      r"Vậy a) 3 m; b) 2 m."])]),
  ]),
 ]),
CH(r"Chương VI. Từ", [
  r"Nam châm có hai cực Bắc (N), Nam (S); các cực cùng tên đẩy nhau, khác tên hút nhau. Xung quanh nam châm có từ trường, biểu diễn bằng đường sức từ.",
  r"Trái Đất có từ trường; la bàn chỉ hướng Bắc – Nam địa lí. Ống dây có dòng điện quấn quanh lõi sắt là nam châm điện.",
 ], [
 U(r"Nam châm", [
   r"<b>Nam châm</b> hút được các vật bằng sắt, thép, niken, coban; không hút nhôm, đồng, nhựa, gỗ.",
   r"Mỗi nam châm có hai cực: <b>cực Bắc (N)</b> và <b>cực Nam (S)</b>. Để tự do, nam châm luôn chỉ hướng Bắc – Nam địa lí.",
   r"Tương tác: hai cực <b>cùng tên đẩy nhau</b>, hai cực <b>khác tên hút nhau</b>.",
   r"<b>La bàn</b> gồm kim nam châm quay tự do trên trục, dùng để xác định phương hướng.",
  ], S(400, 110, R(20, 30, 60, 24, "s f1"), R(80, 30, 60, 24, "s f2"), T(50, 47, "N", "t b"), T(110, 47, "S", "t b"),
      R(160, 30, 60, 24, "s f1"), R(220, 30, 60, 24, "s f2"), T(190, 47, "N", "t b"), T(250, 47, "S", "t b"), T(150, 80, "S – N: hút nhau", "t sm a"),
      C(345, 50, 32, "s"), P([(345, 22), (338, 50), (352, 50)], "s f1"), P([(345, 78), (338, 50), (352, 50)], "s f2"), T(345, 100, "la bàn", "t sm"), cap="Tương tác giữa hai nam châm và la bàn"),
  [(r"Xác định cực của nam châm", r"Dùng nam châm đã biết cực hoặc la bàn: cực nào bị cực N hút là cực S, bị cực N đẩy là cực N. Treo tự do: đầu chỉ hướng Bắc là cực N.",
    [(r"Đưa cực N của nam châm A lại gần một đầu của thanh nam châm B thì thấy chúng đẩy nhau. Đầu đó của B là cực gì? Đầu còn lại của B sẽ tương tác thế nào với cực N của A?", [
      r"Hai cực cùng tên thì đẩy nhau ⇒ đầu đó của B là cực N.",
      r"Đầu còn lại của B là cực S.",
      r"Cực S của B và cực N của A khác tên ⇒ hút nhau.",
      r"Vậy đầu đó là cực N; đầu còn lại (cực S) bị cực N của A hút."])]),
  ]),
 U(r"Từ trường. Từ trường Trái Đất", [
   r"Không gian xung quanh nam châm, xung quanh dòng điện có <b>từ trường</b>; từ trường tác dụng lực lên kim nam châm đặt trong nó.",
   r"<b>Đường sức từ</b>: biểu diễn từ trường bằng mạt sắt; bên ngoài nam châm, đường sức từ có chiều <b>đi ra từ cực N, đi vào cực S</b>; nơi đường sức dày thì từ trường mạnh.",
   r"<b>Trái Đất có từ trường</b> như một nam châm khổng lồ; cực Bắc địa từ nằm gần cực Nam địa lí và ngược lại. Kim la bàn chỉ hướng Bắc – Nam địa lí nhờ từ trường Trái Đất.",
  ], S(400, 140, R(150, 58, 50, 24, "s f1"), R(200, 58, 50, 24, "s f2"), T(175, 75, "N", "t b"), T(225, 75, "S", "t b"),
      *[P([(150, 70 - 4 * k), (100, 70 - 30 * k), (200, 70 - 50 * k), (300, 70 - 30 * k), (250, 70 - 4 * k)], "s thin a", False) for k in (1, -1)],
      *[E(200, 70, 70 + 30 * k, 22 + 18 * k, "s thin") for k in range(2)], Ar(140, 32, 125, 38, "s a"), T(200, 135, "Đường sức từ: ra ở N, vào ở S", "t sm it"), cap="Đường sức từ của nam châm thẳng"),
  [(r"Xác định chiều đường sức từ, hướng kim la bàn", r"Bên ngoài nam châm, đường sức từ đi ra cực N, vào cực S. Kim la bàn đặt trên đường sức có cực N chỉ theo chiều đường sức.",
    [(r"Đặt kim la bàn ở ngay bên phải cực S của một thanh nam châm thẳng nằm ngang (cực N bên trái). Cực N của kim la bàn chỉ về phía nào?", [
      r"Bên ngoài nam châm, đường sức từ đi vào cực S.",
      r"Ở bên phải cực S, đường sức từ hướng sang trái, đi vào cực S.",
      r"Cực N của kim la bàn chỉ theo chiều đường sức ⇒ chỉ về phía cực S của nam châm (sang trái). Điều này cũng phù hợp với việc cực N kim bị cực S hút.",
      r"Vậy cực N của kim la bàn chỉ về phía thanh nam châm (sang trái)."])]),
  ]),
 U(r"Nam châm điện", [
   r"<b>Nam châm điện</b> gồm ống dây dẫn có dòng điện chạy qua, bên trong có lõi sắt non.",
   r"Khi có dòng điện, ống dây trở thành nam châm; ngắt điện thì lõi sắt non mất từ tính.",
   r"Tăng từ trường của nam châm điện bằng cách: <b>tăng cường độ dòng điện</b>, <b>tăng số vòng dây</b>, dùng lõi sắt non. Đổi chiều dòng điện thì đổi cực nam châm.",
   r"Ứng dụng: cần cẩu điện, chuông điện, rơ-le điện từ, loa điện.",
  ], S(400, 120, R(110, 50, 180, 24, "s f1", 4), *[E(125 + 14 * k, 62, 5, 18, "s a") for k in range(12)], T(200, 100, "lõi sắt non + cuộn dây", "t sm"),
      L(125, 80, 80, 105, "s"), L(279, 80, 320, 105, "s"), R(80, 100, 30, 12, "s f2"), T(95, 92, "pin", "t sm"), L(110, 106, 320, 106, "s"), cap="Nam châm điện đơn giản"),
  [(r"Cách tăng hoặc đổi cực nam châm điện", r"Mạnh hơn: tăng dòng điện, tăng số vòng dây. Đổi cực: đổi chiều dòng điện (đảo cực pin). Mất từ tính: ngắt điện.",
    [(r"Một nam châm điện hút được 5 chiếc ghim. Nêu hai cách để nó hút được nhiều ghim hơn và giải thích.", [
      r"Cách 1: Tăng số pin (tăng cường độ dòng điện) ⇒ từ trường của ống dây mạnh hơn.",
      r"Cách 2: Quấn thêm vòng dây quanh lõi sắt ⇒ từ trường mạnh hơn.",
      r"Từ trường mạnh hơn thì lực hút lên ghim lớn hơn.",
      r"Vậy tăng dòng điện hoặc tăng số vòng dây sẽ hút được nhiều ghim hơn."])]),
  ]),
 ]),
CH(r"Chương VII. Trao đổi chất và chuyển hoá năng lượng ở sinh vật", [
  r"Trao đổi chất và chuyển hoá năng lượng là đặc trưng cơ bản của sự sống.",
  r"Quang hợp tổng hợp chất hữu cơ, tích luỹ năng lượng; hô hấp tế bào phân giải chất hữu cơ, giải phóng năng lượng; trao đổi khí, nước và chất dinh dưỡng.",
 ], [
 U(r"Khái quát về trao đổi chất và chuyển hoá năng lượng", [
   r"<b>Trao đổi chất</b> là quá trình cơ thể lấy các chất từ môi trường, biến đổi chúng thành các chất cần thiết cho cơ thể và tạo năng lượng, đồng thời thải chất thải ra môi trường.",
   r"<b>Chuyển hoá năng lượng</b> là sự biến đổi năng lượng từ dạng này sang dạng khác (quang năng → hoá năng → nhiệt năng, cơ năng…).",
   r"Vai trò: cung cấp nguyên liệu cấu tạo tế bào, cung cấp năng lượng cho hoạt động sống; trao đổi chất ngừng thì sinh vật chết.",
   r"Sinh vật <b>tự dưỡng</b> (thực vật) tự tổng hợp chất hữu cơ; sinh vật <b>dị dưỡng</b> (động vật, nấm) lấy chất hữu cơ từ sinh vật khác.",
  ], S(400, 120, R(140, 30, 120, 60, "s f2", 12), T(200, 56, "Cơ thể", "t b"), T(200, 74, "biến đổi chất", "t sm"),
      Ar(30, 45, 135, 45), T(70, 38, "O₂, thức ăn, nước", "t sm"), Ar(265, 45, 380, 45, "s g"), T(330, 38, "CO₂, chất thải", "t sm"),
      Ar(265, 78, 380, 78, "s g"), T(330, 98, "nhiệt năng", "t sm"), T(200, 112, "trao đổi chất ↔ chuyển hoá năng lượng", "t sm it"), cap="Trao đổi chất giữa cơ thể và môi trường"),
  [(r"Nhận diện trao đổi chất và chuyển hoá năng lượng", r"Trao đổi chất: có chất đi vào, được biến đổi, chất thải đi ra. Chuyển hoá năng lượng: chỉ ra năng lượng chuyển từ dạng nào sang dạng nào.",
    [(r"Khi em chạy bộ, cơ thể diễn ra những quá trình trao đổi chất và chuyển hoá năng lượng nào?", [
      r"Trao đổi chất: cơ thể lấy $\mathrm{O_2}$ (hít vào), dùng chất hữu cơ dự trữ (đường) ở tế bào cơ, thải $\mathrm{CO_2}$, mồ hôi.",
      r"Chuyển hoá năng lượng: hoá năng trong chất hữu cơ → cơ năng (chạy) và nhiệt năng (cơ thể nóng lên).",
      r"Vậy chạy bộ tăng trao đổi khí, tiêu hao chất hữu cơ, chuyển hoá năng thành cơ năng và nhiệt năng."])]),
  ]),
 U(r"Quang hợp ở thực vật", [
   r"<b>Quang hợp</b> là quá trình lá cây sử dụng nước và khí carbon dioxide nhờ năng lượng ánh sáng đã được chất diệp lục hấp thụ để tổng hợp chất hữu cơ và giải phóng khí oxygen.",
   r"Phương trình chữ: <b>Nước + Carbon dioxide → (ánh sáng, diệp lục) → Glucose + Oxygen</b>.",
   r"<b>Lá</b> là cơ quan quang hợp chủ yếu: phiến lá rộng, mỏng; có nhiều <b>lục lạp</b> chứa diệp lục; <b>khí khổng</b> trao đổi khí; gân lá dẫn nước và chất hữu cơ.",
   r"Chuyển hoá năng lượng: <b>quang năng → hoá năng</b> tích luỹ trong chất hữu cơ.",
   r"Các yếu tố ảnh hưởng: <b>ánh sáng, nước, carbon dioxide, nhiệt độ</b> (thuận lợi khoảng 25 – 35 °C). Ứng dụng: trồng cây đúng mật độ, tưới nước, bón phân hợp lí.",
  ], S(400, 150, leaf(200, 80, 90, 34), C(70, 30, 16, "s f1"), *[L(70 + 22 * math.cos(a), 30 + 22 * math.sin(a), 70 + 30 * math.cos(a), 30 + 30 * math.sin(a), "s a") for a in [i * 0.785 for i in range(8)]],
      Ar(88, 42, 140, 62), T(105, 72, "ánh sáng", "t sm"), Ar(330, 50, 290, 70), T(350, 42, "CO₂", "t sm b"), Ar(290, 92, 340, 112, "s g"), T(362, 120, "O₂", "t sm b"),
      Ar(200, 145, 200, 116), T(232, 140, "nước", "t sm"), T(200, 84, "glucose", "t sm b"), cap="Sơ đồ quang hợp ở lá cây"),
  [(r"Viết và giải thích quá trình quang hợp", r"Xác định nguyên liệu (nước, $\mathrm{CO_2}$), điều kiện (ánh sáng, diệp lục), sản phẩm (glucose, $\mathrm{O_2}$) và đường đi của chúng.",
    [(r"Vì sao nói “không có cây xanh thì không có sự sống trên Trái Đất”?", [
      r"Quang hợp tạo ra chất hữu cơ — nguồn thức ăn trực tiếp hoặc gián tiếp cho hầu hết sinh vật.",
      r"Quang hợp giải phóng $\mathrm{O_2}$ cho sinh vật hô hấp và hấp thụ $\mathrm{CO_2}$, giữ cân bằng khí trong không khí.",
      r"Quang hợp chuyển quang năng thành hoá năng — nguồn năng lượng cho các sinh vật khác.",
      r"Vậy cây xanh cung cấp thức ăn, oxygen và năng lượng cho sự sống."])]),
   (r"Vận dụng yếu tố ảnh hưởng đến quang hợp", r"Xét yếu tố nào đang thiếu hoặc thừa (ánh sáng, nước, $\mathrm{CO_2}$, nhiệt độ) rồi đề xuất cách điều chỉnh.",
    [(r"Vì sao trồng cây quá dày thì cây cho năng suất thấp? Nên khắc phục thế nào?", [
      r"Cây trồng dày thì lá che khuất nhau, nhiều lá thiếu ánh sáng ⇒ quang hợp yếu.",
      r"Cây cạnh tranh nước, chất khoáng, không khí lưu thông kém ⇒ thiếu $\mathrm{CO_2}$ quanh lá.",
      r"Quang hợp yếu thì chất hữu cơ tạo ra ít ⇒ năng suất thấp.",
      r"Vậy cần trồng cây với mật độ hợp lí, tỉa bớt cành lá để cây nhận đủ ánh sáng."])]),
  ]),
 U(r"Hô hấp tế bào", [
   r"<b>Hô hấp tế bào</b> là quá trình phân giải chất hữu cơ (chủ yếu glucose) tạo thành nước và carbon dioxide, đồng thời giải phóng năng lượng; diễn ra chủ yếu ở <b>ti thể</b>.",
   r"Phương trình chữ: <b>Glucose + Oxygen → Carbon dioxide + Nước + Năng lượng (ATP và nhiệt)</b>.",
   r"Hô hấp tế bào và quang hợp là hai quá trình <b>ngược chiều nhưng phụ thuộc nhau</b>: sản phẩm của quá trình này là nguyên liệu của quá trình kia.",
   r"Yếu tố ảnh hưởng: <b>nhiệt độ, hàm lượng nước, nồng độ $\mathrm{O_2}$, $\mathrm{CO_2}$</b>. Ứng dụng bảo quản nông sản: bảo quản lạnh, phơi khô, tăng $\mathrm{CO_2}$/giảm $\mathrm{O_2}$ để giảm hô hấp.",
  ], S(400, 130, E(200, 65, 80, 40, "s f2"), P([(140, 65), (160, 45), (180, 85), (200, 45), (220, 85), (240, 45), (260, 65)], "s thin", False), T(200, 120, "ti thể", "t sm b"),
      Ar(30, 50, 115, 55), T(60, 42, "glucose, O₂", "t sm"), Ar(285, 55, 375, 45, "s g"), T(335, 38, "CO₂, nước", "t sm"), Ar(285, 80, 375, 95, "s a"), T(335, 112, "năng lượng", "t sm"), cap="Hô hấp tế bào diễn ra ở ti thể"),
  [(r"So sánh quang hợp và hô hấp tế bào", r"So sánh theo: nơi diễn ra, nguyên liệu, sản phẩm, điều kiện ánh sáng, chuyển hoá năng lượng.",
    [(r"Lập bảng so sánh quang hợp và hô hấp tế bào về nguyên liệu, sản phẩm và năng lượng.", [
      r"Nguyên liệu: quang hợp dùng nước, $\mathrm{CO_2}$; hô hấp dùng glucose, $\mathrm{O_2}$.",
      r"Sản phẩm: quang hợp tạo glucose, $\mathrm{O_2}$; hô hấp tạo $\mathrm{CO_2}$, nước.",
      r"Năng lượng: quang hợp tích luỹ năng lượng (quang năng → hoá năng); hô hấp giải phóng năng lượng (hoá năng → ATP, nhiệt).",
      r"Vậy hai quá trình ngược chiều nhau và bổ sung cho nhau."])]),
   (r"Giải thích cách bảo quản nông sản", r"Bảo quản tốt khi làm hô hấp tế bào giảm (không ngừng hẳn): giảm nhiệt độ, giảm nước, giảm $\mathrm{O_2}$ hoặc tăng $\mathrm{CO_2}$.",
    [(r"Vì sao thóc trước khi cất vào kho phải phơi thật khô? Rau quả nên bảo quản thế nào?", [
      r"Thóc khô có hàm lượng nước thấp ⇒ hô hấp tế bào diễn ra rất yếu, ít tiêu hao chất hữu cơ, không nóng lên và khó nảy mầm, nấm mốc.",
      r"Rau quả cần giữ tươi nên không phơi khô mà bảo quản lạnh (ngăn mát tủ lạnh) để giảm hô hấp.",
      r"Vậy phơi khô thóc và để lạnh rau quả đều nhằm giảm cường độ hô hấp, giữ nông sản lâu hơn."])]),
  ]),
 U(r"Trao đổi khí ở sinh vật", [
   r"<b>Trao đổi khí</b> là sự trao đổi các chất khí giữa cơ thể và môi trường theo cơ chế <b>khuếch tán</b> (từ nơi nồng độ cao đến nơi nồng độ thấp).",
   r"Ở thực vật, trao đổi khí chủ yếu qua <b>khí khổng</b> ở lá: khi quang hợp lấy $\mathrm{CO_2}$, thải $\mathrm{O_2}$; khi hô hấp lấy $\mathrm{O_2}$, thải $\mathrm{CO_2}$. Khí khổng gồm hai tế bào hình hạt đậu, mở khi đủ nước, đóng khi thiếu nước.",
   r"Ở động vật, trao đổi khí qua bề mặt cơ thể (giun đất), hệ thống ống khí (côn trùng), mang (cá), phổi (chim, thú, người).",
   r"Ở người: không khí đi qua mũi → họng → thanh quản → khí quản → phế quản → <b>phế nang</b>; tại phế nang $\mathrm{O_2}$ khuếch tán vào máu, $\mathrm{CO_2}$ từ máu ra phế nang.",
  ], S(400, 120, E(110, 60, 34, 46, "s f2"), E(170, 60, 34, 46, "s f2"), E(140, 60, 6, 22, "s f1"), T(140, 115, "khí khổng", "t sm b"),
      Ar(240, 40, 160, 55), T(290, 40, "CO₂ vào (quang hợp)", "t sm"), Ar(160, 70, 240, 85, "s g"), T(300, 90, "O₂, hơi nước ra", "t sm"), cap="Khí khổng – nơi trao đổi khí ở lá"),
  [(r"Giải thích sự đóng mở khí khổng và trao đổi khí", r"Xác định quá trình (quang hợp, hô hấp) đang diễn ra → khí nào vào, khí nào ra; nhớ khí khổng mở khi tế bào no nước.",
    [(r"Vì sao vào những trưa hè nắng gắt, cây bị héo thì quang hợp giảm?", [
      r"Trưa nắng gắt, cây thoát hơi nước mạnh, rễ hút không kịp ⇒ tế bào lá thiếu nước, cây héo.",
      r"Thiếu nước thì khí khổng đóng lại để giảm mất nước.",
      r"Khí khổng đóng ⇒ $\mathrm{CO_2}$ khó đi vào lá, đồng thời thiếu nước nguyên liệu ⇒ quang hợp giảm.",
      r"Vậy quang hợp giảm do khí khổng đóng và lá thiếu nước."])]),
  ]),
 U(r"Trao đổi nước và chất dinh dưỡng ở sinh vật", [
   r"<b>Vai trò của nước</b>: thành phần chủ yếu của tế bào, dung môi hoà tan các chất, môi trường các phản ứng, vận chuyển chất, điều hoà nhiệt độ. <b>Chất dinh dưỡng</b> cung cấp nguyên liệu cấu tạo và năng lượng.",
   r"<b>Ở thực vật</b>: rễ hút nước và chất khoáng (nhờ lông hút) → <b>mạch gỗ</b> vận chuyển lên lá; chất hữu cơ từ lá vận chuyển qua <b>mạch rây</b> đến các cơ quan. Phần lớn nước thoát ra ngoài qua khí khổng (<b>thoát hơi nước</b>) giúp vận chuyển nước, làm mát lá.",
   r"<b>Ở động vật (người)</b>: thức ăn được tiêu hoá ở ống tiêu hoá thành chất đơn giản → hấp thụ chủ yếu ở <b>ruột non</b> → vận chuyển qua hệ tuần hoàn đến tế bào. Cần uống đủ nước (khoảng 2 lít/ngày), ăn uống đủ chất, hợp lí.",
  ], S(400, 150, L(200, 20, 200, 120, "s w g"), leaf(240, 35, 34, 12), leaf(160, 55, 34, 12), *[L(200, 120, 200 + dx, 145, "s") for dx in (-40, -15, 15, 40)],
      Ar(260, 130, 260, 45, "s a"), T(320, 90, "mạch gỗ: nước,", "t sm"), T(320, 104, "muối khoáng ↑", "t sm"), Ar(130, 70, 130, 125, "s g"), T(70, 90, "mạch rây:", "t sm"), T(70, 104, "chất hữu cơ ↓", "t sm"),
      Ar(262, 28, 300, 12, "s"), T(345, 15, "thoát hơi nước", "t sm"), cap="Vận chuyển nước và chất dinh dưỡng trong cây"),
  [(r"Giải thích sự vận chuyển các chất trong cây", r"Nước, chất khoáng: rễ → mạch gỗ → thân → lá (đi lên). Chất hữu cơ: lá → mạch rây → các cơ quan (đi xuống và đi lên).",
    [(r"Khi cắm cành hoa trắng vào cốc nước pha mực đỏ, sau một thời gian cánh hoa có màu đỏ. Giải thích.", [
      r"Nước pha màu được hút vào phần gốc cành.",
      r"Nước di chuyển theo mạch gỗ trong thân lên lá và hoa; lực đẩy chủ yếu do lá và hoa thoát hơi nước.",
      r"Nước mang màu đến cánh hoa, nước bay hơi còn màu đọng lại.",
      r"Vậy cánh hoa đỏ chứng tỏ thân vận chuyển nước lên các bộ phận phía trên qua mạch gỗ."]),
     (r"Một người cần khoảng 2 lít nước/ngày. Nếu mỗi cốc chứa 250 mL thì cần uống ít nhất bao nhiêu cốc nước?", [
      r"Đổi 2 lít = 2000 mL.",
      r"Số cốc: $2000:250=8$ cốc.",
      r"Vậy cần uống khoảng 8 cốc nước mỗi ngày (kể cả nước từ thức ăn có thể giảm bớt)."])]),
  ]),
 ]),
CH(r"Chương VIII. Cảm ứng ở sinh vật", [
  r"Cảm ứng là khả năng tiếp nhận và phản ứng với các kích thích từ môi trường, giúp sinh vật thích nghi.",
  r"Tập tính ở động vật gồm tập tính bẩm sinh và tập tính học được.",
 ], [
 U(r"Cảm ứng ở sinh vật và tập tính ở động vật", [
   r"<b>Cảm ứng</b> là khả năng tiếp nhận và phản ứng của sinh vật đối với các kích thích từ môi trường (ánh sáng, nhiệt độ, nước, hoá chất, va chạm…), đảm bảo sinh vật tồn tại và phát triển.",
   r"<b>Ở thực vật</b>: hướng sáng (ngọn cây hướng về ánh sáng), hướng nước (rễ mọc về phía có nước), hướng tiếp xúc (tua cuốn), cụp lá ở cây trinh nữ khi bị chạm.",
   r"<b>Ở động vật</b>: phản ứng nhanh hơn nhờ hệ thần kinh; ví dụ rụt tay khi chạm vật nóng.",
   r"<b>Tập tính</b> là chuỗi phản ứng của động vật trả lời kích thích, giúp thích nghi. <b>Bẩm sinh</b>: sinh ra đã có, di truyền (nhện giăng tơ, chim di cư); <b>học được</b>: hình thành qua học tập, rèn luyện (chó nghe lệnh, khỉ làm xiếc).",
   r"Ứng dụng: làm giàn cho cây leo, tưới nước – bón phân theo hướng rễ, huấn luyện vật nuôi, dùng bẫy đèn bắt sâu.",
  ], S(400, 140, R(20, 115, 160, 10, "s f2"), L(100, 115, 110, 80, "s w g"), P([(110, 80), (125, 45), (150, 20)], "s w g", False), leaf(130, 55, 14, 6), C(170, 20, 10, "s f1"),
      T(100, 138, "cây hướng về ánh sáng", "t sm"), R(220, 50, 50, 70, "s"), T(245, 40, "kích thích", "t sm"), Ar(275, 85, 320, 85), R(320, 65, 70, 40, "s f1", 8), T(355, 90, "phản ứng", "t sm"), T(300, 135, "cảm ứng", "t sm it"),
      T(245, 92, "thụ thể", "t sm"), cap="Cảm ứng: tiếp nhận kích thích và phản ứng"),
  [(r"Phân biệt tập tính bẩm sinh và học được", r"Bẩm sinh: không cần học, mọi cá thể cùng loài đều có, di truyền. Học được: hình thành trong đời sống, có thể thay đổi.",
    [(r"Xác định tập tính bẩm sinh và học được: a) Ong xây tổ; b) Chó chạy đến khi nghe tiếng gọi tên; c) Thú non bú mẹ; d) Trâu về chuồng khi nghe tiếng kẻng.", [
      r"a) Ong xây tổ và c) thú non bú mẹ: sinh ra đã biết, mọi cá thể cùng loài đều làm ⇒ bẩm sinh.",
      r"b) Chó nghe tên và d) trâu nghe kẻng: hình thành do được luyện tập, lặp lại nhiều lần ⇒ học được.",
      r"Vậy a, c là tập tính bẩm sinh; b, d là tập tính học được."])]),
   (r"Vận dụng cảm ứng ở thực vật vào trồng trọt", r"Xác định kích thích (ánh sáng, nước, giá thể) và hướng phản ứng của cây, rồi đưa biện pháp phù hợp.",
    [(r"Vì sao người ta làm giàn cho cây mướp, bầu, bí?", [
      r"Mướp, bầu, bí có tua cuốn — biểu hiện hướng tiếp xúc: tua quấn vào vật khi chạm.",
      r"Giàn là giá thể để tua cuốn bám vào, cây vươn cao, lá trải rộng nhận nhiều ánh sáng.",
      r"Quả treo trên giàn không chạm đất, ít bị sâu bệnh, thối.",
      r"Vậy làm giàn giúp cây leo phát triển tốt, cho năng suất cao."])]),
  ]),
 ]),
CH(r"Chương IX. Sinh trưởng và phát triển ở sinh vật", [
  r"Sinh trưởng là sự tăng kích thước, khối lượng cơ thể; phát triển gồm sinh trưởng, phân hoá tế bào và phát sinh hình thái.",
  r"Các yếu tố ảnh hưởng: nhiệt độ, ánh sáng, nước, chất dinh dưỡng; ứng dụng trong trồng trọt, chăn nuôi.",
 ], [
 U(r"Khái quát về sinh trưởng và phát triển", [
   r"<b>Sinh trưởng</b> là sự tăng về kích thước và khối lượng của cơ thể do tăng số lượng và kích thước tế bào.",
   r"<b>Phát triển</b> là những biến đổi diễn ra trong đời sống cá thể, gồm sinh trưởng, phân hoá tế bào, phát sinh hình thái cơ quan và cơ thể. Sinh trưởng và phát triển liên quan mật thiết.",
   r"Ở thực vật: <b>mô phân sinh đỉnh</b> làm cây cao lên (thân, rễ dài ra); <b>mô phân sinh bên</b> làm thân to ra (cây hai lá mầm).",
   r"Vòng đời: ở người và nhiều động vật phát triển không qua biến thái; ở bướm, ếch phát triển <b>qua biến thái</b> (trứng → sâu → nhộng → bướm).",
  ], S(400, 130, *[C(80 + 80 * k, 60, 22, "s f1" if k % 2 else "s f2") for k in range(4)], T(80, 64, "trứng", "t sm"), T(160, 64, "sâu", "t sm"), T(240, 64, "nhộng", "t sm"), T(320, 64, "bướm", "t sm"),
      *[Ar(104 + 80 * k, 60, 136 + 80 * k, 60) for k in range(3)], P([(320, 85), (320, 110), (80, 110), (80, 86)], "s a", False), P([(80, 85), (75, 94), (85, 94)], "fa a"), T(200, 125, "vòng đời bướm – phát triển qua biến thái", "t sm it"), cap="Vòng đời của bướm"),
  [(r"Phân biệt sinh trưởng và phát triển", r"Sinh trưởng: tăng kích thước, khối lượng (đo được). Phát triển: thay đổi hình thái, chức năng (ra hoa, mọc lông, biến thái...).",
    [(r"Những hiện tượng sau là sinh trưởng hay phát triển: a) Cây lúa cao thêm 5 cm; b) Cây lúa trổ bông; c) Gà con tăng thêm 100 g; d) Nòng nọc mất đuôi thành ếch.", [
      r"a) và c): tăng kích thước, khối lượng ⇒ sinh trưởng.",
      r"b) và d): thay đổi hình thái, xuất hiện cơ quan mới ⇒ phát triển.",
      r"Vậy a, c là sinh trưởng; b, d là phát triển."])]),
  ]),
 U(r"Ứng dụng sinh trưởng và phát triển ở sinh vật vào thực tiễn", [
   r"Các nhân tố ảnh hưởng: <b>nhiệt độ</b> (mỗi loài có khoảng nhiệt độ thích hợp), <b>ánh sáng</b>, <b>nước</b>, <b>chất dinh dưỡng</b>; ngoài ra là chất kích thích sinh trưởng.",
   r"Ứng dụng ở thực vật: bấm ngọn để cây ra nhiều cành, tỉa cành, điều khiển ra hoa (thắp đèn cho thanh long), trồng đúng thời vụ.",
   r"Ứng dụng ở động vật: chăn nuôi đúng nhiệt độ, thức ăn đủ chất; diệt muỗi ở giai đoạn ấu trùng (bọ gậy).",
   r"Ở người: ăn đủ chất, ngủ đủ giấc, tập thể dục, tắm nắng sớm để tăng chiều cao.",
  ], S(400, 130, *(lambda g: [g.axes("°C", "tốc độ", ticks=False), g.plot(lambda x: max(0, 1 - ((x - 30) / 12) ** 2), 18, 42), g.dash(30, 1), T(g.X(30), g.Y(0) + 14, "30", "t sm"), T(g.X(30), g.Y(1) - 8, "tối ưu", "t sm a")])(Ax(40, 110, 7, 80, 0, 44, 0, 1.15)), cap="Sinh trưởng nhanh nhất ở nhiệt độ thích hợp"),
  [(r"Giải thích biện pháp kĩ thuật", r"Xác định biện pháp tác động lên nhân tố nào (nhiệt độ, ánh sáng, dinh dưỡng, mô phân sinh) → hệ quả đối với sinh trưởng, phát triển.",
    [(r"Vì sao người trồng thanh long thắp đèn vào ban đêm trong vụ đông?", [
      r"Thanh long ra hoa khi có thời gian chiếu sáng dài (ngày dài).",
      r"Mùa đông ngày ngắn, cây không ra hoa; thắp đèn ban đêm kéo dài thời gian chiếu sáng.",
      r"Cây “cảm nhận” như ngày dài nên ra hoa, kết quả trái vụ.",
      r"Vậy thắp đèn giúp điều khiển thanh long ra hoa trái vụ, tăng thu nhập."])]),
  ]),
 ]),
CH(r"Chương X. Sinh sản ở sinh vật", [
  r"Sinh sản vô tính: không có sự kết hợp giao tử đực và cái; sinh sản hữu tính: có sự kết hợp giao tử tạo hợp tử.",
  r"Sinh sản chịu ảnh hưởng của các yếu tố môi trường và có thể điều hoà; cơ thể là một thể thống nhất.",
 ], [
 U(r"Sinh sản vô tính ở sinh vật", [
   r"<b>Sinh sản vô tính</b> là hình thức tạo ra cơ thể mới từ một phần của cơ thể mẹ, <b>không có sự kết hợp</b> của giao tử đực và giao tử cái; con giống nhau và giống mẹ.",
   r"Ở thực vật: <b>sinh sản sinh dưỡng</b> từ rễ, thân, lá (khoai lang, cỏ gấu, lá thuốc bỏng); nhân giống nhân tạo: <b>giâm cành, chiết cành, ghép, nuôi cấy mô</b>.",
   r"Ở động vật: <b>phân đôi</b> (trùng roi), <b>nảy chồi</b> (thuỷ tức), <b>phân mảnh</b> (sao biển), <b>trinh sinh</b> (ong đực).",
   r"Ưu điểm: nhanh, giữ nguyên đặc tính tốt của mẹ. Hạn chế: con đồng loạt giống nhau, kém thích nghi khi môi trường thay đổi.",
  ], S(400, 120, C(60, 60, 26, "s f2"), Ar(92, 60, 130, 60), E(170, 60, 34, 22, "s f2"), L(170, 38, 170, 82, "s"), Ar(210, 60, 248, 60), C(280, 45, 18, "s f2"), C(280, 85, 18, "s f2"),
      T(60, 105, "tế bào mẹ", "t sm"), T(170, 105, "phân chia", "t sm"), T(280, 115, "2 tế bào con", "t sm"), T(355, 60, "phân đôi", "t sm a"), cap="Sinh sản vô tính bằng phân đôi"),
  [(r"Nhận biết hình thức sinh sản vô tính", r"Xác định cơ thể mới hình thành từ bộ phận nào: rễ, thân, lá (sinh dưỡng); tế bào mẹ tách đôi (phân đôi); chồi trên cơ thể mẹ (nảy chồi)…",
    [(r"Gọi tên hình thức sinh sản: a) Trồng sắn bằng hom thân; b) Thuỷ tức mọc chồi tách ra thành cá thể mới; c) Trùng giày chia đôi; d) Ghép mắt cây bưởi.", [
      r"a) Hom thân sắn mọc thành cây mới ⇒ giâm cành (sinh sản sinh dưỡng nhân tạo).",
      r"b) Thuỷ tức ⇒ nảy chồi. c) Trùng giày ⇒ phân đôi.",
      r"d) Gắn mắt bưởi lên gốc cây khác ⇒ ghép.",
      r"Vậy a) giâm cành, b) nảy chồi, c) phân đôi, d) ghép — đều là sinh sản vô tính."])]),
  ]),
 U(r"Sinh sản hữu tính ở sinh vật", [
   r"<b>Sinh sản hữu tính</b> là hình thức có sự <b>kết hợp giao tử đực và giao tử cái</b> tạo thành <b>hợp tử</b>, hợp tử phát triển thành cơ thể mới; con mang đặc điểm của cả bố và mẹ.",
   r"Ở thực vật có hoa: hoa gồm nhị (tạo hạt phấn) và nhuỵ (chứa noãn). Quá trình: <b>thụ phấn</b> (hạt phấn đến đầu nhuỵ, nhờ gió, côn trùng…) → <b>thụ tinh</b> → noãn thành <b>hạt</b>, bầu nhuỵ thành <b>quả</b>.",
   r"Ở động vật: thụ tinh ngoài (cá, ếch) hoặc thụ tinh trong (chim, thú); đẻ trứng hoặc đẻ con.",
   r"Ưu điểm: con đa dạng, thích nghi tốt với môi trường thay đổi.",
  ], S(400, 130, C(60, 60, 14, "s f1"), T(60, 95, "giao tử đực", "t sm"), C(150, 60, 24, "s f2"), T(150, 105, "giao tử cái", "t sm"), Ar(78, 60, 122, 60),
      Ar(180, 60, 225, 60), C(260, 60, 28, "s f1"), T(260, 65, "hợp tử", "t sm b"), Ar(292, 60, 330, 60), T(362, 64, "cơ thể", "t sm"), T(362, 78, "mới", "t sm"), cap="Sinh sản hữu tính: giao tử đực kết hợp giao tử cái"),
  [(r"So sánh sinh sản vô tính và hữu tính", r"So sánh theo: có kết hợp giao tử không, đặc điểm con, khả năng thích nghi, tốc độ.",
    [(r"Vì sao các sinh vật sinh sản hữu tính thích nghi với môi trường thay đổi tốt hơn sinh vật sinh sản vô tính?", [
      r"Sinh sản hữu tính kết hợp vật chất di truyền của bố và mẹ ⇒ con có nhiều đặc điểm khác nhau (đa dạng).",
      r"Khi môi trường thay đổi, trong số các con đa dạng thường có những cá thể mang đặc điểm phù hợp để sống sót.",
      r"Sinh sản vô tính tạo con giống hệt mẹ, nếu không phù hợp thì cả loạt có thể chết.",
      r"Vậy sinh sản hữu tính giúp loài thích nghi tốt hơn với môi trường thay đổi."])]),
  ]),
 U(r"Các yếu tố ảnh hưởng đến sinh sản. Cơ thể là một thể thống nhất", [
   r"Yếu tố bên ngoài: <b>nhiệt độ, ánh sáng, độ ẩm, chất dinh dưỡng</b>. Yếu tố bên trong: đặc điểm loài, <b>hormone</b>, tuổi.",
   r"<b>Điều hoà sinh sản</b>: con người điều khiển số con, thời điểm sinh sản (thụ phấn nhân tạo, điều khiển thời gian chiếu sáng cho gà đẻ, cho cá đẻ nhân tạo). Ở người: <b>kế hoạch hoá gia đình</b>.",
   r"<b>Cơ thể là một thể thống nhất</b>: các quá trình trao đổi chất – chuyển hoá năng lượng, cảm ứng, sinh trưởng – phát triển và sinh sản có <b>mối quan hệ</b> chặt chẽ, đảm bảo sự sống của sinh vật.",
  ], S(400, 140, C(200, 70, 34, "s f1"), T(200, 66, "Cơ thể", "t sm b"), T(200, 80, "thống nhất", "t sm"),
      R(10, 8, 150, 28, "s f2", 8), T(85, 27, "Trao đổi chất", "t sm"), R(240, 8, 150, 28, "s f2", 8), T(315, 27, "Cảm ứng", "t sm"),
      R(10, 104, 150, 28, "s f2", 8), T(85, 123, "Sinh trưởng, phát triển", "t sm"), R(240, 104, 150, 28, "s f2", 8), T(315, 123, "Sinh sản", "t sm"),
      L(160, 30, 172, 50, "s"), L(240, 30, 228, 50, "s"), L(160, 110, 172, 90, "s"), L(240, 110, 228, 90, "s"), cap="Các quá trình sống liên quan chặt chẽ với nhau"),
  [(r"Giải thích mối quan hệ giữa các quá trình sống", r"Chỉ ra quá trình này cung cấp gì (chất, năng lượng, thông tin) cho quá trình kia.",
    [(r"Lấy ví dụ cây xanh để chứng minh cơ thể là một thể thống nhất.", [
      r"Trao đổi chất (quang hợp, hô hấp) cung cấp chất hữu cơ và năng lượng cho cây lớn lên (sinh trưởng) và ra hoa, tạo quả (sinh sản).",
      r"Cảm ứng (hướng sáng, hướng nước) giúp cây lấy được nhiều ánh sáng và nước ⇒ trao đổi chất tốt hơn.",
      r"Cây sinh trưởng, phát triển đến giai đoạn nhất định mới ra hoa, sinh sản.",
      r"Vậy các quá trình sống phối hợp, phụ thuộc lẫn nhau làm cây là một thể thống nhất."])]),
  ]),
 ]),
]

G = {"7": G7}
