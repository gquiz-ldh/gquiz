# Sổ tay Sinh học 12 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Sinh học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def box(x, y, w, h, lines, c="s f1"):
    """Hộp bo góc có 1–3 dòng chữ nhỏ ở giữa."""
    out = R(x, y, w, h, c, 7)
    if isinstance(lines, str): lines = [lines]
    y0 = y + h / 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines): out += T(x + w / 2, y0 + 14 * i, s, "t sm")
    return out

def chain(x, y, w, h, gap, items, c="s f1"):
    """Chuỗi hộp nối bằng mũi tên theo hàng ngang."""
    out = ""
    for i, it in enumerate(items):
        xi = x + i * (w + gap); out += box(xi, y, w, h, it, c)
        if i < len(items) - 1: out += Ar(xi + w + 1, y + h / 2, xi + w + gap - 1, y + h / 2)
    return out

def curve(fn, x0, x1, n=60):
    return [(x0 + (x1 - x0) * i / n, fn(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]

def axes(ox, oy, w, h, lx, ly):
    return (Ar(ox, oy, ox + w, oy, "s") + Ar(ox, oy, ox, oy - h, "s")
            + T(ox + w, oy + 16, lx, "t sm", "end") + T(ox + 6, oy - h + 4, ly, "t sm", "start"))

def bar_chrom(x, y, segs, w=22, h=18, c="s f1"):
    """NST vẽ thành dãy ô chữ (mỗi ô một đoạn gene); 'o' là tâm động."""
    out = ""; xi = x
    for s in segs:
        if s == "o": out += C(xi + 5, y + h / 2, 5, "s f2"); xi += 10; continue
        out += R(xi, y, w, h, c, 3) + T(xi + w / 2, y + h * 0.7, s, "t sm"); xi += w
    return out

def person(x, y, sex, ill=False, r=9):
    """Kí hiệu phả hệ: nam ô vuông, nữ hình tròn; bị bệnh tô đậm."""
    c = "s f2" if ill else "s"
    return R(x - r, y - r, 2 * r, 2 * r, c) if sex == "m" else C(x, y, r, c)

G12 = [
# ───────────────────────────── CHƯƠNG 1 ─────────────────────────────
CH(r"Chương 1. Di truyền phân tử", [
  r"Vật chất di truyền ở cấp phân tử là <b>DNA</b> (một số virus là RNA). DNA tự tái bản theo nguyên tắc <b>bổ sung</b> và <b>bán bảo toàn</b>.",
  r"Thông tin di truyền được biểu hiện theo sơ đồ <b>DNA → mRNA → protein → tính trạng</b> (phiên mã, dịch mã); sự biểu hiện gene được <b>điều hoà</b>.",
  r"<b>Đột biến gene</b> làm xuất hiện alen mới; <b>công nghệ gene</b> tạo DNA tái tổ hợp và sinh vật biến đổi gene phục vụ con người.",
 ], [
 U(r"DNA và cơ chế tái bản DNA", [
   r"<b>Cấu trúc DNA</b>: đại phân tử cấu tạo theo nguyên tắc đa phân, đơn phân là <b>nucleotide</b> gồm đường deoxyribose ($\mathrm{C_5H_{10}O_4}$), nhóm phosphate và một trong bốn base nitrogen <b>A, T, G, C</b>. Các nucleotide trên một mạch nối với nhau bằng <b>liên kết phosphodiester</b> tạo mạch có chiều $5' \to 3'$.",
   r"Mô hình <b>Watson – Crick (1953)</b>: hai mạch song song, <b>ngược chiều</b>, xoắn phải quanh một trục; các base giữa hai mạch liên kết theo <b>nguyên tắc bổ sung</b>: A – T bằng <b>2</b> liên kết hydrogen, G – C bằng <b>3</b> liên kết hydrogen. Mỗi chu kì xoắn gồm 10 cặp nucleotide, dài 3,4 nm; đường kính 2 nm.",
   r"Hệ quả nguyên tắc bổ sung: $A = T$, $G = C$; $\%A + \%G = 50\%$. Các công thức: tổng nucleotide $N = 2A + 2G$; chiều dài $L = \dfrac{N}{2} \times 3{,}4$ Å; số liên kết hydrogen $H = 2A + 3G$; khối lượng $M = N \times 300$ đvC.",
   r"<b>Chức năng</b> của DNA: mang, bảo quản và truyền đạt thông tin di truyền. Trình tự nucleotide đặc thù quy định trình tự amino acid của protein; DNA có thể bị biến đổi (đột biến) tạo nguồn biến dị.",
   r"<b>Tái bản DNA</b> diễn ra ở pha S của kì trung gian: enzyme <b>helicase</b> tháo xoắn tạo chạc tái bản; <b>primase</b> tổng hợp đoạn mồi RNA; <b>DNA polymerase</b> chỉ kéo dài mạch mới theo chiều $5' \to 3'$, nên trên một mạch khuôn mạch mới tổng hợp <b>liên tục</b>, trên mạch kia tổng hợp <b>gián đoạn</b> thành các <b>đoạn Okazaki</b>, sau đó được <b>ligase</b> nối lại.",
   r"Tái bản theo <b>nguyên tắc bổ sung</b> và <b>bán bảo toàn</b>: mỗi DNA con gồm một mạch cũ và một mạch mới. Nhân sơ có 1 đơn vị tái bản; nhân thực có <b>nhiều đơn vị tái bản</b> giúp nhân đôi nhanh. Sau $k$ lần tái bản từ 1 DNA: tạo $2^k$ DNA con, môi trường cung cấp $N(2^k - 1)$ nucleotide, chỉ có 2 DNA con còn chứa mạch cũ.",
  ], S(420, 180, L(20, 82, 200, 82, "s"), L(20, 98, 200, 98, "s"),
      L(40, 82, 40, 98, "s thin"), L(70, 82, 70, 98, "s thin"), L(100, 82, 100, 98, "s thin"), L(130, 82, 130, 98, "s thin"), L(160, 82, 160, 98, "s thin"),
      L(200, 82, 400, 30, "s"), L(200, 98, 400, 150, "s"),
      Ar(395, 44, 222, 89, "s a"),
      Ar(232, 98, 272, 108, "s a"), Ar(292, 113, 332, 124, "s a"), Ar(350, 128, 390, 139, "s a"),
      E(200, 90, 10, 14, "s f2"),
      T(100, 70, "DNA mẹ", "t sm"), T(200, 125, "helicase", "t sm"),
      T(110, 30, "mạch mới tổng hợp liên tục", "t sm a"), T(110, 150, "các đoạn Okazaki (gián đoạn)", "t sm a"),
      T(300, 170, "chiều tháo xoắn: chạc tiến sang trái", "t sm g"),
      cap="Chạc tái bản: một mạch mới tổng hợp liên tục, mạch kia gián đoạn (đoạn Okazaki)"),
  [(r"Tính các thông số cấu trúc của DNA (gene)", r"Dùng $A = T$, $G = C$, $N = 2A + 2G$, $\%A + \%G = 50\%$; $L = \dfrac{N}{2}\times 3{,}4$ Å; $H = 2A + 3G$.",
    [(r"Một gene có 3000 nucleotide, trong đó A chiếm 20%. Tính số nucleotide mỗi loại, chiều dài và số liên kết hydrogen của gene.", [
      r"$A = T = 20\% \times 3000 = 600$; $\%G = 50\% - 20\% = 30\%$ nên $G = C = 900$.",
      r"Chiều dài: $L = \dfrac{3000}{2} \times 3{,}4 = 5100$ Å $= 510$ nm.",
      r"Liên kết hydrogen: $H = 2 \cdot 600 + 3 \cdot 900 = 3900$.",
      r"Vậy gene có A = T = 600, G = C = 900; dài 5100 Å; có 3900 liên kết hydrogen."])]),
   (r"Tính số DNA con và nucleotide môi trường cung cấp khi tái bản", r"Từ 1 DNA tái bản $k$ lần: $2^k$ DNA con; nucleotide tự do mỗi loại cần $= (\text{số loại đó}) \times (2^k - 1)$; số DNA con chứa toàn nguyên liệu mới $= 2^k - 2$.",
    [(r"Một phân tử DNA có 2400 nucleotide, trong đó A = 480, tái bản 3 lần liên tiếp. Tính số DNA con, số nucleotide mỗi loại môi trường cung cấp và số DNA con được cấu tạo hoàn toàn từ nguyên liệu mới.", [
      r"Số DNA con: $2^3 = 8$.",
      r"$G = \dfrac{2400}{2} - 480 = 720$. Môi trường cung cấp: $A = T = 480 \times 7 = 3360$; $G = C = 720 \times 7 = 5040$ (tổng $2400 \times 7 = 16800$).",
      r"Theo nguyên tắc bán bảo toàn, 2 mạch cũ nằm ở 2 DNA con, nên số DNA con hoàn toàn mới là $8 - 2 = 6$.",
      r"Vậy có 8 DNA con; cần 3360 A, 3360 T, 5040 G, 5040 C; có 6 DNA con chứa toàn nguyên liệu mới."])]),
  ]),
 U(r"Gene, quá trình truyền đạt thông tin di truyền và hệ gene", [
   r"<b>Gene</b> là một đoạn DNA mang thông tin mã hoá một sản phẩm nhất định (chuỗi polypeptide hoặc phân tử RNA). Gene mã hoá protein gồm 3 vùng: <b>vùng điều hoà</b> (đầu 3' mạch khuôn, có promoter cho RNA polymerase bám), <b>vùng mã hoá</b>, <b>vùng kết thúc</b>. Gene nhân sơ thường <b>không phân mảnh</b>; gene nhân thực thường <b>phân mảnh</b> gồm các đoạn mã hoá (<b>exon</b>) xen các đoạn không mã hoá (<b>intron</b>).",
   r"<b>Phiên mã</b>: RNA polymerase bám promoter, tháo xoắn gene, tổng hợp RNA theo chiều $5' \to 3'$ dựa trên <b>mạch khuôn</b> ($3' \to 5'$) theo nguyên tắc bổ sung A – U, T – A, G – C, C – G. Ở nhân thực, mRNA sơ khai được <b>cắt bỏ intron, nối exon</b>, gắn mũ và đuôi poly A để thành mRNA trưởng thành rồi ra tế bào chất.",
   r"<b>Mã di truyền</b> là mã bộ ba: 3 nucleotide liên tiếp trên mRNA (codon) mã hoá 1 amino acid. Có $4^3 = 64$ codon: 61 codon mã hoá amino acid, 3 codon <b>kết thúc</b> UAA, UAG, UGA; <b>AUG</b> là codon mở đầu (mã hoá Met, ở nhân sơ là fMet). Đặc điểm: đọc liên tục không gối nhau; <b>đặc hiệu</b>; <b>thoái hoá</b> (nhiều codon cùng mã hoá một amino acid); <b>phổ biến</b> (gần như mọi loài dùng chung).",
   r"<b>Dịch mã</b> ở ribosome gồm: <b>khởi đầu</b> (tiểu phần nhỏ gắn mRNA, tRNA mang Met khớp AUG, tiểu phần lớn gắn vào); <b>kéo dài</b> (tRNA mang amino acid có anticodon khớp codon, liên kết peptide hình thành, ribosome dịch chuyển từng bộ ba); <b>kết thúc</b> khi gặp codon kết thúc. Nhiều ribosome cùng dịch mã một mRNA tạo <b>polysome</b>, tăng hiệu suất tổng hợp protein.",
   r"<b>Hệ gene</b> là toàn bộ vật chất di truyền (DNA) của một tế bào/cơ thể. Hệ gene người có khoảng 3,2 tỉ cặp nucleotide, khoảng 20 000 gene mã hoá protein (chỉ chiếm khoảng 1–2% hệ gene). Nghiên cứu hệ gene ứng dụng trong y học (chẩn đoán, thuốc theo gene), pháp y (giám định DNA), tiến hoá và chọn giống.",
  ], S(420, 130, chain(10, 30, 82, 46, 24, [["DNA", "(gene)"], ["mRNA"], ["Protein"], ["Tính", "trạng"]]),
      T(118, 22, "phiên mã", "t sm a"), T(224, 22, "dịch mã", "t sm a"), T(330, 22, "biểu hiện", "t sm a"),
      T(51, 104, "tái bản", "t sm g"), P([(30, 76), (30, 88), (72, 88), (72, 78)], "s g", False),
      T(210, 118, "mạch khuôn 3'–TAC–5' → codon 5'–AUG–3' → Met", "t sm"),
      cap="Dòng thông tin di truyền: DNA → mRNA → protein → tính trạng"),
  [(r"Xác định trình tự mRNA và chuỗi polypeptide", r"Mạch khuôn $3'\to5'$ → mRNA $5'\to3'$ bổ sung (A→U, T→A, G→C, C→G); chia mRNA thành bộ ba từ AUG; tra bảng mã đến codon kết thúc.",
    [(r"Mạch khuôn của một đoạn gene: 3'– TAC GGA TTC ACT –5'. Viết trình tự mRNA và chuỗi amino acid (biết CCU: Pro; AAG: Lys).", [
      r"mRNA bổ sung với mạch khuôn: 5'– AUG CCU AAG UGA –3'.",
      r"AUG: Met (mở đầu); CCU: Pro; AAG: Lys; UGA: codon kết thúc (không mã hoá amino acid).",
      r"Vậy mRNA là 5'–AUGCCUAAGUGA–3' và chuỗi polypeptide là Met – Pro – Lys."])]),
   (r"Tính số codon, số amino acid", r"Gene không phân mảnh có $N$ nucleotide → mRNA có $\dfrac{N}{2}$ nucleotide → $\dfrac{N}{6}$ codon; số amino acid trong chuỗi = số codon − 1 (trừ codon kết thúc); protein hoàn chỉnh bớt thêm 1 (cắt Met mở đầu).",
    [(r"Một gene vi khuẩn dài 3060 Å. Chuỗi polypeptide do gene mã hoá có bao nhiêu amino acid? Protein hoàn chỉnh có bao nhiêu amino acid?", [
      r"Số nucleotide của gene: $N = \dfrac{2 \times 3060}{3{,}4} = 1800$; mRNA có 900 nucleotide → $900 : 3 = 300$ codon.",
      r"Chuỗi polypeptide: $300 - 1 = 299$ amino acid (codon kết thúc không mã hoá).",
      r"Protein hoàn chỉnh cắt bỏ amino acid mở đầu: $299 - 1 = 298$.",
      r"Vậy chuỗi polypeptide có 299 amino acid, protein hoàn chỉnh có 298 amino acid."])]),
  ]),
 U(r"Điều hoà biểu hiện gene", [
   r"<b>Điều hoà biểu hiện gene</b> là điều khiển lượng sản phẩm của gene được tạo ra (gene có được phiên mã, dịch mã hay không, nhiều hay ít), giúp tế bào chỉ tổng hợp protein khi cần, tiết kiệm năng lượng và thích nghi với môi trường; ở sinh vật đa bào giúp <b>biệt hoá tế bào</b>.",
   r"<b>Mô hình operon lac</b> ở <i>E. coli</i> (Jacob và Monod, 1961). <b>Operon</b> gồm: vùng khởi động <b>P</b> (promoter), vùng vận hành <b>O</b> (operator) và các gene cấu trúc <b>Z, Y, A</b> mã hoá enzyme phân giải lactose. <b>Gene điều hoà lacI</b> nằm trước operon (không thuộc operon), tổng hợp <b>protein ức chế</b> (repressor).",
   r"<b>Khi môi trường không có lactose</b>: protein ức chế bám vào O, ngăn RNA polymerase → các gene Z, Y, A <b>không phiên mã</b>. <b>Khi có lactose</b>: lactose (dạng allolactose) gắn vào protein ức chế làm biến đổi cấu hình, nó không bám được O → RNA polymerase phiên mã Z, Y, A → enzyme phân giải lactose. Hết lactose, protein ức chế lại bám O.",
   r"Ở <b>sinh vật nhân thực</b>, điều hoà phức tạp hơn và diễn ra ở nhiều mức: trước phiên mã (đóng/tháo xoắn chromatin), phiên mã (các yếu tố phiên mã, trình tự tăng cường, bất hoạt), sau phiên mã (cắt nối RNA, thời gian tồn tại của mRNA), dịch mã và sau dịch mã (biến đổi, phân giải protein).",
   r"Ứng dụng: sản xuất protein tái tổ hợp (gắn gene cần biểu hiện sau promoter mạnh), chẩn đoán và điều trị ung thư (nhiều ung thư do gene điều hoà phân bào bị rối loạn biểu hiện).",
  ], S(420, 170, box(10, 70, 46, 30, "lacI"), L(56, 85, 100, 85, "s"),
      R(100, 70, 40, 30, "s f2", 4), T(120, 90, "P", "t b"), R(140, 70, 40, 30, "s f2", 4), T(160, 90, "O", "t b"),
      R(180, 70, 70, 30, "s f1", 4), T(215, 90, "Z", "t b"), R(250, 70, 70, 30, "s f1", 4), T(285, 90, "Y", "t b"), R(320, 70, 70, 30, "s f1", 4), T(355, 90, "A", "t b"),
      L(100, 112, 390, 112, "s g"), T(245, 126, "operon lac", "t sm g"),
      E(160, 40, 26, 14, "s f2"), T(160, 44, "ức chế", "t sm"), Ar(33, 70, 132, 44, "s a"),
      Ar(160, 55, 160, 68, "s a"),
      T(10, 152, "Không có lactose: protein ức chế bám O → Z, Y, A không phiên mã.", "t sm", "start"),
      T(10, 166, "Có lactose: chất cảm ứng làm ức chế rời O → phiên mã Z, Y, A.", "t sm a", "start"),
      cap="Cấu trúc operon lac và cơ chế điều hoà ở vi khuẩn E. coli"),
  [(r"Dự đoán hoạt động của operon lac", r"Xác định: protein ức chế có được tạo ra không, có bám được O không, có nhận được lactose không; RNA polymerase có bám được P không → kết luận Z, Y, A có phiên mã không.",
    [(r"Một chủng <i>E. coli</i> bị đột biến ở vùng vận hành O làm protein ức chế không bám được vào O. Operon lac của chủng này hoạt động thế nào khi môi trường có và không có lactose?", [
      r"Protein ức chế vẫn được tạo ra nhưng không thể gắn vào O dù không có lactose.",
      r"RNA polymerase luôn bám P và phiên mã các gene Z, Y, A.",
      r"Vậy operon phiên mã liên tục cả khi có và không có lactose (lãng phí năng lượng khi không có lactose)."]),
     (r"Gene điều hoà lacI bị đột biến làm protein ức chế không còn liên kết được với lactose (nhưng vẫn bám O). Điều gì xảy ra khi có lactose?", [
      r"Protein ức chế không nhận lactose nên không biến đổi cấu hình, luôn bám vào O.",
      r"RNA polymerase bị cản trở, Z, Y, A không phiên mã.",
      r"Vậy operon luôn bị đóng, vi khuẩn không sử dụng được lactose."])]),
  ]),
 U(r"Đột biến gene", [
   r"<b>Đột biến gene</b> là những biến đổi trong cấu trúc của gene, thường liên quan đến một cặp nucleotide (<b>đột biến điểm</b>). Các dạng: <b>thay thế</b> một cặp nucleotide, <b>mất</b> một cặp, <b>thêm</b> một cặp. Cá thể mang đột biến đã biểu hiện ra kiểu hình gọi là <b>thể đột biến</b>.",
   r"<b>Hậu quả ở cấp phân tử</b>: thay thế có thể là <b>đột biến im lặng</b> (codon mới cùng mã hoá amino acid cũ, do mã thoái hoá), <b>sai nghĩa</b> (đổi 1 amino acid), <b>vô nghĩa</b> (tạo codon kết thúc sớm). Mất hoặc thêm 1 cặp gây <b>dịch khung</b>, làm thay đổi toàn bộ các amino acid từ điểm đột biến trở đi → thường hậu quả nặng.",
   r"<b>Nguyên nhân</b>: sai sót ngẫu nhiên khi tái bản (base dạng hiếm kết cặp sai); tác nhân <b>vật lí</b> (tia UV gây dimer thymine, tia X, tia gamma), <b>hoá học</b> (5-bromouracil gây thay A – T thành G – C, EMS…), <b>sinh học</b> (một số virus). Tần số đột biến ở từng gene thấp ($10^{-6}$ – $10^{-4}$) nhưng hệ gene có nhiều gene nên tổng số đột biến lớn.",
   r"<b>Vai trò</b>: đa số đột biến gene trung tính hoặc có hại; tuy vậy đột biến tạo ra <b>alen mới</b> – nguồn nguyên liệu sơ cấp của tiến hoá và chọn giống. Ví dụ: bệnh <b>hồng cầu hình liềm</b> do thay thế cặp A – T bằng T – A ở codon thứ 6 gene β-globin (GAG → GTG), glutamic acid được thay bằng valine.",
   r"Tế bào có các <b>hệ thống sửa chữa DNA</b> (DNA polymerase đọc sửa, enzyme cắt bỏ đoạn hỏng) nên phần lớn sai hỏng được sửa; chỉ sai hỏng không được sửa mới thành đột biến.",
  ], S(420, 170, table(10, 8, [["Dạng", "Số nu", "Chiều dài", "Liên kết H"],
                                ["Mất 1 cặp A – T", "−2", "−3,4 Å", "−2"],
                                ["Mất 1 cặp G – C", "−2", "−3,4 Å", "−3"],
                                ["Thêm 1 cặp A – T", "+2", "+3,4 Å", "+2"],
                                ["Thay A – T bằng G – C", "0", "0", "+1"],
                                ["Thay G – C bằng A – T", "0", "0", "−1"]], [150, 70, 90, 90], rh=25),
      cap="Thay đổi cấu trúc gene ở các dạng đột biến điểm"),
  [(r"Xác định dạng đột biến điểm", r"So sánh tổng nucleotide (hoặc chiều dài) và số liên kết hydrogen trước – sau đột biến: chiều dài không đổi → thay thế; ±2 nu → mất/thêm; H thay đổi ±1 → thay A – T ↔ G – C.",
    [(r"Một gene có 3900 liên kết hydrogen. Sau đột biến, chiều dài gene không đổi nhưng có 3901 liên kết hydrogen. Xác định dạng đột biến.", [
      r"Chiều dài không đổi → số nucleotide không đổi → đột biến thay thế.",
      r"Số liên kết hydrogen tăng 1 → một cặp A – T (2 liên kết) được thay bằng G – C (3 liên kết).",
      r"Vậy đây là đột biến thay thế một cặp A – T bằng một cặp G – C."])]),
   (r"Xác định hậu quả của đột biến trên chuỗi polypeptide", r"Viết lại codon sau đột biến; so với bảng mã: cùng amino acid → im lặng; khác → sai nghĩa; thành UAA/UAG/UGA → vô nghĩa; mất/thêm → dịch khung.",
    [(r"Trên mRNA, codon thứ 5 là UGG (Trp). Đột biến thay G thứ ba thành A. Hậu quả với chuỗi polypeptide?", [
      r"Codon mới là UGA – codon kết thúc.",
      r"Dịch mã dừng ở codon thứ 5, chuỗi chỉ còn 4 amino acid.",
      r"Vậy đây là đột biến vô nghĩa, tạo chuỗi polypeptide ngắn, thường mất chức năng."])]),
  ]),
 U(r"Công nghệ gene. Thực hành tách chiết DNA", [
   r"<b>Công nghệ gene</b> là quy trình tạo ra tế bào hoặc sinh vật có gene bị biến đổi hoặc có thêm gene mới. Trung tâm là kĩ thuật tạo <b>DNA tái tổ hợp</b>: phân tử DNA nhỏ được lắp ráp từ đoạn DNA của tế bào cho (gene cần chuyển) với <b>vector</b> (plasmid, virus).",
   r"Các bước: (1) <b>tách</b> DNA chứa gene cần chuyển và vector; (2) <b>cắt</b> bằng cùng một <b>enzyme giới hạn</b> (restriction enzyme) tạo đầu dính khớp nhau; (3) <b>nối</b> bằng <b>DNA ligase</b> tạo DNA tái tổ hợp; (4) <b>chuyển</b> vào tế bào nhận (biến nạp, tải nạp, vi tiêm…); (5) <b>chọn lọc</b> tế bào mang DNA tái tổ hợp nhờ <b>gene đánh dấu</b> (gene kháng kháng sinh, gene phát sáng) rồi nhân dòng.",
   r"<b>Thành tựu</b>: vi khuẩn <i>E. coli</i> sản xuất <b>insulin</b> người, hormone sinh trưởng, vaccine; cây trồng biến đổi gene (bông, ngô mang gene Bt kháng sâu; lúa “gạo vàng” tổng hợp β-carotene); động vật chuyển gene (cừu, dê cho sữa chứa protein người); liệu pháp gene; giám định DNA trong pháp y.",
   r"<b>Thực hành tách chiết DNA</b> (từ gan gà, chuối, súp lơ…): nghiền mẫu; thêm <b>nước rửa bát</b> (chất tẩy phá màng tế bào, màng nhân), <b>muối ăn</b> (giúp DNA tách khỏi protein, kết tụ); thêm <b>nước ép dứa</b> (enzyme bromelain phân giải protein); lọc lấy dịch rồi rót nhẹ <b>cồn lạnh</b> (ethanol 90°) lên trên → DNA kết tủa thành sợi trắng đục ở ranh giới hai lớp.",
   r"<b>An toàn sinh học và đạo đức</b>: cần đánh giá nguy cơ sinh vật biến đổi gene với sức khoẻ và môi trường (phát tán gene, ảnh hưởng đa dạng sinh học), dán nhãn thực phẩm biến đổi gene, cấm can thiệp hệ gene người vì mục đích phi y học.",
  ], S(420, 160, chain(6, 20, 70, 44, 14, [["Tách gene", "+ vector"], ["Cắt bằng", "enzyme", "giới hạn"], ["Nối bằng", "ligase"], ["Chuyển vào", "tế bào", "nhận"], ["Chọn lọc,", "nhân dòng"]]),
      C(100, 120, 24, "s"), T(100, 124, "plasmid", "t sm"), R(150, 110, 60, 18, "s f2", 3), T(180, 123, "gene", "t sm"),
      Ar(218, 120, 262, 120, "s a"), C(310, 120, 24, "s"), R(296, 93, 30, 12, "s f2", 3), T(352, 152, "DNA tái tổ hợp", "t sm a"), T(100, 158, "vector", "t sm g"),
      cap="Các bước tạo DNA tái tổ hợp và chuyển gene"),
  [(r"Trình tự và vai trò các bước trong công nghệ gene", r"Nhớ chuỗi: tách → cắt (enzyme giới hạn) → nối (ligase) → chuyển → chọn lọc (gene đánh dấu). Mỗi enzyme/vật liệu gắn với một bước.",
    [(r"Vì sao phải dùng cùng một loại enzyme giới hạn để cắt gene cần chuyển và plasmid? Vai trò của gene kháng kháng sinh trên plasmid là gì?", [
      r"Cùng enzyme giới hạn nhận biết và cắt cùng trình tự → tạo các đầu dính bổ sung với nhau, nhờ đó gene và plasmid khớp nối được.",
      r"Sau khi chuyển, chỉ một phần tế bào nhận được plasmid; nuôi trên môi trường có kháng sinh thì chỉ tế bào mang plasmid (có gene kháng) sống sót.",
      r"Vậy dùng cùng enzyme để tạo đầu dính khớp nhau; gene kháng kháng sinh là gene đánh dấu để chọn lọc tế bào mang DNA tái tổ hợp."])]),
   (r"Giải thích các thao tác tách chiết DNA", r"Gắn mỗi hoá chất với mục đích: phá màng – tách protein – kết tủa DNA.",
    [(r"Trong thí nghiệm tách chiết DNA từ gan gà, nếu không dùng cồn lạnh thì có quan sát được DNA không? Vì sao?", [
      r"DNA tan trong dung dịch nước muối nên sau khi phá tế bào, DNA ở trạng thái hoà tan, không nhìn thấy.",
      r"Cồn làm giảm độ tan của DNA, khiến các phân tử DNA kết tụ thành búi sợi nhìn thấy được; cồn lạnh giúp kết tủa tốt hơn và hạn chế enzyme phân huỷ DNA.",
      r"Vậy nếu không có cồn lạnh sẽ không quan sát được sợi DNA."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 2 ─────────────────────────────
CH(r"Chương 2. Di truyền nhiễm sắc thể", [
  r"Nhiễm sắc thể (NST) là vật chất mang gene; sự phân li, tổ hợp của NST trong giảm phân và thụ tinh là <b>cơ sở tế bào học</b> của các quy luật di truyền.",
  r"Các quy luật: phân li, phân li độc lập (Mendel); tương tác gene, gene đa hiệu; liên kết gene và hoán vị gene (Morgan); di truyền liên kết với giới tính.",
  r"<b>Đột biến NST</b> (cấu trúc, số lượng) làm thay đổi số lượng, vị trí gene, thường gây hậu quả nặng nhưng cũng được ứng dụng trong chọn giống.",
 ], [
 U(r"Cấu trúc và chức năng của nhiễm sắc thể", [
   r"Ở sinh vật nhân thực, NST được cấu tạo từ <b>DNA và protein histone</b>. Đơn vị cơ sở là <b>nucleosome</b>: khoảng 146 cặp nucleotide quấn quanh khối 8 phân tử histone khoảng $1\tfrac{3}{4}$ vòng; giữa hai nucleosome là đoạn DNA nối.",
   r"Các mức xoắn: chuỗi xoắn kép (2 nm) → <b>sợi cơ bản</b> (10 nm) → <b>sợi nhiễm sắc</b> (30 nm) → vùng xếp cuộn (300 nm) → <b>chromatid</b> (700 nm). Ở kì giữa, NST kép gồm 2 chromatid dính nhau ở tâm động, đường kính khoảng 1400 nm. Nhờ đóng xoắn, DNA dài hàng mét được xếp gọn trong nhân và dễ phân chia.",
   r"Mỗi NST có: <b>tâm động</b> (nơi gắn vi ống thoi phân bào, giúp NST di chuyển về các cực), <b>đầu mút</b> (telomere, bảo vệ, giúp NST không dính nhau), các <b>trình tự khởi đầu tái bản</b>. Vị trí xác định của gene trên NST gọi là <b>locus</b>.",
   r"Mỗi loài có <b>bộ NST đặc trưng</b> về số lượng, hình thái, cấu trúc: người $2n = 46$, ruồi giấm $2n = 8$, lúa $2n = 24$, ngô $2n = 20$, đậu Hà Lan $2n = 14$. Trong tế bào lưỡng bội, NST tồn tại thành từng cặp <b>tương đồng</b> (một từ bố, một từ mẹ); có <b>NST thường</b> và <b>NST giới tính</b>.",
   r"<b>Chức năng</b>: lưu giữ, bảo quản, truyền đạt thông tin di truyền; bộ NST được duy trì ổn định qua các thế hệ tế bào nhờ <b>nguyên phân</b> và qua các thế hệ cơ thể nhờ <b>giảm phân và thụ tinh</b>; mức độ đóng xoắn còn tham gia điều hoà hoạt động gene.",
  ], S(420, 160, chain(6, 16, 70, 44, 14, [["Xoắn kép", "2 nm"], ["Sợi cơ bản", "10 nm"], ["Sợi nhiễm", "sắc 30 nm"], ["Vùng cuộn", "300 nm"], ["Chromatid", "700 nm"]]),
      L(20, 110, 400, 110, "s thin"),
      E(70, 110, 22, 16, "s f2"), E(170, 110, 22, 16, "s f2"), E(270, 110, 22, 16, "s f2"), E(370, 110, 22, 16, "s f2"),
      T(70, 114, "histone", "t sm"), T(170, 114, "histone", "t sm"), T(270, 114, "histone", "t sm"), T(370, 114, "histone", "t sm"),
      T(120, 136, "DNA nối", "t sm g"),
      T(210, 148, "nucleosome = 8 histone + khoảng 146 cặp nucleotide", "t sm a"),
      cap="Các mức cấu trúc siêu hiển vi của nhiễm sắc thể"),
  [(r"Xác định số NST, chromatid, tâm động trong phân bào", r"Kì trung gian (sau pha S) đến kì giữa: $2n$ NST kép, $4n$ chromatid, $2n$ tâm động. Kì sau nguyên phân: $4n$ NST đơn. Kết thúc: mỗi tế bào con $2n$ NST đơn.",
    [(r"Ruồi giấm có $2n = 8$. Một tế bào đang ở kì giữa và kì sau của nguyên phân có bao nhiêu NST, chromatid, tâm động?", [
      r"Kì giữa: 8 NST kép → 16 chromatid, 8 tâm động.",
      r"Kì sau: các chromatid tách nhau thành 16 NST đơn, 0 chromatid, 16 tâm động.",
      r"Vậy kì giữa: 8 NST kép, 16 chromatid, 8 tâm động; kì sau: 16 NST đơn, 0 chromatid, 16 tâm động."])]),
  ]),
 U(r"Học thuyết di truyền Mendel", [
   r"<b>Phương pháp phân tích con lai</b> của Mendel (thí nghiệm trên đậu Hà Lan): tạo các <b>dòng thuần chủng</b>; lai các dòng khác nhau về một hoặc vài tính trạng; theo dõi sự di truyền ở F1, F2, F3; dùng <b>toán xác suất thống kê</b> phân tích số liệu, đưa ra giả thuyết và kiểm chứng bằng <b>lai phân tích</b>.",
   r"<b>Quy luật phân li</b>: mỗi tính trạng do một cặp <b>nhân tố di truyền</b> (cặp alen) quy định; khi giảm phân, các alen của cặp <b>phân li đồng đều</b> về các giao tử, mỗi giao tử chỉ chứa một alen. P thuần chủng tương phản → F1 đồng tính trội; F2: kiểu gene $1AA : 2Aa : 1aa$, kiểu hình $3$ trội $: 1$ lặn. Cơ sở tế bào học: sự phân li của cặp NST tương đồng trong giảm phân.",
   r"<b>Quy luật phân li độc lập</b>: các cặp alen nằm trên các cặp NST tương đồng khác nhau thì phân li độc lập trong giảm phân. F1 dị hợp 2 cặp tự thụ cho F2: $9 : 3 : 3 : 1$ = $(3 : 1)^2$. Với $n$ cặp gene dị hợp phân li độc lập: số giao tử $2^n$; số kiểu gene $3^n$; số kiểu hình $2^n$; tỉ lệ kiểu hình $(3 : 1)^n$.",
   r"<b>Lai phân tích</b>: lai cá thể mang tính trạng trội với cá thể mang tính trạng lặn. Đời con đồng tính → cá thể trội đồng hợp ($AA$); đời con phân li $1 : 1$ → dị hợp ($Aa$). Ý nghĩa: phân li độc lập tạo nhiều <b>biến dị tổ hợp</b> – nguồn nguyên liệu cho tiến hoá, chọn giống; giúp dự đoán kết quả lai.",
  ], S(420, 150, T(110, 18, "P: Aa × Aa", "t b"),
      table(20, 30, [["Giao tử", "A", "a"], ["A", "AA", "Aa"], ["a", "Aa", "aa"]], [70, 60, 60], rh=34),
      T(230, 60, "F2 kiểu gene:", "t sm b", "start"), T(230, 78, "1 AA : 2 Aa : 1 aa", "t sm", "start"),
      T(230, 106, "F2 kiểu hình:", "t sm b", "start"), T(230, 124, "3 trội : 1 lặn", "t sm a", "start"),
      cap="Bảng Punnett phép lai một cặp tính trạng Aa × Aa"),
  [(r"Tính tỉ lệ kiểu gene, kiểu hình khi các gene phân li độc lập", r"Tách riêng từng cặp gene, tính tỉ lệ ở mỗi cặp rồi <b>nhân</b> các tỉ lệ với nhau.",
    [(r"Cho phép lai $AaBbDd \times AaBbDd$, mỗi gene quy định một tính trạng, trội hoàn toàn, phân li độc lập. Tính tỉ lệ đời con có kiểu hình trội cả 3 tính trạng và tỉ lệ kiểu gene $AaBbDd$.", [
      r"Mỗi cặp $Aa \times Aa$ cho $\tfrac{3}{4}$ trội, $\tfrac{1}{4}$ lặn và $\tfrac{1}{2}$ dị hợp.",
      r"Trội cả 3 tính trạng: $\left(\tfrac{3}{4}\right)^3 = \tfrac{27}{64}$.",
      r"Kiểu gene $AaBbDd$: $\left(\tfrac{1}{2}\right)^3 = \tfrac{1}{8}$.",
      r"Vậy tỉ lệ kiểu hình trội cả 3 tính trạng là $\tfrac{27}{64}$, tỉ lệ kiểu gene $AaBbDd$ là $\tfrac{1}{8}$."])]),
   (r"Xác định kiểu gene bằng lai phân tích", r"Đời con của lai phân tích phản ánh tỉ lệ giao tử của cá thể trội.",
    [(r"Ở đậu Hà Lan, hạt vàng (A) trội hoàn toàn so với hạt xanh (a). Lai cây hạt vàng với cây hạt xanh thu được 50% hạt vàng : 50% hạt xanh. Xác định kiểu gene cây hạt vàng.", [
      r"Cây hạt xanh $aa$ chỉ cho giao tử $a$.",
      r"Đời con phân li $1 : 1$ → cây hạt vàng cho 2 loại giao tử $A$ và $a$ với tỉ lệ bằng nhau.",
      r"Vậy cây hạt vàng có kiểu gene dị hợp $Aa$."])]),
  ]),
 U(r"Mở rộng học thuyết Mendel", [
   r"<b>Tương tác giữa các alen của cùng một gene</b>: <b>trội không hoàn toàn</b> – dị hợp có kiểu hình trung gian (hoa phấn: $AA$ đỏ, $Aa$ hồng, $aa$ trắng; F2 phân li $1 : 2 : 1$); <b>đồng trội</b> – cả hai alen cùng biểu hiện (nhóm máu AB); <b>gene đa alen</b> – gene có nhiều hơn 2 alen trong quần thể (nhóm máu ABO do $I^A, I^B, I^O$); <b>gene gây chết</b> làm thay đổi tỉ lệ (ví dụ $2 : 1$).",
   r"<b>Tương tác giữa các gene không alen</b>: nhiều gene cùng quy định một tính trạng. <b>Tương tác bổ sung</b>: $9 : 7$; $9 : 6 : 1$; $9 : 3 : 3 : 1$ (hình dạng mào gà). <b>Tương tác át chế</b>: $12 : 3 : 1$, $13 : 3$ (át chế trội), $9 : 3 : 4$ (át chế lặn). <b>Tương tác cộng gộp</b>: mỗi alen trội góp phần như nhau, ví dụ màu hạt lúa mì đỏ đậm → trắng, F2 $15 : 1$ hoặc phân bố liên tục; thường gặp ở <b>tính trạng số lượng</b> (năng suất, chiều cao).",
   r"Dấu hiệu nhận biết tương tác gene: một tính trạng nhưng F2 có <b>16 tổ hợp</b> (tổng tỉ lệ bằng 16) → F1 dị hợp 2 cặp gene phân li độc lập.",
   r"<b>Gene đa hiệu</b>: một gene ảnh hưởng đến nhiều tính trạng. Ví dụ alen $HbS$ gây hồng cầu hình liềm dẫn đến thiếu máu, tổn thương tim, thận, não… Gene đa hiệu giải thích vì sao đột biến ở một gene có thể làm biến đổi hàng loạt tính trạng.",
  ], S(420, 180, table(10, 8, [["Kiểu tương tác", "Tỉ lệ F2", "Ví dụ"],
                                ["Bổ sung", "9 : 7", "màu hoa đậu thơm"],
                                ["Bổ sung", "9 : 6 : 1", "hình dạng quả bí"],
                                ["Át chế trội", "12 : 3 : 1", "màu lông ngựa"],
                                ["Át chế trội", "13 : 3", "màu lông gà"],
                                ["Át chế lặn", "9 : 3 : 4", "màu lông chuột"],
                                ["Cộng gộp", "15 : 1", "màu hạt lúa mì"]], [130, 100, 170], rh=24),
      cap="Các kiểu tương tác gene không alen thường gặp (F1 dị hợp 2 cặp tự thụ)"),
  [(r"Nhận dạng kiểu tương tác gene từ tỉ lệ F2", r"Cộng các số trong tỉ lệ: bằng 16 → 2 cặp gene tương tác; đối chiếu với các tỉ lệ biến đổi của $9 : 3 : 3 : 1$; quy ước gene theo nhóm $A\text{-}B\text{-}$, $A\text{-}bb$, $aaB\text{-}$, $aabb$.",
    [(r"Lai hai dòng đậu thơm hoa trắng thuần chủng được F1 toàn hoa đỏ. F1 tự thụ, F2 có 902 hoa đỏ : 701 hoa trắng. Giải thích và viết kiểu gene P.", [
      r"Tỉ lệ $902 : 701 \approx 9 : 7$, tổng 16 tổ hợp → F1 dị hợp 2 cặp $AaBb$, tính trạng do 2 gene tương tác.",
      r"Quy ước: $A\text{-}B\text{-}$ hoa đỏ (có cả 2 alen trội bổ sung); $A\text{-}bb$, $aaB\text{-}$, $aabb$ hoa trắng.",
      r"P thuần chủng hoa trắng cho F1 $AaBb$ nên P: $AAbb \times aaBB$.",
      r"Vậy màu hoa di truyền theo tương tác bổ sung kiểu $9 : 7$, P: $AAbb$ (trắng) $\times$ $aaBB$ (trắng)."])]),
   (r"Bài toán nhóm máu (đa alen, đồng trội)", r"Nhóm A: $I^AI^A$, $I^AI^O$; nhóm B: $I^BI^B$, $I^BI^O$; nhóm AB: $I^AI^B$; nhóm O: $I^OI^O$.",
    [(r"Bố nhóm máu A, mẹ nhóm máu B sinh con đầu lòng nhóm máu O. Xác suất họ sinh con thứ hai nhóm máu AB là bao nhiêu?", [
      r"Con nhóm O ($I^OI^O$) nhận $I^O$ từ cả bố và mẹ → bố $I^AI^O$, mẹ $I^BI^O$.",
      r"Bố cho $\tfrac{1}{2} I^A$, mẹ cho $\tfrac{1}{2} I^B$ → con $I^AI^B$ với xác suất $\tfrac{1}{2}\cdot\tfrac{1}{2} = \tfrac{1}{4}$.",
      r"Vậy xác suất sinh con thứ hai nhóm máu AB là $\tfrac{1}{4}$ (25%)."])]),
  ]),
 U(r"Liên kết gene và hoán vị gene", [
   r"<b>Liên kết gene</b> (Morgan, ruồi giấm): các gene nằm trên cùng một NST di truyền cùng nhau tạo thành <b>nhóm gene liên kết</b>; số nhóm liên kết bằng số NST trong bộ đơn bội ($n$). Liên kết hoàn toàn hạn chế biến dị tổ hợp, giúp duy trì các nhóm tính trạng tốt đi kèm nhau.",
   r"Thí nghiệm của Morgan: P thân xám, cánh dài × thân đen, cánh cụt → F1 toàn xám, dài. Lai phân tích <b>ruồi đực F1</b> → $1$ xám, dài $: 1$ đen, cụt (liên kết hoàn toàn). Lai phân tích <b>ruồi cái F1</b> → 41,5% xám, dài : 41,5% đen, cụt : 8,5% xám, cụt : 8,5% đen, dài (có hoán vị gene).",
   r"<b>Hoán vị gene</b>: ở kì đầu giảm phân I, các chromatid không chị em trong cặp NST tương đồng có thể <b>trao đổi chéo</b> đoạn tương ứng, làm đổi chỗ các alen, tạo <b>giao tử hoán vị</b>. <b>Tần số hoán vị</b> $f$ = tổng tỉ lệ các giao tử hoán vị, $0 < f \le 50\%$. Với kiểu gene $\dfrac{AB}{ab}$: $AB = ab = \dfrac{1 - f}{2}$; $Ab = aB = \dfrac{f}{2}$.",
   r"Tần số hoán vị phản ánh <b>khoảng cách tương đối</b> giữa hai gene: gene càng xa, $f$ càng lớn. Quy ước $1\%$ hoán vị $= 1$ cM (centiMorgan). Từ đó lập <b>bản đồ di truyền</b>, giúp dự đoán tần số tổ hợp gene mới, rút ngắn thời gian chọn giống. Hoán vị gene làm tăng biến dị tổ hợp.",
  ], S(420, 170, L(30, 30, 170, 30, "s"), P([(30, 50), (85, 50), (115, 80), (170, 80)], "s a", False),
      P([(30, 80), (85, 80), (115, 50), (170, 50)], "s", False), L(30, 100, 170, 100, "s"),
      T(18, 34, "A", "t b"), T(18, 54, "A", "t b"), T(18, 84, "a", "t b"), T(18, 104, "a", "t b"),
      T(182, 34, "B", "t b"), T(182, 54, "B", "t b"), T(182, 84, "b", "t b"), T(182, 104, "b", "t b"),
      Ar(200, 65, 250, 65, "s a"),
      T(260, 34, "AB: liên kết", "t sm", "start"), T(260, 54, "aB: hoán vị", "t sm a", "start"),
      T(260, 84, "Ab: hoán vị", "t sm a", "start"), T(260, 104, "ab: liên kết", "t sm", "start"),
      T(10, 140, "Giao tử liên kết: AB = ab = (1 − f)/2", "t sm", "start"),
      T(10, 158, "Giao tử hoán vị: Ab = aB = f/2", "t sm a", "start"),
      cap="Trao đổi chéo giữa hai chromatid không chị em tạo giao tử hoán vị"),
  [(r"Tính tỉ lệ giao tử và đời con khi có hoán vị gene", r"Viết giao tử liên kết $\dfrac{1-f}{2}$, giao tử hoán vị $\dfrac{f}{2}$; lai phân tích thì tỉ lệ kiểu hình đời con bằng tỉ lệ giao tử của cơ thể dị hợp.",
    [(r"Cơ thể có kiểu gene $\dfrac{AB}{ab}$, tần số hoán vị 20%, lai phân tích. Tính tỉ lệ kiểu hình ở đời con (A, B trội hoàn toàn).", [
      r"Giao tử: $AB = ab = \dfrac{1 - 0{,}2}{2} = 40\%$; $Ab = aB = 10\%$.",
      r"Cơ thể $\dfrac{ab}{ab}$ chỉ cho giao tử $ab$, nên kiểu hình đời con theo tỉ lệ giao tử trên.",
      r"Vậy đời con: 40% trội – trội : 40% lặn – lặn : 10% trội – lặn : 10% lặn – trội."])]),
   (r"Tính tần số hoán vị và khoảng cách gene", r"$f$ = tổng tỉ lệ các kiểu hình chiếm tỉ lệ nhỏ (do giao tử hoán vị) trong phép lai phân tích; khoảng cách = $f$ (cM).",
    [(r"Lai phân tích ruồi cái F1 thân xám, cánh dài dị hợp được: 965 xám, dài : 944 đen, cụt : 206 xám, cụt : 185 đen, dài. Tính tần số hoán vị và khoảng cách giữa hai gene.", [
      r"Tổng: $965 + 944 + 206 + 185 = 2300$.",
      r"Hai lớp ít (do hoán vị): $206 + 185 = 391$ → $f = \dfrac{391}{2300} = 17\%$.",
      r"Vậy tần số hoán vị là 17%, hai gene cách nhau 17 cM."])]),
  ]),
 U(r"Di truyền giới tính và di truyền liên kết với giới tính", [
   r"<b>NST giới tính</b> chứa gene quy định giới tính và cả gene quy định tính trạng thường. Các kiểu xác định giới tính: <b>XX cái – XY đực</b> (người, thú, ruồi giấm); <b>ZZ đực – ZW cái</b> (chim, bướm, một số bò sát, cá); <b>XX cái – XO đực</b> (châu chấu). Tỉ lệ đực : cái xấp xỉ $1 : 1$ do giới dị giao tạo 2 loại giao tử với tỉ lệ bằng nhau.",
   r"Giới tính còn chịu ảnh hưởng của môi trường và hormone: nhiệt độ ấp trứng ở rùa, cá sấu; một số cá có thể chuyển giới; dùng hormone điều khiển giới tính cá (tạo cá rô phi đơn tính đực).",
   r"<b>Gene trên X không có alen trên Y</b> (Morgan, màu mắt ruồi giấm): kết quả <b>lai thuận và lai nghịch khác nhau</b>; tính trạng lặn biểu hiện nhiều ở giới dị giao (XY); gene di truyền <b>chéo</b>: bố truyền X cho con gái, mẹ truyền X cho con trai. Ví dụ ở người: <b>mù màu đỏ – lục</b>, <b>máu khó đông</b> (hemophilia A).",
   r"<b>Gene trên Y không có alen trên X</b>: tính trạng chỉ biểu hiện ở giới XY và di truyền <b>thẳng</b> từ bố cho con trai (ví dụ gene SRY quy định tinh hoàn).",
   r"<b>Ứng dụng</b>: dựa vào tính trạng liên kết giới tính để <b>phân biệt đực, cái từ sớm</b> (ví dụ màu lông gà con, màu trứng tằm) giúp chăn nuôi hiệu quả; tư vấn di truyền các bệnh liên kết X.",
  ], S(420, 150, T(120, 18, r"$X^AX^a \times X^AY$", "t b"),
      table(20, 30, [["Giao tử", "$X^A$", "$Y$"], ["$X^A$", "$X^AX^A$", "$X^AY$"], ["$X^a$", "$X^AX^a$", "$X^aY$"]], [70, 70, 70], rh=34),
      T(250, 56, "Con gái: 100% bình thường", "t sm", "start"), T(250, 74, "(50% mang gene)", "t sm g", "start"),
      T(250, 104, "Con trai: 50% bình thường,", "t sm", "start"), T(250, 122, "50% mắc bệnh", "t sm a", "start"),
      cap="Mẹ mang gene lặn liên kết X (mù màu, máu khó đông) × bố bình thường"),
  [(r"Bài tập di truyền liên kết với NST X", r"Viết kiểu gene có gắn X, Y ($X^AX^a$, $X^aY$…); con trai nhận X từ mẹ, Y từ bố; con gái nhận một X từ bố, một X từ mẹ.",
    [(r"Bố mẹ đều nhìn màu bình thường sinh một con trai mù màu. Tính xác suất cặp vợ chồng này sinh con tiếp theo là con trai mù màu.", [
      r"Con trai mù màu $X^aY$ nhận $X^a$ từ mẹ → mẹ bình thường có kiểu gene $X^AX^a$; bố $X^AY$.",
      r"$X^AX^a \times X^AY$ → $\tfrac{1}{4}X^AX^A : \tfrac{1}{4}X^AX^a : \tfrac{1}{4}X^AY : \tfrac{1}{4}X^aY$.",
      r"Vậy xác suất sinh con trai mù màu là $\tfrac{1}{4}$ (25%)."]),
     (r"Ở gà, gene trội A trên Z quy định lông vằn, a – lông không vằn. Phép lai nào giúp phân biệt trống, mái ngay khi mới nở?", [
      r"Ở gà: trống ZZ, mái ZW. Chọn gà trống không vằn $Z^aZ^a$ lai với gà mái vằn $Z^AW$.",
      r"Đời con: trống $Z^AZ^a$ (vằn), mái $Z^aW$ (không vằn).",
      r"Vậy dùng phép lai $Z^aZ^a \times Z^AW$: gà con lông vằn là trống, không vằn là mái."])]),
  ]),
 U(r"Đột biến nhiễm sắc thể", [
   r"<b>Đột biến cấu trúc NST</b>: <b>mất đoạn</b> (giảm số gene, thường gây chết hoặc giảm sức sống; ví dụ mất đoạn NST số 5 gây hội chứng tiếng mèo kêu), <b>lặp đoạn</b> (tăng số bản sao gene, ví dụ lặp đoạn gene amylase ở lúa đại mạch tăng hoạt tính enzyme), <b>đảo đoạn</b> (đoạn NST quay 180°, ít ảnh hưởng sức sống, góp phần hình thành loài), <b>chuyển đoạn</b> (trao đổi đoạn trong một NST hoặc giữa các NST không tương đồng).",
   r"<b>Đột biến lệch bội</b>: thay đổi số lượng ở một hay một số cặp NST: thể ba ($2n + 1$), thể một ($2n - 1$), thể bốn ($2n + 2$), thể không ($2n - 2$). Cơ chế: một hay vài cặp NST <b>không phân li</b> trong giảm phân tạo giao tử $n + 1$, $n - 1$. Ở người: hội chứng <b>Down</b> (3 NST số 21), <b>Turner</b> (XO), <b>Klinefelter</b> (XXY), <b>Edwards</b> (3 NST số 18), <b>Patau</b> (3 NST số 13).",
   r"<b>Đột biến đa bội</b>: <b>tự đa bội</b> – tăng nguyên lần bộ NST của một loài ($3n$, $4n$…), do toàn bộ NST không phân li (có thể gây bằng colchicine). Thể đa bội lẻ ($3n$) thường bất thụ → tạo quả không hạt (dưa hấu, chuối). <b>Dị đa bội</b> – tế bào chứa bộ NST của hai loài khác nhau (lai xa kèm đa bội hoá, thể song nhị bội) – có vai trò trong hình thành loài.",
   r"Thể đa bội có tế bào to, cơ quan sinh dưỡng lớn, sinh trưởng mạnh, chống chịu tốt → ứng dụng trong chọn giống cây trồng. Thực hành: quan sát tiêu bản NST bất thường (ví dụ bộ NST người mắc hội chứng Down) dưới kính hiển vi hoặc ảnh chụp.",
  ], S(420, 170, T(10, 25, "Bình thường", "t sm", "start"), bar_chrom(110, 12, ["A", "B", "C", "o", "D", "E", "F"]),
      T(10, 55, "Mất đoạn", "t sm", "start"), bar_chrom(110, 42, ["A", "B", "o", "D", "E", "F"]),
      T(10, 85, "Lặp đoạn", "t sm", "start"), bar_chrom(110, 72, ["A", "B", "C", "C", "o", "D", "E", "F"]),
      T(10, 115, "Đảo đoạn", "t sm", "start"), bar_chrom(110, 102, ["A", "B", "C", "o", "E", "D", "F"]),
      T(10, 145, "Chuyển đoạn", "t sm", "start"), bar_chrom(110, 132, ["A", "B", "C", "o", "D", "N", "O"]),
      bar_chrom(300, 132, ["M", "o", "E", "F"], c="s f2"),
      T(336, 125, "NST khác", "t sm g"),
      cap="Các dạng đột biến cấu trúc nhiễm sắc thể (o: tâm động)"),
  [(r"Tính số NST của thể đột biến số lượng", r"Thể một $2n - 1$, thể ba $2n + 1$, thể bốn $2n + 2$, thể không $2n - 2$; thể tam bội $3n$, tứ bội $4n$. Số loại thể ba (một) tối đa của loài = $n$.",
    [(r"Lúa có $2n = 24$. Tính số NST trong tế bào sinh dưỡng của thể ba, thể một, thể tam bội, thể tứ bội. Có tối đa bao nhiêu loại thể ba khác nhau?", [
      r"$n = 12$. Thể ba: $25$; thể một: $23$.",
      r"Tam bội $3n = 36$; tứ bội $4n = 48$.",
      r"Mỗi cặp NST có thể thừa 1 chiếc → tối đa $12$ loại thể ba.",
      r"Vậy thể ba 25, thể một 23, tam bội 36, tứ bội 48 NST; có 12 loại thể ba."])]),
   (r"Tỉ lệ giao tử và đời con của thể tứ bội", r"Thể tứ bội giảm phân cho giao tử lưỡng bội ($2n$): $AAaa \to \tfrac{1}{6}AA : \tfrac{4}{6}Aa : \tfrac{1}{6}aa$; $AAAa \to \tfrac{1}{2}AA : \tfrac{1}{2}Aa$; $Aaaa \to \tfrac{1}{2}Aa : \tfrac{1}{2}aa$.",
    [(r"Cây tứ bội $AAaa$ (A: quả đỏ trội hoàn toàn so với a: quả vàng) tự thụ phấn. Tính tỉ lệ kiểu hình đời con, biết giao tử $2n$ thụ tinh bình thường.", [
      r"Giao tử của $AAaa$: $\tfrac{1}{6}AA : \tfrac{4}{6}Aa : \tfrac{1}{6}aa$.",
      r"Quả vàng $aaaa$ $= \tfrac{1}{6} \times \tfrac{1}{6} = \tfrac{1}{36}$; quả đỏ $= 1 - \tfrac{1}{36} = \tfrac{35}{36}$.",
      r"Vậy đời con phân li 35 quả đỏ : 1 quả vàng."])]),
  ]),
 ]),

# ───────────────────────────── CHƯƠNG 3 ─────────────────────────────
CH(r"Chương 3. Di truyền gene ngoài nhân", [
  r"Gene nằm trong <b>ti thể</b> và <b>lục lạp</b> (gene ngoài nhân) di truyền theo <b>dòng mẹ</b>: kết quả lai thuận và lai nghịch khác nhau, con có kiểu hình giống mẹ.",
  r"Ứng dụng: hiện tượng bất thụ đực tế bào chất trong sản xuất hạt giống lai; truy tìm nguồn gốc mẫu hệ qua DNA ti thể.",
 ], [
 U(r"Di truyền gene ngoài nhân", [
   r"<b>Gene ngoài nhân</b> là gene nằm trong DNA của <b>ti thể</b> (mtDNA) và <b>lục lạp</b> (cpDNA). DNA này thường dạng vòng, kép, không liên kết với histone, có nhiều bản sao trong mỗi bào quan và mỗi tế bào có nhiều bào quan. Gene ngoài nhân mã hoá một số protein, rRNA, tRNA cần cho hô hấp và quang hợp.",
   r"<b>Thí nghiệm của Correns (1909)</b> trên cây hoa phấn (<i>Mirabilis jalapa</i>): lai thuận ♀ lá xanh × ♂ lá đốm → F1 toàn lá xanh; lai nghịch ♀ lá đốm × ♂ lá xanh → F1 toàn lá đốm. Kiểu hình đời con luôn giống cây mẹ.",
   r"Giải thích: khi thụ tinh, giao tử đực hầu như chỉ truyền nhân, còn tế bào chất (chứa ti thể, lục lạp) của hợp tử chủ yếu do <b>trứng</b> cung cấp → gene ngoài nhân <b>di truyền theo dòng mẹ</b>. Đặc điểm: lai thuận nghịch khác nhau; tính trạng không tuân theo quy luật Mendel; gene phân chia ngẫu nhiên, không đều cho các tế bào con (vì vậy có thể xuất hiện lá đốm – khảm).",
   r"Ở người, đột biến gene ti thể gây một số bệnh như <b>bệnh thần kinh thị giác di truyền Leber</b> (LHON), bệnh cơ – não do ti thể; người mẹ bệnh truyền cho tất cả các con, người bố bệnh không truyền cho con.",
   r"<b>Ứng dụng</b>: dùng dòng <b>bất thụ đực tế bào chất</b> (CMS, ở ngô, lúa) làm cây mẹ trong sản xuất hạt lai F1, không phải khử đực thủ công; dùng mtDNA để truy nguồn gốc theo dòng mẹ (nghiên cứu tiến hoá loài người, pháp y); xác định dạng di truyền bằng phép <b>lai thuận nghịch</b>.",
  ], S(420, 170, T(10, 22, "Lai thuận", "t b", "start"),
      box(10, 32, 100, 32, "♀ lá xanh"), T(130, 53, "×", "t b"), box(150, 32, 100, 32, "♂ lá đốm", "s f2"), Ar(256, 48, 296, 48), box(300, 32, 110, 32, "F1: lá xanh"),
      T(10, 102, "Lai nghịch", "t b", "start"),
      box(10, 112, 100, 32, "♀ lá đốm", "s f2"), T(130, 133, "×", "t b"), box(150, 112, 100, 32, "♂ lá xanh"), Ar(256, 128, 296, 128), box(300, 112, 110, 32, "F1: lá đốm", "s f2"),
      T(210, 164, "Đời con luôn có kiểu hình giống mẹ", "t sm a"),
      cap="Thí nghiệm lai thuận nghịch của Correns ở cây hoa phấn"),
  [(r"Nhận biết gene ngoài nhân", r"Lai thuận nghịch: nếu kết quả khác nhau và đời con luôn giống mẹ → gene ngoài nhân (tế bào chất). Phân biệt với liên kết giới tính: ở liên kết X, kết quả khác nhau giữa con đực và con cái, không phải luôn giống mẹ.",
    [(r"Ở một loài cây, lai thuận cây hạt vàng (mẹ) × cây hạt xanh (bố) → F1 100% hạt vàng; lai nghịch cây hạt xanh (mẹ) × cây hạt vàng (bố) → F1 100% hạt xanh. Cho F1 của phép lai thuận tự thụ phấn, F2 thế nào?", [
      r"Kết quả lai thuận nghịch khác nhau và F1 luôn giống mẹ → tính trạng do gene ngoài nhân quy định.",
      r"F1 phép lai thuận có tế bào chất của mẹ hạt vàng; khi tự thụ, cây F1 là mẹ nên F2 nhận tế bào chất của F1.",
      r"Vậy F2 toàn hạt vàng (không phân li theo Mendel)."]),
     (r"Một người phụ nữ mắc bệnh do đột biến gene ti thể lấy chồng bình thường. Dự đoán các con của họ.", [
      r"Ti thể của hợp tử hầu như hoàn toàn do trứng của mẹ cung cấp.",
      r"Do đó gene ti thể đột biến được truyền cho tất cả các con, cả trai và gái (mức biểu hiện có thể khác nhau tuỳ tỉ lệ ti thể đột biến).",
      r"Vậy tất cả các con đều nhận gene bệnh từ mẹ; con trai không truyền tiếp cho cháu, con gái thì truyền tiếp."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 4 ─────────────────────────────
CH(r"Chương 4. Mối quan hệ giữa kiểu gene – môi trường – kiểu hình", [
  r"Kiểu hình là kết quả tương tác giữa <b>kiểu gene</b> và <b>môi trường</b>; bố mẹ truyền cho con kiểu gene chứ không truyền tính trạng có sẵn.",
  r"<b>Mức phản ứng</b> do kiểu gene quy định; trong sản xuất: giống (kiểu gene) quy định giới hạn năng suất, kĩ thuật (môi trường) quyết định năng suất cụ thể.",
 ], [
 U(r"Mối quan hệ giữa kiểu gene – môi trường – kiểu hình", [
   r"Gene biểu hiện thành tính trạng qua nhiều bước (phiên mã, dịch mã, biến đổi protein…), mỗi bước đều có thể chịu ảnh hưởng của <b>môi trường trong</b> (hormone, giới tính, tuổi) và <b>môi trường ngoài</b> (nhiệt độ, ánh sáng, độ pH, dinh dưỡng). Vì vậy: <b>kiểu hình = kiểu gene + môi trường</b> (tương tác).",
   r"Ví dụ: <b>thỏ Himalaya</b> có lông trắng ở thân nhưng đen ở tai, mũi, đuôi, chân – nơi nhiệt độ thấp hơn, enzyme tổng hợp sắc tố melanin hoạt động; cạo lông lưng và chườm đá thì lông mọc lại màu đen. Hoa <b>cẩm tú cầu</b> có màu lam ở đất chua, hồng ở đất kiềm (cùng kiểu gene). Bệnh phenylketon niệu có thể hạn chế biểu hiện nhờ chế độ ăn ít phenylalanine.",
   r"<b>Thường biến</b> (sự mềm dẻo kiểu hình): hiện tượng một kiểu gene thay đổi kiểu hình trước các điều kiện môi trường khác nhau; biến đổi đồng loạt, theo hướng xác định, <b>không di truyền</b> (không làm thay đổi kiểu gene), giúp sinh vật thích nghi với môi trường thay đổi. Ví dụ: cây rau mác có lá hình bản dài trong nước, lá hình mũi mác trên cạn; cáo Bắc cực lông trắng mùa đông, xám mùa hè.",
   r"<b>Mức phản ứng</b>: tập hợp các kiểu hình của cùng một kiểu gene tương ứng với các môi trường khác nhau. Mức phản ứng do kiểu gene quy định nên <b>di truyền được</b>; mỗi gene có mức phản ứng riêng. Tính trạng <b>số lượng</b> (năng suất, sản lượng sữa, khối lượng) có mức phản ứng <b>rộng</b>, chịu ảnh hưởng nhiều của môi trường; tính trạng <b>chất lượng</b> (màu sắc, tỉ lệ bơ trong sữa) có mức phản ứng <b>hẹp</b>.",
   r"<b>Ứng dụng</b>: muốn năng suất cao cần cả <b>giống tốt</b> và <b>kĩ thuật</b> phù hợp; khi đã đạt tối đa mức phản ứng của giống thì phải thay giống mới. Xác định mức phản ứng bằng cách tạo các cá thể cùng kiểu gene (nhân giống vô tính, giâm cành) rồi trồng trong các điều kiện khác nhau. Thực hành: trồng các cây cùng giống ở điều kiện ánh sáng, phân bón khác nhau và so sánh.",
  ], S(420, 180, bars(50, 150, 220, 110, [4.5, 6.5, 8.0], ["chăm sóc kém", "trung bình", "thâm canh"], vmax=9, gap=18),
      T(50, 14, "Năng suất (tấn/ha)", "t sm", "start"), L(42, 36, 290, 36, "s d"), T(170, 31, "giới hạn của giống", "t sm a"),
      box(300, 50, 110, 46, ["Cùng kiểu gene", "(một giống lúa)"], "s f2"),
      box(300, 108, 110, 46, ["Khác môi trường", "→ khác kiểu hình"], "s f2"),
      cap="Mức phản ứng: cùng một giống cho năng suất khác nhau tuỳ điều kiện canh tác"),
  [(r"Phân biệt thường biến và đột biến, giải thích hiện tượng", r"Thường biến: biến đổi kiểu hình đồng loạt, có hướng, không di truyền, kiểu gene không đổi. Đột biến: biến đổi vật chất di truyền, cá thể, vô hướng, di truyền được.",
    [(r"Cạo phần lông trắng trên lưng thỏ Himalaya rồi buộc túi đá lạnh vào, lông mới mọc có màu đen. Đây là thường biến hay đột biến? Đời con của thỏ này có lông đen ở lưng không?", [
      r"Nhiệt độ thấp làm enzyme tổng hợp melanin (vốn chỉ hoạt động ở vùng lạnh) hoạt động tại vùng lưng → lông đen.",
      r"Kiểu gene không thay đổi, chỉ kiểu hình thay đổi theo môi trường → thường biến.",
      r"Vậy đây là thường biến; đời con không có lông đen ở lưng (trong điều kiện nuôi bình thường)."])]),
   (r"Vận dụng mức phản ứng trong sản xuất", r"Năng suất = giống (giới hạn mức phản ứng) × kĩ thuật (đạt tới đâu trong giới hạn). Muốn vượt giới hạn phải đổi giống.",
    [(r"Một giống lúa trồng thâm canh tối đa vẫn chỉ đạt 7 tấn/ha. Muốn đạt 9 tấn/ha cần làm gì? Giải thích.", [
      r"7 tấn/ha là giới hạn trên của mức phản ứng do kiểu gene của giống quy định.",
      r"Cải tiến thêm kĩ thuật không thể vượt giới hạn này.",
      r"Vậy cần chọn tạo hoặc thay bằng giống mới có mức phản ứng cao hơn, kết hợp với kĩ thuật canh tác phù hợp."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 5 ─────────────────────────────
CH(r"Chương 5. Di truyền quần thể", [
  r"Mỗi quần thể có <b>vốn gene</b> đặc trưng, thể hiện qua <b>tần số alen</b> và <b>tần số kiểu gene</b>.",
  r"Quần thể <b>tự phối</b> (giao phối gần): tỉ lệ dị hợp giảm dần, đồng hợp tăng dần. Quần thể <b>ngẫu phối</b>: đạt cân bằng <b>Hardy – Weinberg</b> $p^2 + 2pq + q^2 = 1$.",
 ], [
 U(r"Đặc trưng di truyền của quần thể. Quần thể tự thụ phấn và giao phối gần", [
   r"<b>Quần thể</b> là tập hợp các cá thể cùng loài, cùng sống trong một khoảng không gian xác định, ở một thời điểm nhất định, có khả năng sinh sản tạo thế hệ mới. <b>Vốn gene</b> là tập hợp tất cả các alen của mọi gene trong quần thể ở một thời điểm.",
   r"<b>Tần số alen</b> = số alen đó / tổng số alen của gene trong quần thể. <b>Tần số kiểu gene</b> = số cá thể mang kiểu gene đó / tổng số cá thể. Với cấu trúc $d\,AA : h\,Aa : r\,aa$ ($d + h + r = 1$): $p_A = d + \dfrac{h}{2}$; $q_a = r + \dfrac{h}{2}$; $p + q = 1$.",
   r"<b>Quần thể tự thụ phấn</b> (hoặc giao phối gần): qua mỗi thế hệ, tỉ lệ dị hợp giảm một nửa, đồng hợp tăng dần; <b>tần số alen không đổi</b>. Từ $d\,AA : h\,Aa : r\,aa$ sau $n$ thế hệ tự thụ: $Aa = \dfrac{h}{2^n}$; $AA = d + \dfrac{h - h/2^n}{2}$; $aa = r + \dfrac{h - h/2^n}{2}$. Quần thể dần phân hoá thành các <b>dòng thuần</b>.",
   r"Hệ quả: tự thụ phấn bắt buộc ở cây giao phấn và giao phối cận huyết ở động vật làm các gene lặn có hại ở trạng thái đồng hợp được biểu hiện → <b>thoái hoá giống</b> (sức sống, năng suất giảm). Ứng dụng: tạo dòng thuần để làm nguyên liệu lai tạo ưu thế lai, củng cố tính trạng mong muốn. Luật Hôn nhân và gia đình cấm kết hôn giữa những người có họ trong phạm vi ba đời.",
  ], S(420, 170, bars(40, 140, 360, 100, [100, 50, 25, 12.5, 6.25], ["P", "F1", "F2", "F3", "F4"], vmax=100, gap=22),
      T(40, 22, "Tỉ lệ dị hợp Aa (%) khi tự thụ phấn liên tục", "t sm", "start"),
      cap="Quần thể tự thụ phấn: tỉ lệ dị hợp giảm một nửa sau mỗi thế hệ"),
  [(r"Tính tần số alen từ cấu trúc di truyền", r"$p_A = d + \dfrac{h}{2}$, $q_a = 1 - p_A$. Nếu cho số cá thể thì đổi ra tỉ lệ trước.",
    [(r"Một quần thể có 500 cây AA, 400 cây Aa, 100 cây aa. Tính tần số các alen.", [
      r"Tổng 1000 cây → cấu trúc $0{,}5\,AA : 0{,}4\,Aa : 0{,}1\,aa$.",
      r"$p_A = 0{,}5 + \dfrac{0{,}4}{2} = 0{,}7$; $q_a = 1 - 0{,}7 = 0{,}3$.",
      r"Vậy tần số alen A là 0,7 và alen a là 0,3."])]),
   (r"Cấu trúc quần thể sau $n$ thế hệ tự thụ phấn", r"$Aa_n = \dfrac{h}{2^n}$; phần dị hợp mất đi $h - \dfrac{h}{2^n}$ chia đều cho AA và aa.",
    [(r"Quần thể ban đầu $0{,}2\,AA : 0{,}8\,Aa$ tự thụ phấn qua 3 thế hệ. Xác định cấu trúc di truyền ở thế hệ thứ 3.", [
      r"$Aa = \dfrac{0{,}8}{2^3} = 0{,}1$.",
      r"Phần dị hợp giảm: $0{,}8 - 0{,}1 = 0{,}7$, chia đều: mỗi bên thêm $0{,}35$.",
      r"$AA = 0{,}2 + 0{,}35 = 0{,}55$; $aa = 0 + 0{,}35 = 0{,}35$.",
      r"Vậy cấu trúc ở thế hệ thứ 3 là $0{,}55\,AA : 0{,}1\,Aa : 0{,}35\,aa$."])]),
  ]),
 U(r"Quần thể ngẫu phối. Định luật Hardy – Weinberg", [
   r"<b>Quần thể ngẫu phối</b>: các cá thể giao phối tự do, ngẫu nhiên. Ngẫu phối tạo ra nhiều <b>biến dị tổ hợp</b>, làm quần thể đa hình về kiểu gene, kiểu hình; duy trì sự đa dạng di truyền.",
   r"<b>Định luật Hardy – Weinberg (1908)</b>: trong một quần thể lớn, ngẫu phối, nếu không có các yếu tố làm thay đổi tần số alen thì thành phần kiểu gene của quần thể duy trì không đổi qua các thế hệ theo đẳng thức $p^2\,AA + 2pq\,Aa + q^2\,aa = 1$. Quần thể chưa cân bằng chỉ cần <b>một thế hệ ngẫu phối</b> là đạt cân bằng (với gene trên NST thường).",
   r"<b>Điều kiện nghiệm đúng</b>: quần thể kích thước lớn; giao phối ngẫu nhiên; các kiểu gene có sức sống và khả năng sinh sản như nhau (không có chọn lọc); không có đột biến (hoặc đột biến thuận = nghịch); không có di – nhập gene. Thực tế khó đủ điều kiện nên tần số alen luôn có xu hướng biến đổi → quần thể tiến hoá.",
   r"<b>Kiểm tra cân bằng</b>: quần thể $d\,AA : h\,Aa : r\,aa$ cân bằng khi $\left(\dfrac{h}{2}\right)^2 = d \cdot r$ (hay $d = p^2$). <b>Ý nghĩa</b>: giải thích sự ổn định của quần thể trong thời gian dài; từ tỉ lệ kiểu hình lặn ($q^2$) suy ra tần số alen và tỉ lệ người mang gene bệnh dị hợp ($2pq$) – ứng dụng trong y học, chọn giống.",
  ], S(420, 150, table(20, 14, [["", "A (p)", "a (q)"], ["A (p)", "AA: p²", "Aa: pq"], ["a (q)", "Aa: pq", "aa: q²"]], [70, 80, 80], rh=36),
      T(270, 50, "Quần thể cân bằng:", "t sm b", "start"), T(270, 72, "p² AA + 2pq Aa + q² aa = 1", "t sm a", "start"),
      T(270, 104, "Ví dụ p = 0,6; q = 0,4:", "t sm", "start"), T(270, 124, "0,36 AA : 0,48 Aa : 0,16 aa", "t sm", "start"),
      cap="Kết hợp ngẫu nhiên giao tử tạo cấu trúc Hardy – Weinberg"),
  [(r"Kiểm tra trạng thái cân bằng của quần thể", r"Tính $p$, $q$ rồi so $d$ với $p^2$ (hoặc kiểm tra $(h/2)^2 = d \cdot r$). Nếu chưa cân bằng, sau 1 thế hệ ngẫu phối quần thể có cấu trúc $p^2 : 2pq : q^2$.",
    [(r"Quần thể có cấu trúc $0{,}5\,AA : 0{,}2\,Aa : 0{,}3\,aa$. Quần thể có cân bằng không? Nếu không, cấu trúc sau một thế hệ ngẫu phối là gì?", [
      r"$\left(\dfrac{0{,}2}{2}\right)^2 = 0{,}01 \ne 0{,}5 \times 0{,}3 = 0{,}15$ → chưa cân bằng.",
      r"$p = 0{,}5 + 0{,}1 = 0{,}6$; $q = 0{,}4$.",
      r"Sau một thế hệ ngẫu phối: $0{,}36\,AA : 0{,}48\,Aa : 0{,}16\,aa$.",
      r"Vậy quần thể chưa cân bằng; sau một thế hệ ngẫu phối đạt cấu trúc $0{,}36\,AA : 0{,}48\,Aa : 0{,}16\,aa$."])]),
   (r"Tính tần số người mang gene bệnh", r"Quần thể cân bằng: tỉ lệ kiểu hình lặn $= q^2$ → $q = \sqrt{q^2}$; người mang gene dị hợp $= 2pq$.",
    [(r"Bệnh bạch tạng do gene lặn trên NST thường. Trong một quần thể cân bằng, cứ 10 000 người có 1 người bạch tạng. Tính tỉ lệ người bình thường mang gene bệnh.", [
      r"$q^2 = \dfrac{1}{10\,000}$ → $q = 0{,}01$; $p = 0{,}99$.",
      r"Tỉ lệ dị hợp: $2pq = 2 \times 0{,}99 \times 0{,}01 = 0{,}0198$.",
      r"Vậy khoảng 1,98% dân số (gần 1/50) là người bình thường mang gene bạch tạng."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 6 ─────────────────────────────
CH(r"Chương 6. Di truyền học người và ứng dụng di truyền học", [
  r"Nghiên cứu di truyền người bằng phả hệ, trẻ đồng sinh, tế bào học, di truyền phân tử; phòng và hạn chế bệnh di truyền nhờ <b>tư vấn di truyền</b>, sàng lọc trước sinh, liệu pháp gene.",
  r"Ứng dụng di truyền học trong <b>chọn giống</b>: lai hữu tính, ưu thế lai, gây đột biến, công nghệ tế bào, công nghệ gene.",
 ], [
 U(r"Di truyền học người", [
   r"Khó khăn khi nghiên cứu di truyền người: không thể lai tạo, gây đột biến theo ý muốn (vì lí do đạo đức); thời gian thế hệ dài, ít con. Các phương pháp: <b>nghiên cứu phả hệ</b> (theo dõi tính trạng qua nhiều thế hệ để xác định trội/lặn, trên NST thường hay giới tính), <b>nghiên cứu trẻ đồng sinh</b> (tách vai trò của kiểu gene và môi trường), <b>tế bào học</b> (phân tích bộ NST – karyotype), <b>di truyền phân tử</b> (giải trình tự gene, xét nghiệm DNA).",
   r"<b>Bệnh di truyền phân tử</b> do đột biến gene: phenylketon niệu (PKU), hồng cầu hình liềm, bạch tạng, thalassemia (tan máu bẩm sinh), máu khó đông, mù màu. <b>Hội chứng do đột biến NST</b>: Down, Turner, Klinefelter, Edwards, Patau. <b>Ung thư</b>: tế bào phân chia mất kiểm soát do đột biến gene tiền ung thư (thành gene ung thư) hoặc gene ức chế khối u.",
   r"<b>Tư vấn di truyền</b>: dựa trên phả hệ, xét nghiệm để chẩn đoán, tính xác suất sinh con mắc bệnh và cho lời khuyên về kết hôn, sinh đẻ. <b>Sàng lọc trước sinh</b>: siêu âm, xét nghiệm máu mẹ (NIPT), chọc dịch ối, sinh thiết tua nhau thai; <b>sàng lọc sơ sinh</b> (lấy máu gót chân). <b>Liệu pháp gene</b>: đưa gene lành vào tế bào người bệnh để thay thế gene hỏng.",
   r"Bảo vệ vốn gene loài người: giảm tác nhân đột biến (ô nhiễm, hoá chất, phóng xạ), không kết hôn cận huyết, tư vấn và sàng lọc. Các vấn đề xã hội: bảo mật thông tin di truyền cá nhân, không phân biệt đối xử theo gene, cấm lựa chọn giới tính thai nhi.",
  ], S(420, 160, T(14, 34, "I", "t b"), T(14, 104, "II", "t b"),
      person(150, 30, "m"), person(230, 30, "f"), L(159, 30, 221, 30, "s"), L(190, 30, 190, 66, "s"),
      L(120, 66, 260, 66, "s"), L(120, 66, 120, 91, "s"), L(190, 66, 190, 91, "s"), L(260, 66, 260, 91, "s"),
      person(120, 100, "m"), person(190, 100, "f", True), person(260, 100, "m"),
      T(150, 16, "1", "t sm"), T(230, 16, "2", "t sm"), T(120, 126, "1", "t sm"), T(190, 126, "2", "t sm"), T(260, 126, "3", "t sm"),
      person(320, 30, "m"), T(336, 34, "nam", "t sm", "start"), person(320, 60, "f"), T(336, 64, "nữ", "t sm", "start"),
      person(320, 90, "f", True), T(336, 94, "bị bệnh", "t sm", "start"),
      T(190, 150, "Bố mẹ bình thường sinh con gái bệnh → gene lặn, trên NST thường", "t sm a"),
      cap="Phả hệ một bệnh di truyền gene lặn trên NST thường"),
  [(r"Phân tích phả hệ và tính xác suất", r"Bố mẹ bình thường sinh con bệnh → bệnh do gene <b>lặn</b>; nếu con gái bệnh mà bố bình thường → gene nằm trên <b>NST thường</b>. Người bình thường có anh chị em bệnh (bố mẹ $Aa \times Aa$) có xác suất $\tfrac{1}{3}AA : \tfrac{2}{3}Aa$.",
    [(r"Theo phả hệ trên (I.1 × I.2 bình thường, con II.2 là gái bị bệnh). Tính xác suất cặp vợ chồng I sinh thêm một con bị bệnh; xác suất người II.3 mang gene bệnh.", [
      r"Bố mẹ bình thường sinh con gái bệnh → bệnh do gene lặn trên NST thường; I.1 và I.2 đều $Aa$.",
      r"$Aa \times Aa$ → $\tfrac{1}{4}AA : \tfrac{2}{4}Aa : \tfrac{1}{4}aa$; xác suất con bị bệnh $= \tfrac{1}{4}$.",
      r"II.3 bình thường nên thuộc nhóm $AA$ hoặc $Aa$ với tỉ lệ $1 : 2$ → xác suất mang gene bệnh $= \tfrac{2}{3}$.",
      r"Vậy xác suất sinh thêm con bệnh là $\tfrac{1}{4}$; xác suất II.3 mang gene bệnh là $\tfrac{2}{3}$."])]),
  ]),
 U(r"Ứng dụng di truyền học trong chọn giống", [
   r"<b>Lai hữu tính</b> tạo nguồn <b>biến dị tổ hợp</b>, chọn lọc các tổ hợp gene mong muốn rồi tự thụ hoặc giao phối gần để tạo giống thuần. <b>Ưu thế lai</b>: con lai có năng suất, sức sống, khả năng chống chịu vượt trội bố mẹ; biểu hiện rõ nhất ở <b>lai khác dòng</b> (lai hai dòng thuần), cao nhất ở F1 rồi giảm dần qua các thế hệ (vì tỉ lệ dị hợp giảm). Giả thuyết siêu trội: kiểu gene dị hợp có kiểu hình vượt trội đồng hợp.",
   r"<b>Tạo giống bằng gây đột biến</b>: xử lí tác nhân vật lí (tia X, tia gamma, UV), hoá học (EMS, colchicine) → chọn lọc thể đột biến có lợi. Hiệu quả với vi sinh vật và thực vật. Ví dụ: giống lúa, đậu tương đột biến năng suất cao; dâu tằm tam bội lá to; dưa hấu tam bội không hạt.",
   r"<b>Công nghệ tế bào</b>: <b>nuôi cấy mô, tế bào</b> thực vật tạo hàng loạt cây đồng nhất, sạch bệnh (lan, chuối, khoai tây); <b>nuôi cấy hạt phấn</b> rồi lưỡng bội hoá tạo dòng thuần nhanh; <b>dung hợp tế bào trần</b> tạo cây lai khác loài; ở động vật: <b>nhân bản vô tính</b> bằng chuyển nhân (cừu Dolly, 1996), <b>cấy truyền phôi</b> tạo nhiều con giống quý.",
   r"<b>Công nghệ gene</b>: tạo sinh vật biến đổi gene với đặc tính mới (vi khuẩn sản xuất insulin, cây kháng sâu, kháng thuốc diệt cỏ, động vật cho sữa chứa protein người). Kết hợp các phương pháp giúp rút ngắn thời gian chọn giống, đáp ứng an ninh lương thực.",
  ], S(420, 160, box(10, 20, 100, 36, ["Dòng thuần A"]), box(10, 100, 100, 36, ["Dòng thuần B"]),
      Ar(112, 38, 168, 68), Ar(112, 118, 168, 88),
      box(170, 58, 110, 40, ["F1 dị hợp", "ưu thế lai cao"], "s f2"), Ar(282, 78, 304, 78),
      box(306, 50, 106, 56, ["dùng làm", "sản phẩm, không", "dùng làm giống"]),
      T(225, 130, "F2, F3: ưu thế lai giảm dần", "t sm a"),
      cap="Tạo ưu thế lai bằng lai khác dòng"),
  [(r"Giải thích cơ sở khoa học của các phương pháp chọn giống", r"Gắn phương pháp với nguồn biến dị: lai → biến dị tổ hợp; gây đột biến → đột biến; công nghệ gene → gene mới; nuôi cấy mô → giữ nguyên kiểu gene.",
    [(r"Vì sao người ta không dùng con lai F1 có ưu thế lai cao làm giống để nhân tiếp?", [
      r"F1 có nhiều cặp gene dị hợp nên biểu hiện ưu thế lai cao nhất.",
      r"Cho F1 giao phối hoặc tự thụ, tỉ lệ dị hợp giảm, đồng hợp (trong đó có đồng hợp lặn có hại) tăng → ưu thế lai giảm, đời sau phân li không đồng đều.",
      r"Vậy F1 chỉ dùng làm sản phẩm thương phẩm; muốn duy trì ưu thế lai phải giữ các dòng bố mẹ thuần chủng và lai lại mỗi vụ."]),
     (r"Muốn tạo nhanh hàng nghìn cây lan giống đồng nhất, sạch bệnh từ một cây quý, nên dùng phương pháp nào? Giải thích.", [
      r"Nuôi cấy mô (vi nhân giống) lấy mô phân sinh (đỉnh sinh trưởng) – nơi thường sạch virus – nuôi trên môi trường dinh dưỡng vô trùng có hormone.",
      r"Các tế bào nguyên phân nên cây con có kiểu gene giống hệt cây mẹ; số lượng lớn trong thời gian ngắn.",
      r"Vậy dùng phương pháp nuôi cấy mô tế bào thực vật."])]),
  ]),
 ]),

# ───────────────────────────── CHƯƠNG 7 ─────────────────────────────
CH(r"Chương 7. Bằng chứng tiến hoá và học thuyết Darwin", [
  r"Các bằng chứng tiến hoá (hoá thạch, giải phẫu so sánh, tế bào học, sinh học phân tử) cho thấy các loài có <b>chung nguồn gốc</b>.",
  r"Darwin: <b>chọn lọc tự nhiên</b> tác động lên các <b>biến dị cá thể</b> di truyền, giữ lại cá thể thích nghi; các loài hình thành từ tổ tiên chung qua phân li tính trạng.",
 ], [
 U(r"Các bằng chứng tiến hoá", [
   r"<b>Bằng chứng hoá thạch</b> (trực tiếp): hoá thạch là di tích của sinh vật sống thời trước được lưu giữ trong lớp đất đá (xương, vỏ, dấu chân, sinh vật trong hổ phách, băng). Tuổi hoá thạch xác định qua lớp đất đá chứa nó hoặc đồng vị phóng xạ ($\mathrm{^{14}C}$ chu kì bán rã khoảng 5730 năm, $\mathrm{^{238}U}$…). Hoá thạch cho biết lịch sử phát sinh, phát triển và các dạng trung gian (ví dụ <i>Archaeopteryx</i> có đặc điểm của cả bò sát và chim).",
   r"<b>Bằng chứng giải phẫu so sánh</b>: <b>cơ quan tương đồng</b> – cùng nguồn gốc, cấu tạo cơ bản giống nhau, có thể khác chức năng (chi trước của người, mèo, cá voi, cánh dơi) → phản ánh <b>tiến hoá phân li</b>. <b>Cơ quan tương tự</b> – khác nguồn gốc nhưng cùng chức năng nên hình dạng giống nhau (cánh chim và cánh côn trùng) → phản ánh <b>tiến hoá đồng quy</b>. <b>Cơ quan thoái hoá</b> – vết tích của cơ quan xưa (ruột thừa, xương cụt, nếp thịt ở khoé mắt người).",
   r"<b>Bằng chứng tế bào học</b>: mọi sinh vật đều được cấu tạo từ tế bào; tế bào mới sinh ra từ tế bào có trước (học thuyết tế bào); tế bào nhân sơ và nhân thực có cấu trúc cơ bản giống nhau (màng sinh chất, tế bào chất, ribosome, DNA).",
   r"<b>Bằng chứng sinh học phân tử</b>: mọi loài dùng chung DNA làm vật chất di truyền, chung <b>mã di truyền</b>, protein cấu tạo từ khoảng 20 loại amino acid. Các loài càng gần nhau thì trình tự nucleotide, amino acid càng giống nhau (ví dụ DNA người và tinh tinh giống nhau khoảng 98–99%). Đây là cơ sở xây dựng cây phát sinh chủng loại hiện đại.",
  ], S(420, 180, table(10, 8, [["Loại bằng chứng", "Ví dụ"],
                                ["Hoá thạch", "xương khủng long, Archaeopteryx"],
                                ["Cơ quan tương đồng", "chi trước người, mèo, cá voi, dơi"],
                                ["Cơ quan tương tự", "cánh chim – cánh côn trùng"],
                                ["Cơ quan thoái hoá", "ruột thừa, xương cụt ở người"],
                                ["Tế bào học", "mọi sinh vật cấu tạo từ tế bào"],
                                ["Sinh học phân tử", "chung mã di truyền, so sánh DNA"]], [140, 260], rh=24),
      cap="Các loại bằng chứng tiến hoá và ví dụ"),
  [(r"Phân loại cơ quan tương đồng, tương tự, thoái hoá", r"Hỏi: hai cơ quan có <b>cùng nguồn gốc</b> phôi/tổ tiên không? Cùng nguồn gốc → tương đồng (kể cả khác chức năng); khác nguồn gốc nhưng cùng chức năng → tương tự; không còn chức năng hoặc tiêu giảm → thoái hoá.",
    [(r"Xếp các cặp cơ quan sau: (1) cánh dơi – tay người; (2) mang cá – mang tôm; (3) gai xương rồng – lá cây bàng; (4) ruột thừa ở người; (5) tuyến nọc độc của rắn – tuyến nước bọt của người.", [
      r"(1), (3), (5) cùng nguồn gốc nhưng có thể khác chức năng → cơ quan tương đồng (gai xương rồng là lá biến đổi; tuyến nọc độc biến đổi từ tuyến nước bọt).",
      r"(2) mang cá và mang tôm khác nguồn gốc, cùng chức năng hô hấp trong nước → cơ quan tương tự.",
      r"(4) ruột thừa là vết tích manh tràng của tổ tiên ăn thực vật → cơ quan thoái hoá.",
      r"Vậy tương đồng: (1), (3), (5); tương tự: (2); thoái hoá: (4)."])]),
   (r"Xác định tuổi hoá thạch bằng đồng vị phóng xạ", r"Sau mỗi chu kì bán rã, lượng đồng vị còn một nửa: còn $\left(\tfrac{1}{2}\right)^n$ → tuổi $= n \times T_{1/2}$.",
    [(r"Một mẫu xương hoá thạch có lượng $\mathrm{^{14}C}$ chỉ còn $\tfrac{1}{8}$ so với sinh vật đang sống. Biết chu kì bán rã của $\mathrm{^{14}C}$ là 5730 năm. Ước tính tuổi mẫu.", [
      r"$\tfrac{1}{8} = \left(\tfrac{1}{2}\right)^3$ → đã trải qua 3 chu kì bán rã.",
      r"Tuổi $= 3 \times 5730 = 17\,190$ năm.",
      r"Vậy mẫu hoá thạch khoảng 17 190 năm tuổi."])]),
  ]),
 U(r"Học thuyết tiến hoá của Darwin", [
   r"<b>Charles Darwin</b> (1809 – 1882) công bố học thuyết trong tác phẩm <i>Nguồn gốc các loài</i> (1859), dựa trên quan sát trong chuyến đi vòng quanh thế giới trên tàu Beagle (chim sẻ, rùa ở quần đảo Galápagos) và nghiên cứu chọn lọc nhân tạo.",
   r"<b>Biến dị cá thể</b>: các cá thể cùng loài luôn khác nhau ở nhiều đặc điểm; phần lớn biến dị <b>di truyền được</b> và là nguyên liệu của chọn lọc. <b>Đấu tranh sinh tồn</b>: sinh vật sinh ra nhiều con hơn số lượng có thể sống sót tới tuổi sinh sản (do giới hạn nguồn sống, kẻ thù…).",
   r"<b>Chọn lọc tự nhiên (CLTN)</b>: những cá thể mang biến dị thích nghi hơn sẽ sống sót và sinh sản nhiều hơn, để lại nhiều con cháu; cá thể kém thích nghi bị đào thải. Kết quả: hình thành các đặc điểm thích nghi; qua thời gian dài, quần thể phân li tính trạng, hình thành loài mới từ <b>tổ tiên chung</b>.",
   r"<b>Chọn lọc nhân tạo</b>: con người giữ lại cá thể có biến dị phù hợp nhu cầu của mình, loại bỏ cá thể khác → tạo ra các giống vật nuôi, cây trồng đa dạng từ một vài dạng tổ tiên hoang dại (ví dụ các giống chó, các loại cải từ mù tạc hoang dại).",
   r"<b>Hạn chế</b>: Darwin chưa giải thích được nguyên nhân phát sinh biến dị và cơ chế di truyền biến dị (chưa biết đến gene, đột biến). Đóng góp: nêu được động lực, cơ chế tiến hoá (CLTN), chứng minh sinh giới có chung nguồn gốc.",
  ], S(420, 150, chain(6, 20, 92, 52, 12, [["Biến dị", "cá thể", "(di truyền)"], ["Sinh sản", "nhiều → đấu", "tranh sinh tồn"], ["Chọn lọc", "tự nhiên"], ["Thích nghi,", "loài mới"]]),
      T(210, 104, "giữ lại cá thể thích nghi, đào thải cá thể kém thích nghi", "t sm a"),
      T(210, 128, "Qua nhiều thế hệ: phân li tính trạng từ một tổ tiên chung", "t sm"),
      cap="Các luận điểm chính của học thuyết Darwin"),
  [(r"Giải thích sự hình thành đặc điểm thích nghi theo Darwin", r"Trình bày 3 bước: trong quần thể vốn có biến dị di truyền → môi trường/CLTN giữ lại cá thể có biến dị có lợi → các cá thể này sinh sản nhiều, đặc điểm tích luỹ qua nhiều thế hệ.",
    [(r"Theo Darwin, loài hươu cao cổ có cổ dài như thế nào?", [
      r"Trong quần thể hươu tổ tiên vốn có các cá thể cổ dài, ngắn khác nhau (biến dị cá thể di truyền).",
      r"Khi thức ăn thấp khan hiếm, những con cổ dài ăn được lá trên cao nên sống sót, sinh sản nhiều hơn; con cổ ngắn bị đào thải.",
      r"Qua nhiều thế hệ, CLTN tích luỹ biến dị cổ dài.",
      r"Vậy hươu cao cổ có cổ dài là kết quả của chọn lọc tự nhiên tác động lên biến dị di truyền sẵn có, không phải do “vươn cổ” trong đời cá thể."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 8 ─────────────────────────────
CH(r"Chương 8. Thuyết tiến hoá tổng hợp hiện đại. Loài và quá trình hình thành loài", [
  r"<b>Tiến hoá nhỏ</b> là quá trình làm biến đổi vốn gene của quần thể dưới tác động của các <b>nhân tố tiến hoá</b>, kết quả là hình thành loài mới; <b>quần thể</b> là đơn vị tiến hoá cơ sở.",
  r"Loài sinh học được phân biệt bằng <b>cách li sinh sản</b>; loài mới hình thành theo con đường khác khu vực địa lí hoặc cùng khu vực địa lí. <b>Tiến hoá lớn</b> hình thành các đơn vị trên loài.",
 ], [
 U(r"Thuyết tiến hoá tổng hợp hiện đại và các nhân tố tiến hoá", [
   r"Thuyết tiến hoá tổng hợp (khoảng những năm 1940) kết hợp học thuyết Darwin với di truyền học quần thể. <b>Tiến hoá nhỏ</b>: biến đổi tần số alen và thành phần kiểu gene của quần thể, kết thúc khi xuất hiện cách li sinh sản; diễn ra trong thời gian tương đối ngắn. <b>Tiến hoá lớn</b>: hình thành các nhóm phân loại trên loài, qua thời gian địa chất dài.",
   r"<b>Nguồn biến dị</b>: đột biến (nguyên liệu <b>sơ cấp</b>), biến dị tổ hợp (nguyên liệu <b>thứ cấp</b>), di – nhập gene. <b>Các nhân tố tiến hoá</b> (làm thay đổi tần số alen hoặc thành phần kiểu gene): <b>đột biến</b> (thay đổi rất chậm, vô hướng), <b>di – nhập gene</b> (mang alen vào/ra quần thể), <b>chọn lọc tự nhiên</b>, <b>phiêu bạt di truyền</b> (các yếu tố ngẫu nhiên như thiên tai, hiệu ứng cổ chai, hiệu ứng kẻ sáng lập; tác động mạnh với quần thể nhỏ), <b>giao phối không ngẫu nhiên</b> (làm tăng đồng hợp, giảm dị hợp, không đổi tần số alen).",
   r"<b>Chọn lọc tự nhiên</b> tác động trực tiếp lên <b>kiểu hình</b>, gián tiếp làm biến đổi tần số kiểu gene, alen; là nhân tố <b>duy nhất có hướng</b>, quy định chiều hướng tiến hoá. Chọn lọc chống alen trội làm thay đổi tần số alen nhanh; chống alen lặn chậm (alen lặn ẩn trong thể dị hợp). Các hình thức: <b>ổn định</b> (giữ kiểu hình trung bình), <b>vận động</b> (định hướng về một phía), <b>phân hoá</b> (giữ các kiểu hình ở hai đầu).",
   r"<b>Hình thành quần thể thích nghi</b>: đột biến và biến dị tổ hợp tạo alen thích nghi → CLTN tăng dần tần số alen đó. Ví dụ: vi khuẩn kháng kháng sinh, sâu hại kháng thuốc trừ sâu, bướm sâu đo bạch dương (<i>Biston betularia</i>) dạng đen tăng lên ở vùng công nghiệp ô nhiễm. Đặc điểm thích nghi chỉ <b>hợp lí tương đối</b>: khi môi trường thay đổi, đặc điểm có lợi có thể trở thành bất lợi.",
  ], S(420, 180, table(10, 8, [["Nhân tố", "Tần số alen", "Hướng"],
                                ["Đột biến", "đổi rất chậm", "vô hướng"],
                                ["Di – nhập gene", "có thay đổi", "vô hướng"],
                                ["Chọn lọc tự nhiên", "thay đổi", "có hướng"],
                                ["Phiêu bạt di truyền", "đổi đột ngột", "vô hướng"],
                                ["Giao phối không ngẫu nhiên", "không đổi", "đổi kiểu gene"]], [180, 120, 100], rh=26),
      cap="So sánh tác động của các nhân tố tiến hoá"),
  [(r"Tính tần số alen dưới tác động của chọn lọc", r"Nếu kiểu gene $aa$ bị đào thải hoàn toàn mỗi thế hệ (quần thể ngẫu phối): $q_{n} = \dfrac{q_0}{1 + n\,q_0}$.",
    [(r"Một quần thể ngẫu phối có $q_a = 0{,}5$; các cá thể $aa$ đều chết trước tuổi sinh sản. Tính tần số alen a sau 1 thế hệ và sau 4 thế hệ.", [
      r"Sau 1 thế hệ: $q_1 = \dfrac{0{,}5}{1 + 0{,}5} = \dfrac{1}{3} \approx 0{,}33$.",
      r"Sau 4 thế hệ: $q_4 = \dfrac{0{,}5}{1 + 4 \times 0{,}5} = \dfrac{0{,}5}{3} \approx 0{,}17$.",
      r"Vậy tần số alen lặn giảm chậm dần (0,33 rồi 0,17) chứ không mất ngay, vì alen lặn còn ẩn trong thể dị hợp."])]),
   (r"Nhận ra nhân tố tiến hoá trong tình huống", r"Thay đổi theo hướng thích nghi → CLTN; ngẫu nhiên, đột ngột, quần thể nhỏ → phiêu bạt di truyền; cá thể di cư → di – nhập gene; chỉ đổi kiểu gene, không đổi tần số alen → giao phối không ngẫu nhiên.",
    [(r"Một trận lũ quét làm chết phần lớn một quần thể chuột, chỉ còn vài chục con sống sót một cách ngẫu nhiên; tần số alen của quần thể mới khác hẳn ban đầu. Nhân tố tiến hoá nào đã tác động?", [
      r"Sự sống sót không phụ thuộc vào kiểu gene thích nghi mà mang tính ngẫu nhiên.",
      r"Quần thể giảm đột ngột kích thước, tần số alen thay đổi mạnh (hiệu ứng cổ chai).",
      r"Vậy nhân tố tác động là phiêu bạt di truyền (các yếu tố ngẫu nhiên)."])]),
  ]),
 U(r"Loài và các cơ chế cách li sinh sản", [
   r"<b>Khái niệm loài sinh học</b> (E. Mayr): loài là một hoặc một nhóm quần thể gồm các cá thể có khả năng giao phối với nhau trong tự nhiên, sinh ra đời con có sức sống, có khả năng sinh sản, và <b>cách li sinh sản</b> với các nhóm quần thể khác. Khái niệm này không áp dụng được cho loài sinh sản vô tính và loài hoá thạch; khi đó dùng thêm tiêu chuẩn hình thái, sinh hoá, sinh thái.",
   r"<b>Cách li trước hợp tử</b> (ngăn cản giao phối hoặc thụ tinh): <b>cách li nơi ở</b> (sinh cảnh khác nhau), <b>cách li tập tính</b> (tập tính giao phối, tiếng kêu, màu sắc khác nhau), <b>cách li thời gian</b> (mùa sinh sản, mùa ra hoa khác nhau), <b>cách li cơ học</b> (cấu tạo cơ quan sinh sản không tương hợp), cách li giao tử (tinh trùng không thụ tinh được trứng).",
   r"<b>Cách li sau hợp tử</b> (ngăn cản tạo con lai hoặc con lai hữu thụ): hợp tử chết; con lai giảm sức sống; con lai <b>bất thụ</b> (ví dụ ngựa cái × lừa đực → con la khoẻ nhưng bất thụ do bộ NST của bố mẹ không tương đồng, giảm phân rối loạn); con lai thế hệ sau suy thoái.",
   r"Vai trò: các cơ chế cách li duy trì sự toàn vẹn của loài, ngăn trao đổi vốn gene giữa các loài; <b>cách li sinh sản</b> xuất hiện đánh dấu loài mới đã hình thành.",
  ], S(420, 170, box(140, 8, 140, 30, "Cách li sinh sản", "s f2"), L(210, 38, 210, 50, "s"), L(100, 50, 320, 50, "s"),
      Ar(100, 50, 100, 62), Ar(320, 50, 320, 62),
      box(30, 64, 140, 30, "Trước hợp tử"), box(250, 64, 140, 30, "Sau hợp tử"),
      T(20, 114, "• nơi ở (sinh cảnh)", "t sm", "start"), T(20, 130, "• tập tính giao phối", "t sm", "start"),
      T(20, 146, "• thời gian (mùa vụ)", "t sm", "start"), T(20, 162, "• cơ học, giao tử", "t sm", "start"),
      T(240, 114, "• hợp tử chết", "t sm", "start"), T(240, 130, "• con lai giảm sức sống", "t sm", "start"),
      T(240, 146, "• con lai bất thụ (con la)", "t sm", "start"), T(240, 162, "• đời sau suy thoái", "t sm", "start"),
      cap="Các cơ chế cách li sinh sản"),
  [(r"Xác định dạng cách li sinh sản", r"Có xảy ra giao phối/thụ tinh không? Không → trước hợp tử (xác định do nơi ở, tập tính, thời gian hay cơ học). Có hợp tử nhưng con lai chết/bất thụ → sau hợp tử.",
    [(r"Hai loài thông ở cùng một vùng, một loài tung phấn vào tháng 1, loài kia vào tháng 3. Ngựa vằn và ngựa nhà lai được nhưng con lai bất thụ. Nêu dạng cách li trong mỗi trường hợp.", [
      r"Hai loài thông không thụ phấn cho nhau do thời điểm tung phấn khác nhau → không tạo hợp tử → cách li trước hợp tử (cách li thời gian).",
      r"Ngựa vằn × ngựa nhà tạo được hợp tử, con lai phát triển nhưng bất thụ → cách li sau hợp tử.",
      r"Vậy trường hợp 1 là cách li thời gian (trước hợp tử), trường hợp 2 là cách li sau hợp tử."])]),
  ]),
 U(r"Quá trình hình thành loài", [
   r"Hình thành loài là quá trình cải biến vốn gene của quần thể ban đầu theo hướng thích nghi, tạo ra hệ gene mới <b>cách li sinh sản</b> với quần thể gốc. Đây là ranh giới giữa tiến hoá nhỏ và tiến hoá lớn.",
   r"<b>Hình thành loài khác khu vực địa lí</b>: quần thể bị chia cắt bởi trở ngại địa lí (núi, sông, biển) hoặc di cư tới vùng mới (đảo) → <b>cách li địa lí</b> ngăn trao đổi vốn gene; CLTN, đột biến, phiêu bạt di truyền làm vốn gene các quần thể phân hoá dần → xuất hiện cách li sinh sản → loài mới. Ví dụ: các loài chim sẻ trên quần đảo Galápagos. Cách li địa lí không trực tiếp tạo kiểu gene mới mà duy trì sự khác biệt vốn gene. Thường xảy ra chậm, qua nhiều giai đoạn trung gian, ở loài có khả năng phát tán mạnh.",
   r"<b>Hình thành loài cùng khu vực địa lí</b>: (1) <b>cách li tập tính</b> – đột biến làm thay đổi tập tính giao phối, ví dụ các loài cá hồ châu Phi chọn bạn tình theo màu sắc; (2) <b>cách li sinh thái</b> – quần thể sống ở các ổ sinh thái khác nhau trong cùng khu vực; (3) <b>lai xa và đa bội hoá</b> – con lai khác loài bất thụ, nếu đa bội hoá thành thể song nhị bội thì hữu thụ và cách li sinh sản với hai loài bố mẹ → hình thành loài nhanh, phổ biến ở thực vật (khoảng 75% loài thực vật có hoa, 95% dương xỉ có nguồn gốc đa bội).",
   r"Ví dụ kinh điển: Karpechenko (1927) lai cải củ ($2n = 18$) với cải bắp ($2n = 18$): con lai có 18 NST (9 của mỗi loài) bất thụ; một số cây đa bội hoá có 36 NST, hữu thụ – một dạng mới. Lúa mì trồng hiện nay ($6n = 42$) cũng hình thành qua lai xa và đa bội hoá.",
  ], S(420, 150, chain(6, 24, 92, 60, 14, [["Loài A", "$2n_A$"], ["Lai xa:", "con lai", "$n_A + n_B$"], ["Đa bội", "hoá"], ["Song nhị bội", "$2n_A + 2n_B$"]]),
      T(52, 16, "× Loài B (2n)", "t sm"),
      T(158, 102, "bất thụ (NST không", "t sm a"), T(158, 116, "tương đồng)", "t sm a"),
      T(366, 102, "hữu thụ,", "t sm a"), T(366, 116, "loài mới", "t sm a"),
      cap="Hình thành loài bằng lai xa và đa bội hoá"),
  [(r"Tính số NST khi hình thành loài bằng lai xa và đa bội hoá", r"Con lai nhận $n$ của mỗi loài: $n_A + n_B$; thể song nhị bội: $2n_A + 2n_B$. Giao tử của thể song nhị bội có $n_A + n_B$ NST.",
    [(r"Loài A có $2n = 20$, loài B có $2n = 16$. Lai xa rồi đa bội hoá tạo loài mới. Tính số NST trong tế bào sinh dưỡng của con lai, của loài mới và trong giao tử của loài mới.", [
      r"Con lai nhận $10 + 8 = 18$ NST (bất thụ vì không có cặp tương đồng).",
      r"Đa bội hoá: thể song nhị bội có $20 + 16 = 36$ NST.",
      r"Giao tử của loài mới có $10 + 8 = 18$ NST.",
      r"Vậy con lai có 18 NST, loài mới 36 NST, giao tử của loài mới 18 NST."])]),
   (r"Phân biệt các con đường hình thành loài", r"Có trở ngại địa lí chia cắt → khác khu vực; cùng vùng nhưng khác tập tính, ổ sinh thái hoặc lai xa – đa bội → cùng khu vực.",
    [(r"Từ một loài chim trên đất liền, một nhóm nhỏ bay ra đảo xa, sau hàng triệu năm trở thành loài mới không còn giao phối với loài gốc. Đây là con đường nào? Vai trò của cách li địa lí?", [
      r"Hai quần thể sống ở hai khu vực địa lí khác nhau, bị biển ngăn cách → hình thành loài khác khu vực địa lí.",
      r"Cách li địa lí ngăn dòng gene giữa đảo và đất liền, giúp sự khác biệt vốn gene (do CLTN, phiêu bạt di truyền, đột biến) được tích luỹ.",
      r"Vậy đây là hình thành loài khác khu vực địa lí; cách li địa lí duy trì sự khác biệt vốn gene, dẫn đến cách li sinh sản."])]),
  ]),
 U(r"Tiến hoá lớn và cây phát sinh chủng loại", [
   r"<b>Tiến hoá lớn</b> là quá trình hình thành các đơn vị phân loại trên loài (chi, họ, bộ, lớp, ngành, giới) diễn ra trên quy mô lớn, qua thời gian địa chất rất dài; nghiên cứu chủ yếu qua hoá thạch, giải phẫu so sánh và dữ liệu phân tử.",
   r"<b>Cây phát sinh chủng loại</b> mô tả mối quan hệ họ hàng giữa các loài: mỗi điểm phân nhánh là một <b>tổ tiên chung</b>; hai nhóm có chung điểm phân nhánh càng gần thì họ hàng càng gần. Sinh giới hiện nay được chia thành ba lãnh giới: <b>Vi khuẩn</b>, <b>Cổ khuẩn</b> và <b>Nhân thực</b>.",
   r"Các hình thức: <b>tiến hoá phân li</b> (từ một tổ tiên chung phân hoá thành nhiều nhóm thích nghi với điều kiện khác nhau – tạo cơ quan tương đồng); <b>tiến hoá đồng quy</b> (các nhóm khác nguồn gốc có đặc điểm giống nhau do sống trong điều kiện tương tự – tạo cơ quan tương tự, ví dụ cá mập và cá heo có hình dạng thuôn giống nhau).",
   r"<b>Chiều hướng</b> chung của sinh giới: ngày càng <b>đa dạng</b>, tổ chức ngày càng <b>phức tạp</b>, thích nghi ngày càng <b>hợp lí</b> (thích nghi là quan trọng nhất). Lịch sử sự sống có những đợt <b>tuyệt chủng hàng loạt</b> (5 lần lớn) và sau đó là các đợt bùng nổ phát sinh loài mới chiếm các ổ sinh thái trống.",
  ], S(420, 200, L(290, 40, 290, 60, "s"), L(370, 40, 370, 60, "s"), L(290, 60, 370, 60, "s"), L(330, 60, 330, 90, "s"),
      L(210, 40, 210, 90, "s"), L(210, 90, 330, 90, "s"), L(270, 90, 270, 120, "s"),
      L(130, 40, 130, 120, "s"), L(130, 120, 270, 120, "s"), L(200, 120, 200, 150, "s"),
      L(50, 40, 50, 150, "s"), L(50, 150, 200, 150, "s"), L(125, 150, 125, 172, "s"),
      D(330, 60), D(270, 90), D(200, 120), D(125, 150),
      T(50, 30, "Cá xương", "t sm"), T(130, 30, "Lưỡng cư", "t sm"), T(210, 30, "Thú", "t sm"), T(290, 30, "Bò sát", "t sm"), T(370, 30, "Chim", "t sm"),
      T(125, 188, "tổ tiên chung của động vật có xương sống", "t sm a"),
      T(340, 112, "• điểm phân nhánh", "t sm g"), T(340, 128, "= tổ tiên chung", "t sm g"),
      cap="Cây phát sinh chủng loại đơn giản của một số nhóm động vật có xương sống"),
  [(r"Đọc cây phát sinh chủng loại", r"Hai nhóm có tổ tiên chung gần nhất (điểm phân nhánh gần ngọn nhất) là họ hàng gần nhất; nhóm tách ra ở gốc là họ hàng xa nhất.",
    [(r"Dựa vào cây phát sinh trong hình, bò sát có quan hệ họ hàng gần với chim hơn hay với thú hơn? Nhóm nào tách ra sớm nhất?", [
      r"Bò sát và chim cùng xuất phát từ điểm phân nhánh gần ngọn nhất → có tổ tiên chung gần nhất.",
      r"Thú chỉ nối với nhóm (bò sát + chim) ở điểm phân nhánh sâu hơn.",
      r"Cá xương tách ra ở điểm phân nhánh gần gốc nhất.",
      r"Vậy bò sát gần chim hơn gần thú; cá xương là nhóm tách ra sớm nhất."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 9 ─────────────────────────────
CH(r"Chương 9. Sự phát sinh và phát triển của sự sống trên Trái Đất", [
  r"Sự sống phát sinh qua <b>tiến hoá hoá học → tiến hoá tiền sinh học → tiến hoá sinh học</b>.",
  r"Lịch sử Trái Đất chia thành các đại: Thái cổ, Nguyên sinh, Cổ sinh, Trung sinh, Tân sinh; loài người hiện đại <i>Homo sapiens</i> xuất hiện ở châu Phi khoảng 300 000 năm trước.",
 ], [
 U(r"Nguồn gốc sự sống và sự phát triển sự sống qua các đại địa chất", [
   r"<b>Tiến hoá hoá học</b>: trong khí quyển nguyên thuỷ (chưa có hoặc rất ít $\mathrm{O_2}$; có $\mathrm{CH_4}$, $\mathrm{NH_3}$, $\mathrm{H_2}$, hơi nước…), dưới tác dụng của năng lượng tự nhiên (sét, tia UV, núi lửa), các chất vô cơ hình thành chất hữu cơ đơn giản (amino acid, nucleotide) rồi trùng phân thành đại phân tử. <b>Thí nghiệm Miller – Urey (1953)</b> tạo được amino acid từ hỗn hợp khí trên khi phóng điện. RNA có lẽ là phân tử tự tái bản và xúc tác đầu tiên (giả thuyết “thế giới RNA”).",
   r"<b>Tiến hoá tiền sinh học</b>: các đại phân tử được bao bọc bởi màng lipid tạo thành <b>tế bào nguyên thuỷ</b> có khả năng trao đổi chất, phân chia, duy trì thành phần; CLTN giữ lại những tế bào có tổ chức phù hợp. <b>Tiến hoá sinh học</b>: từ tế bào nguyên thuỷ hình thành các sinh vật nhân sơ (hoá thạch khoảng 3,5 tỉ năm), rồi nhân thực (khoảng 2 tỉ năm trước), đa bào và toàn bộ sinh giới ngày nay.",
   r"<b>Các đại địa chất</b>: <b>Thái cổ</b> – xuất hiện sinh vật nhân sơ; <b>Nguyên sinh</b> – tích luỹ $\mathrm{O_2}$ do vi khuẩn lam quang hợp, xuất hiện nhân thực, đa bào; <b>Cổ sinh</b> (khoảng 541 – 252 triệu năm): bùng nổ các ngành động vật (kỉ Cambri), thực vật và động vật lên cạn (Silur, Devon), lưỡng cư, rừng quyết khổng lồ và bò sát (Than đá), cuối kỉ Permi xảy ra đợt tuyệt chủng lớn nhất.",
   r"<b>Trung sinh</b> (252 – 66 triệu năm): kỉ Tam điệp, Jura, Phấn trắng; bò sát (khủng long) thống trị, xuất hiện thú và chim, cây hạt trần ưu thế, cây hạt kín xuất hiện; cuối kỉ Phấn trắng khủng long tuyệt chủng (liên quan va chạm thiên thạch). <b>Tân sinh</b> (66 triệu năm – nay): thú, chim, côn trùng và cây hạt kín phát triển mạnh; kỉ Đệ tứ xuất hiện loài người.",
   r"Đại và kỉ được phân chia dựa vào những biến đổi lớn về địa chất, khí hậu và các hoá thạch điển hình. Sự sống phát triển gắn liền với biến đổi của Trái Đất: trôi dạt lục địa, băng hà, thay đổi nồng độ $\mathrm{O_2}$, $\mathrm{CO_2}$.",
  ], S(420, 170, box(4, 10, 80, 30, "Thái cổ"), box(88, 10, 80, 30, "Nguyên sinh"), box(172, 10, 80, 30, "Cổ sinh"), box(256, 10, 80, 30, "Trung sinh"), box(340, 10, 76, 30, "Tân sinh"),
      Ar(4, 50, 414, 50, "s"),
      T(44, 66, "trước", "t sm g"), T(44, 80, "2,5 tỉ năm", "t sm g"), T(128, 66, "2,5 tỉ –", "t sm g"), T(128, 80, "541 triệu", "t sm g"),
      T(212, 66, "541 – 252", "t sm g"), T(212, 80, "triệu năm", "t sm g"), T(296, 66, "252 – 66", "t sm g"), T(296, 80, "triệu năm", "t sm g"),
      T(378, 66, "66 triệu", "t sm g"), T(378, 80, "năm – nay", "t sm g"),
      box(4, 92, 80, 46, ["nhân sơ", "đầu tiên"], "s f2"), box(88, 92, 80, 46, ["nhân thực,", "đa bào"], "s f2"), box(172, 92, 80, 46, ["sinh vật", "lên cạn"], "s f2"),
      box(256, 92, 80, 46, ["bò sát,", "khủng long"], "s f2"), box(340, 92, 76, 46, ["thú, chim,", "loài người"], "s f2"),
      T(210, 160, "Thời gian (không theo tỉ lệ) →", "t sm"),
      cap="Các đại địa chất và sự kiện sinh học nổi bật"),
  [(r"Sắp xếp các sự kiện trong lịch sử sự sống", r"Nhớ trình tự: tiến hoá hoá học → tế bào nguyên thuỷ → nhân sơ → nhân thực → đa bào → lên cạn → bò sát → thú, chim → loài người; gắn với các đại Thái cổ → Nguyên sinh → Cổ sinh → Trung sinh → Tân sinh.",
    [(r"Sắp xếp theo thứ tự xuất hiện: (a) khủng long; (b) tế bào nhân sơ; (c) loài người; (d) thực vật lên cạn; (e) tế bào nhân thực.", [
      r"Nhân sơ xuất hiện ở đại Thái cổ; nhân thực ở đại Nguyên sinh.",
      r"Thực vật lên cạn ở đại Cổ sinh; khủng long thống trị ở đại Trung sinh.",
      r"Loài người xuất hiện ở kỉ Đệ tứ, đại Tân sinh.",
      r"Vậy thứ tự là (b) → (e) → (d) → (a) → (c)."])]),
  ]),
 U(r"Sự phát sinh loài người", [
   r"<b>Bằng chứng nguồn gốc động vật</b> của loài người: người có nhiều đặc điểm giống thú (có lông mao, tuyến sữa, đẻ con), đặc biệt giống <b>vượn người</b> (tinh tinh, gorilla, đười ươi, vượn): không đuôi, có nhóm máu, bộ gene giống nhau cao (người – tinh tinh khoảng 98–99%). Vượn người ngày nay và người có <b>chung tổ tiên</b>; vượn người hiện đại không phải tổ tiên trực tiếp của người.",
   r"<b>Các giai đoạn</b>: <i>Australopithecus</i> (vượn người phương Nam, khoảng 4 – 2 triệu năm trước) đi bằng hai chân; <i>Homo habilis</i> (người khéo léo, khoảng 2,4 – 1,4 triệu năm) não khoảng 600 – 700 $\mathrm{cm^3}$, biết chế tác công cụ đá; <i>Homo erectus</i> (người đứng thẳng) não khoảng 900 – 1100 $\mathrm{cm^3}$, biết dùng lửa, di cư ra khỏi châu Phi; <i>Homo sapiens</i> (người hiện đại) não khoảng 1350 $\mathrm{cm^3}$.",
   r"<b>Giả thuyết “ra đi từ châu Phi”</b>: <i>Homo sapiens</i> xuất hiện ở châu Phi khoảng 300 000 năm trước, sau đó phát tán ra các châu lục khác (khoảng 70 000 – 50 000 năm trước) thay thế các loài người cổ (có lai với người Neanderthal); được ủng hộ bởi dữ liệu DNA ti thể và NST Y.",
   r"<b>Tiến hoá sinh học và tiến hoá văn hoá</b>: các nhân tố sinh học (đột biến, CLTN…) đóng vai trò chính ở giai đoạn đầu; về sau <b>tiến hoá văn hoá</b> (lao động, ngôn ngữ, chữ viết, công cụ, khoa học, xã hội) trở thành nhân tố quan trọng, giúp con người ít phụ thuộc vào thiên nhiên và trở thành loài thống trị. Đi kèm là trách nhiệm bảo vệ môi trường và các loài khác.",
  ], S(420, 160, chain(6, 20, 92, 58, 12, [["Australo-", "pithecus", "4–2 tr. năm"], ["H. habilis", "2,4–1,4", "tr. năm"], ["H. erectus", "dùng lửa,", "rời châu Phi"], ["H. sapiens", "~300 000", "năm – nay"]]),
      T(210, 104, "Thể tích não tăng: ~450 → ~650 → ~1000 → ~1350 cm³", "t sm a"),
      T(210, 128, "Đi thẳng → công cụ đá → lửa → ngôn ngữ, văn hoá", "t sm"),
      cap="Các mốc chính trong quá trình phát sinh loài người (giản lược)"),
  [(r"Phân tích bằng chứng về nguồn gốc loài người", r"Đặc điểm chung với thú/vượn người → chứng minh nguồn gốc động vật, chung tổ tiên; đặc điểm riêng (não lớn, đi thẳng, tiếng nói, tư duy trừu tượng) → kết quả tiến hoá sinh học và văn hoá.",
    [(r"Vì sao nói người và tinh tinh có chung tổ tiên mà không nói người tiến hoá từ tinh tinh?", [
      r"Người và tinh tinh giống nhau rất nhiều về giải phẫu và bộ gene → có quan hệ họ hàng rất gần.",
      r"Tinh tinh hiện nay cũng đã tiến hoá độc lập hàng triệu năm từ điểm phân nhánh chung với dòng người, nên là “anh em họ” chứ không phải tổ tiên.",
      r"Vậy người và tinh tinh là hai nhánh tách ra từ một tổ tiên chung (khoảng 6 – 7 triệu năm trước), không phải người được tiến hoá từ tinh tinh."])]),
  ]),
 ]),

# ───────────────────────────── CHƯƠNG 10 ─────────────────────────────
CH(r"Chương 10. Sinh thái học cá thể: môi trường và các nhân tố sinh thái", [
  r"Mỗi sinh vật sống trong <b>môi trường</b> và chịu tác động của các <b>nhân tố sinh thái</b> vô sinh và hữu sinh; mỗi loài có <b>giới hạn sinh thái</b> và <b>ổ sinh thái</b> riêng.",
  r"Sinh vật có các đặc điểm <b>thích nghi</b> về hình thái, sinh lí, tập tính với ánh sáng, nhiệt độ, độ ẩm…; nhiều hoạt động có tính <b>nhịp sinh học</b>.",
 ], [
 U(r"Môi trường và các nhân tố sinh thái", [
   r"<b>Môi trường sống</b> là phần không gian bao quanh sinh vật, gồm các nhân tố ảnh hưởng trực tiếp hoặc gián tiếp đến sự sống, sinh trưởng, phát triển, sinh sản của sinh vật. Các loại môi trường: <b>trên cạn</b>, <b>nước</b>, <b>đất</b>, <b>sinh vật</b> (cơ thể sinh vật khác, ví dụ môi trường của vật kí sinh).",
   r"<b>Nhân tố sinh thái</b>: <b>vô sinh</b> (ánh sáng, nhiệt độ, độ ẩm, gió, đất, nước, chất khoáng…) và <b>hữu sinh</b> (các sinh vật khác và mối quan hệ giữa chúng; con người là nhân tố hữu sinh có tác động mạnh nhất). Các nhân tố tác động <b>đồng thời, tổng hợp</b>, ảnh hưởng qua lại; mỗi nhân tố tác động khác nhau lên các giai đoạn sống khác nhau.",
   r"<b>Giới hạn sinh thái</b>: khoảng giá trị của một nhân tố sinh thái mà trong đó sinh vật tồn tại và phát triển ổn định, giới hạn bởi <b>giới hạn dưới</b> và <b>giới hạn trên</b>. Trong đó có <b>khoảng thuận lợi</b> (sinh vật sống tốt nhất, có <b>điểm cực thuận</b>) và <b>khoảng chống chịu</b> (hoạt động sinh lí bị ức chế). Ví dụ cá rô phi ở Việt Nam: 5,6 °C – 42 °C, cực thuận khoảng 30 °C. Loài có giới hạn sinh thái rộng với nhiều nhân tố thường phân bố rộng.",
   r"<b>Ổ sinh thái</b> của một loài là “không gian sinh thái” mà ở đó tất cả các nhân tố sinh thái nằm trong giới hạn cho phép loài tồn tại và phát triển lâu dài (gồm nơi ở, nguồn thức ăn, thời gian hoạt động…). <b>Nơi ở</b> chỉ là địa điểm cư trú. Các loài cùng nơi ở có thể giảm cạnh tranh nhờ <b>phân hoá ổ sinh thái</b> (khác kích thước thức ăn, tầng kiếm ăn, giờ hoạt động).",
   r"<b>Quy luật tác động</b>: nhân tố ở gần giới hạn chịu đựng (thiếu hoặc thừa) trở thành <b>nhân tố giới hạn</b>, quyết định sự sinh trưởng của sinh vật. Ứng dụng: bố trí cây trồng, vật nuôi đúng vùng phù hợp, tạo điều kiện gần điểm cực thuận để đạt năng suất cao.",
  ], S(420, 190, Ar(30, 160, 410, 160, "s"), Ar(30, 160, 30, 20, "s"),
      T(405, 152, "t°C", "t sm", "end"), T(36, 24, "mức sống", "t sm", "start"),
      P(curve(lambda x: 160 - 110 * math.exp(-((x - 210) / 70) ** 2), 60, 360), "s a", False),
      L(60, 160, 60, 50, "s d"), L(360, 160, 360, 50, "s d"), L(160, 160, 160, 68, "s g"), L(260, 160, 260, 68, "s g"),
      T(210, 140, "khoảng thuận lợi", "t sm"), T(98, 104, "chống chịu", "t sm"), T(322, 104, "chống chịu", "t sm"),
      T(60, 176, "5,6 (GH dưới)", "t sm"), T(210, 176, "30 (cực thuận)", "t sm"), T(360, 176, "42 (GH trên)", "t sm"),
      cap="Giới hạn sinh thái về nhiệt độ của cá rô phi ở Việt Nam"),
  [(r"Xác định giới hạn sinh thái và vùng phân bố", r"Giới hạn sinh thái chung của loài với nhiều nhân tố là phần giao của các giới hạn; nơi nào có giá trị nhân tố nằm ngoài giới hạn thì loài không sống được.",
    [(r"Cá chép có giới hạn nhiệt độ 2 °C – 44 °C, cá rô phi 5,6 °C – 42 °C. Loài nào có khả năng phân bố rộng hơn? Ở vùng có nhiệt độ mùa đông xuống 4 °C, loài nào sống được?", [
      r"Khoảng chịu nhiệt của cá chép: $44 - 2 = 42$ °C; của cá rô phi: $42 - 5{,}6 = 36{,}4$ °C → cá chép có giới hạn rộng hơn.",
      r"4 °C nằm trong giới hạn của cá chép (≥ 2 °C) nhưng dưới giới hạn dưới của cá rô phi (5,6 °C).",
      r"Vậy cá chép phân bố rộng hơn và sống được ở vùng đó; cá rô phi sẽ chết rét."])]),
   (r"Phân biệt nơi ở và ổ sinh thái", r"Nơi ở: “địa chỉ”; ổ sinh thái: “nghề nghiệp” (thức ăn, cách kiếm ăn, thời gian hoạt động, điều kiện sống). Hai loài trùng ổ sinh thái càng nhiều thì cạnh tranh càng mạnh.",
    [(r"Trên một cây to, chim sâu ăn sâu ở tán lá, chim gõ kiến ăn ấu trùng trong thân cây. Hai loài có cùng nơi ở, cùng ổ sinh thái không? Ý nghĩa?", [
      r"Cả hai cùng sống trên một cây → cùng nơi ở.",
      r"Thức ăn và vị trí kiếm ăn khác nhau → ổ sinh thái khác nhau.",
      r"Vậy hai loài cùng nơi ở nhưng khác ổ sinh thái, nhờ phân hoá ổ sinh thái mà giảm cạnh tranh, cùng tồn tại."])]),
  ]),
 U(r"Sự thích nghi của sinh vật với các nhân tố sinh thái", [
   r"<b>Ánh sáng</b>: thực vật chia thành <b>cây ưa sáng</b> (lá nhỏ, dày, màu nhạt, xếp nghiêng, mọc nơi trống trải: lúa, phi lao, bạch đàn) và <b>cây ưa bóng</b> (lá to, mỏng, màu xanh đậm, xếp ngang, nhiều diệp lục: lá lốt, dương xỉ, vạn niên thanh). Động vật: nhóm hoạt động ban ngày và ban đêm; ánh sáng giúp định hướng, kiếm ăn, sinh sản. <b>Quang chu kì</b> (độ dài ngày) điều khiển ra hoa, di cư, sinh sản.",
   r"<b>Nhiệt độ</b>: sinh vật <b>biến nhiệt</b> (thân nhiệt thay đổi theo môi trường: thực vật, cá, lưỡng cư, bò sát) và <b>hằng nhiệt</b> (chim, thú). <b>Quy tắc Bergmann</b>: động vật hằng nhiệt ở vùng lạnh có kích thước cơ thể lớn hơn loài tương tự ở vùng nóng (tỉ lệ S/V nhỏ, giảm toả nhiệt). <b>Quy tắc Allen</b>: ở vùng lạnh, các phần thò ra (tai, đuôi, chi) nhỏ hơn. Với biến nhiệt, <b>tổng nhiệt hữu hiệu</b> của một giai đoạn phát triển là hằng số: $S = (T - C) \cdot D$ ($T$: nhiệt độ môi trường, $C$: ngưỡng nhiệt phát triển, $D$: số ngày).",
   r"<b>Nước và độ ẩm</b>: thực vật ưa ẩm, chịu hạn (lá biến thành gai, thân mọng nước, rễ sâu – xương rồng); động vật vùng sa mạc hoạt động đêm, nước tiểu đặc. <b>Nhịp sinh học</b>: phản ứng nhịp nhàng của sinh vật với biến đổi có chu kì của môi trường – nhịp ngày đêm (lá cây trinh nữ, giờ ngủ), nhịp mùa (cây rụng lá mùa đông, chim di cư, gấu ngủ đông), nhịp thuỷ triều.",
   r"Ứng dụng: trồng xen cây ưa sáng với cây ưa bóng; điều khiển quang chu kì để cây ra hoa trái vụ (thắp đèn cho thanh long); dự báo số thế hệ sâu hại dựa vào tổng nhiệt hữu hiệu để phòng trừ kịp thời.",
  ], S(420, 170, table(10, 8, [["Đặc điểm", "Cây ưa sáng", "Cây ưa bóng"],
                                ["Phiến lá", "nhỏ, dày", "to, mỏng"],
                                ["Màu lá", "xanh nhạt", "xanh đậm"],
                                ["Cách xếp lá", "nghiêng", "nằm ngang"],
                                ["Lục lạp, diệp lục", "ít, nhỏ", "nhiều, lớn"],
                                ["Ví dụ", "lúa, phi lao", "lá lốt, dương xỉ"]], [130, 135, 135], rh=26),
      cap="So sánh đặc điểm thích nghi của cây ưa sáng và cây ưa bóng"),
  [(r"Tính tổng nhiệt hữu hiệu và số thế hệ", r"$S = (T - C) \cdot D$ là hằng số với mỗi loài; ở nhiệt độ mới $T'$: $D' = \dfrac{S}{T' - C}$. Số thế hệ trong năm = tổng nhiệt hữu hiệu của năm chia $S$.",
    [(r"Một loài sâu có ngưỡng nhiệt phát triển $C = 10$ °C; ở 25 °C vòng đời là 20 ngày. Tính tổng nhiệt hữu hiệu và thời gian vòng đời ở 20 °C.", [
      r"$S = (25 - 10) \times 20 = 300$ độ.ngày.",
      r"Ở 20 °C: $D = \dfrac{300}{20 - 10} = 30$ ngày.",
      r"Vậy tổng nhiệt hữu hiệu là 300 độ.ngày; ở 20 °C vòng đời kéo dài 30 ngày."])]),
   (r"Giải thích đặc điểm thích nghi", r"Gắn đặc điểm hình thái/sinh lí với nhân tố sinh thái và lợi ích (giảm mất nhiệt, giảm mất nước, tăng hấp thụ ánh sáng…).",
    [(r"Vì sao gấu Bắc cực có kích thước lớn hơn gấu ở vùng nhiệt đới, còn tai thỏ Bắc cực ngắn hơn tai thỏ ở vùng nóng?", [
      r"Cơ thể lớn có tỉ lệ diện tích bề mặt / thể tích nhỏ → giảm toả nhiệt, giữ ấm (quy tắc Bergmann).",
      r"Tai, đuôi nhỏ làm giảm diện tích toả nhiệt (quy tắc Allen).",
      r"Vậy đó là các đặc điểm thích nghi giúp động vật hằng nhiệt giữ nhiệt ở vùng lạnh."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 11 ─────────────────────────────
CH(r"Chương 11. Sinh thái học quần thể", [
  r"Quần thể có các <b>đặc trưng</b>: kích thước, mật độ, tỉ lệ giới tính, nhóm tuổi, kiểu phân bố; giữa các cá thể có quan hệ <b>hỗ trợ</b> và <b>cạnh tranh</b>.",
  r"Quần thể tăng trưởng theo đường cong <b>J</b> (môi trường không giới hạn) hoặc <b>S</b> (môi trường giới hạn, sức chứa K); kích thước luôn <b>biến động</b> và được <b>điều chỉnh</b> về trạng thái cân bằng.",
 ], [
 U(r"Quần thể sinh vật và các đặc trưng cơ bản", [
   r"<b>Quần thể</b> là tập hợp các cá thể cùng loài, sống trong một khoảng không gian xác định, vào một thời điểm nhất định, có khả năng sinh sản tạo thế hệ mới. <b>Quan hệ hỗ trợ</b> (sống bầy đàn, quần tụ, hiệu suất nhóm: chống kẻ thù, kiếm ăn, chịu gió hạn tốt hơn – ví dụ hiện tượng nối liền rễ ở thông). <b>Quan hệ cạnh tranh</b> khi mật độ cao, thiếu nguồn sống (tranh thức ăn, nơi ở, bạn tình; tự tỉa thưa ở thực vật; ăn thịt đồng loại) giúp số lượng phù hợp nguồn sống.",
   r"<b>Kích thước</b> quần thể: số cá thể (hoặc sinh khối) của quần thể; dao động giữa <b>kích thước tối thiểu</b> (dưới mức này quần thể dễ suy thoái, diệt vong) và <b>tối đa</b> (phù hợp sức chứa môi trường). $N_{t} = N_0 + B - D + I - E$ (B: sinh sản, D: tử vong, I: nhập cư, E: xuất cư). <b>Mật độ</b>: số cá thể trên một đơn vị diện tích hoặc thể tích – đặc trưng quan trọng nhất, ảnh hưởng đến nguồn sống, sinh sản, tử vong.",
   r"<b>Tỉ lệ giới tính</b>: tỉ lệ số cá thể đực / cái, thường xấp xỉ $1 : 1$, thay đổi theo loài, mùa, điều kiện sống (nhiệt độ ấp trứng ở rùa…). <b>Nhóm tuổi</b>: trước sinh sản, sinh sản, sau sinh sản; biểu diễn bằng <b>tháp tuổi</b>: <b>phát triển</b> (đáy rộng), <b>ổn định</b> (đáy vừa phải), <b>suy thoái</b> (đáy hẹp).",
   r"<b>Kiểu phân bố</b>: <b>theo nhóm</b> (phổ biến nhất, khi nguồn sống phân bố không đều, cá thể hỗ trợ nhau), <b>đồng đều</b> (khi nguồn sống đều và cạnh tranh gay gắt, ví dụ chim cánh cụt làm tổ, cây thông trong rừng), <b>ngẫu nhiên</b> (nguồn sống đều, ít cạnh tranh – sâu trên tán lá).",
  ], S(420, 170, P([(30, 130), (130, 130), (95, 90), (65, 90)], "s f1"), P([(65, 90), (95, 90), (85, 60), (75, 60)], "s f2"), P([(75, 60), (85, 60), (80, 40)], "s"),
      P([(160, 130), (240, 130), (235, 90), (165, 90)], "s f1"), P([(165, 90), (235, 90), (225, 60), (175, 60)], "s f2"), P([(175, 60), (225, 60), (210, 40), (190, 40)], "s"),
      P([(300, 130), (360, 130), (370, 90), (290, 90)], "s f1"), P([(290, 90), (370, 90), (355, 60), (305, 60)], "s f2"), P([(305, 60), (355, 60), (340, 40), (320, 40)], "s"),
      T(80, 152, "Phát triển", "t sm b"), T(200, 152, "Ổn định", "t sm b"), T(330, 152, "Suy thoái", "t sm b"),
      R(10, 8, 12, 10, "s f1"), T(26, 17, "trước sinh sản", "t sm", "start"), R(130, 8, 12, 10, "s f2"), T(146, 17, "sinh sản", "t sm", "start"),
      R(220, 8, 12, 10, "s"), T(236, 17, "sau sinh sản", "t sm", "start"),
      cap="Ba dạng tháp tuổi của quần thể"),
  [(r"Tính kích thước và mật độ quần thể", r"Mật độ = số cá thể / diện tích (thể tích); $N_t = N_0 + B - D + I - E$. Tỉ lệ sinh/tử tính theo % so với $N_0$.",
    [(r"Một quần thể chuột đồng trên cánh đồng 50 ha có 1500 con đầu năm. Trong năm tỉ lệ sinh 40%, tỉ lệ tử 15%, nhập cư 100 con, xuất cư 50 con. Tính mật độ đầu năm và kích thước cuối năm.", [
      r"Mật độ đầu năm: $1500 : 50 = 30$ con/ha.",
      r"Sinh: $40\% \times 1500 = 600$; tử: $15\% \times 1500 = 225$.",
      r"$N = 1500 + 600 - 225 + 100 - 50 = 1925$ con.",
      r"Vậy mật độ đầu năm là 30 con/ha; cuối năm quần thể có 1925 con."])]),
   (r"Nhận định trạng thái quần thể qua tháp tuổi", r"So tỉ lệ nhóm trước sinh sản với nhóm sinh sản: lớn hơn rõ → phát triển; tương đương → ổn định; nhỏ hơn → suy thoái.",
    [(r"Quần thể cá ở một hồ có tỉ lệ cá con (trước sinh sản) 15%, cá sinh sản 50%, cá già 35%. Nhận xét và đề xuất cách khai thác.", [
      r"Nhóm trước sinh sản nhỏ hơn nhiều nhóm sinh sản → tháp tuổi có đáy hẹp → quần thể suy thoái (có thể đã bị đánh bắt quá mức cá con).",
      r"Cần hạn chế đánh bắt, dùng lưới mắt to để không bắt cá nhỏ, thả thêm cá giống, cấm khai thác mùa sinh sản.",
      r"Vậy quần thể đang suy thoái, cần giảm khai thác và bảo vệ cá con."])]),
  ]),
 U(r"Tăng trưởng và điều chỉnh số lượng cá thể của quần thể", [
   r"<b>Tăng trưởng theo tiềm năng sinh học</b> (đường cong <b>hình J</b>): khi môi trường không bị giới hạn (nguồn sống dồi dào, không có kẻ thù), quần thể tăng theo hàm mũ: $N_t = N_0 (1 + r)^t$ (hoặc $\dfrac{dN}{dt} = rN$), $r$ là tốc độ tăng trưởng riêng. Gặp ở vi khuẩn trong giai đoạn đầu nuôi cấy, loài mới xâm lấn vùng mới.",
   r"<b>Tăng trưởng thực tế</b> (đường cong <b>hình S</b>, logistic): môi trường có giới hạn, quần thể tăng nhanh rồi chậm dần khi tiến tới <b>sức chứa môi trường K</b> (kích thước tối đa môi trường có thể duy trì): $\dfrac{dN}{dt} = rN\dfrac{K - N}{K}$. Tốc độ tăng nhanh nhất khi $N = \dfrac{K}{2}$.",
   r"<b>Biến động số lượng</b>: <b>theo chu kì</b> (ngày đêm, mùa, nhiều năm – ví dụ thỏ rừng và linh miêu ở Canada biến động chu kì khoảng 9 – 10 năm; muỗi nhiều vào mùa mưa) và <b>không theo chu kì</b> (do lũ lụt, cháy rừng, rét đậm, dịch bệnh, con người khai thác). Nguyên nhân: nhân tố <b>không phụ thuộc mật độ</b> (khí hậu) và <b>phụ thuộc mật độ</b> (cạnh tranh, dịch bệnh, vật ăn thịt).",
   r"<b>Điều chỉnh số lượng</b>: khi mật độ tăng cao → cạnh tranh tăng, sinh sản giảm, tử vong và xuất cư tăng → số lượng giảm; khi mật độ thấp thì ngược lại → quần thể đạt <b>trạng thái cân bằng</b> phù hợp nguồn sống. Ứng dụng: khai thác hợp lí (giữ quần thể gần $\dfrac{K}{2}$), phòng trừ dịch hại, bảo tồn loài; quần thể người cần kiểm soát dân số phù hợp tài nguyên.",
  ], S(420, 180, Ar(30, 160, 405, 160, "s"), Ar(30, 160, 30, 15, "s"), T(400, 176, "thời gian", "t sm", "end"), T(36, 20, "N", "t it", "start"),
      P(curve(lambda x: 160 - 4 * math.exp((x - 30) / 33), 30, 146), "s a", False),
      P(curve(lambda x: 160 - 110 / (1 + math.exp(-(x - 220) / 30)), 40, 400), "s", False),
      L(30, 50, 405, 50, "s d"), T(400, 44, "sức chứa K", "t sm", "end"),
      T(100, 40, "hình J", "t sm a"), T(300, 80, "hình S", "t sm b"),
      cap="Đường cong tăng trưởng hình J (tiềm năng sinh học) và hình S (thực tế)"),
  [(r"Tính kích thước quần thể tăng trưởng theo hàm mũ", r"$N_t = N_0 (1 + r)^t$ với $r$ là tỉ lệ tăng mỗi chu kì; vi khuẩn phân đôi: $N = N_0 \cdot 2^n$ ($n$ số lần phân chia).",
    [(r"Một quần thể có 1000 cá thể, tốc độ tăng trưởng 10%/năm, môi trường chưa bị giới hạn. Tính số cá thể sau 3 năm.", [
      r"$N_3 = 1000 \times (1 + 0{,}1)^3 = 1000 \times 1{,}331$.",
      r"$N_3 = 1331$ cá thể.",
      r"Vậy sau 3 năm quần thể có khoảng 1331 cá thể."])]),
   (r"Phân tích biến động số lượng", r"Có lặp lại đều đặn → theo chu kì (tìm nguyên nhân: mùa, con mồi – vật ăn thịt); đột ngột do sự cố → không theo chu kì.",
    [(r"Số lượng ếch nhái giảm mạnh sau một đợt rét đậm bất thường; số lượng muỗi tăng vào mỗi mùa mưa. Đây là những kiểu biến động nào?", [
      r"Rét đậm bất thường không lặp lại đều đặn → biến động không theo chu kì, do nhân tố không phụ thuộc mật độ.",
      r"Muỗi tăng vào mùa mưa hằng năm → biến động theo chu kì mùa.",
      r"Vậy ếch nhái biến động không theo chu kì, muỗi biến động theo chu kì mùa."])]),
  ]),
 ]),

# ───────────────────────────── CHƯƠNG 12 ─────────────────────────────
CH(r"Chương 12. Quần xã sinh vật", [
  r"Quần xã có các đặc trưng về <b>thành phần loài</b> (độ đa dạng, loài ưu thế, loài đặc trưng, loài chủ chốt) và <b>cấu trúc</b> (phân bố không gian, cấu trúc dinh dưỡng).",
  r"Các loài trong quần xã có quan hệ <b>hỗ trợ</b> hoặc <b>đối kháng</b>; quần xã biến đổi tuần tự qua <b>diễn thế sinh thái</b>.",
 ], [
 U(r"Quần xã sinh vật và các mối quan hệ giữa các loài", [
   r"<b>Quần xã</b> là tập hợp các quần thể sinh vật thuộc nhiều loài khác nhau, cùng sống trong một không gian và thời gian nhất định, có mối quan hệ gắn bó với nhau như một thể thống nhất. <b>Đặc trưng thành phần loài</b>: số lượng loài và số cá thể mỗi loài (<b>độ đa dạng</b>); <b>loài ưu thế</b> (số lượng, sinh khối lớn, hoạt động mạnh, ví dụ thực vật hạt kín trên cạn); <b>loài đặc trưng</b> (chỉ có hoặc có nhiều ở quần xã đó, ví dụ cây cọ ở Phú Thọ); <b>loài chủ chốt</b> (thường là vật ăn thịt đầu bảng, kiểm soát quần xã).",
   r"<b>Cấu trúc không gian</b>: phân tầng theo chiều thẳng đứng (rừng mưa nhiệt đới nhiều tầng cây; thực vật phân tầng kéo theo động vật phân tầng) và theo chiều ngang (từ bờ ra khơi, từ chân núi lên đỉnh). Phân bố không gian giúp giảm cạnh tranh, tận dụng nguồn sống. <b>Cấu trúc dinh dưỡng</b>: sinh vật sản xuất, sinh vật tiêu thụ, sinh vật phân giải. Vĩ độ càng thấp (gần xích đạo), độ đa dạng càng cao.",
   r"<b>Quan hệ hỗ trợ</b> (ít nhất một loài có lợi, không loài nào bị hại): <b>cộng sinh</b> (hai loài cùng có lợi, bắt buộc – nấm và tảo trong địa y, vi khuẩn Rhizobium trong nốt sần cây họ Đậu), <b>hợp tác</b> (cùng có lợi, không bắt buộc – chim sáo và trâu), <b>hội sinh</b> (một loài có lợi, loài kia không lợi không hại – cá ép bám cá mập, phong lan bám cây gỗ).",
   r"<b>Quan hệ đối kháng</b> (ít nhất một loài bị hại): <b>cạnh tranh</b> (tranh nguồn sống, cả hai bị hại – lúa và cỏ dại), <b>kí sinh</b> (giun sán kí sinh ở người, tơ hồng trên cây), <b>ức chế cảm nhiễm</b> (một loài tiết chất gây hại cho loài khác – tảo giáp nở hoa gây độc cho cá; cây tỏi tiết chất ức chế vi sinh vật), <b>sinh vật ăn sinh vật</b> (động vật ăn thực vật, vật ăn thịt – con mồi, cây nắp ấm bắt côn trùng).",
   r"<b>Khống chế sinh học</b>: số lượng cá thể của một loài bị khống chế ở mức nhất định do quan hệ với các loài khác (vật ăn thịt, kí sinh) → quần xã cân bằng. Ứng dụng: dùng thiên địch phòng trừ sâu hại (ong mắt đỏ diệt sâu đục thân lúa, mèo bắt chuột) thay thuốc hoá học.",
  ], S(420, 196, table(5, 6, [["Quan hệ", "Loài A", "Loài B", "Ví dụ"],
                               ["Cộng sinh", "+", "+", "nấm – tảo (địa y)"],
                               ["Hợp tác", "+", "+", "chim sáo – trâu"],
                               ["Hội sinh", "+", "0", "cá ép – cá mập"],
                               ["Cạnh tranh", "−", "−", "lúa – cỏ dại"],
                               ["Kí sinh", "+", "−", "giun sán – người"],
                               ["Ức chế cảm nhiễm", "0", "−", "tảo nở hoa – cá"],
                               ["Vật ăn thịt – con mồi", "+", "−", "hổ – nai"]], [150, 55, 55, 150], rh=21),
      T(210, 191, "(+) có lợi; (−) bị hại; (0) không lợi, không hại", "t sm g"),
      cap="Các mối quan hệ giữa các loài trong quần xã"),
  [(r"Xác định kiểu quan hệ giữa các loài", r"Xét lợi/hại cho từng loài: (+,+) bắt buộc → cộng sinh, không bắt buộc → hợp tác; (+,0) hội sinh; (−,−) cạnh tranh; (+,−) kí sinh hoặc ăn thịt (kí sinh sống bám trên/trong vật chủ, thường không giết ngay); (0,−) ức chế cảm nhiễm.",
    [(r"Xác định quan hệ: (1) vi khuẩn lam sống trong cây bèo hoa dâu; (2) cây tầm gửi sống trên cây khác; (3) dê và bò cùng ăn cỏ trên một đồng cỏ; (4) cây phong lan bám trên thân cây gỗ.", [
      r"(1) Vi khuẩn lam cố định nitrogen cho bèo, bèo cung cấp chất hữu cơ, nơi ở; hai bên cùng có lợi, gắn bó chặt → cộng sinh.",
      r"(2) Tầm gửi lấy nước, khoáng của cây chủ, cây chủ bị hại → kí sinh (nửa kí sinh).",
      r"(3) Dê và bò tranh nhau thức ăn → cạnh tranh.",
      r"(4) Phong lan có nơi bám, cây gỗ không bị ảnh hưởng → hội sinh.",
      r"Vậy (1) cộng sinh, (2) kí sinh, (3) cạnh tranh, (4) hội sinh."])]),
  ]),
 U(r"Diễn thế sinh thái", [
   r"<b>Diễn thế sinh thái</b> là quá trình biến đổi tuần tự của quần xã qua các giai đoạn, tương ứng với sự biến đổi của môi trường. <b>Diễn thế nguyên sinh</b>: khởi đầu từ môi trường <b>chưa có sinh vật</b> (đất trống sau núi lửa, đá trọc) → các sinh vật tiên phong (địa y, rêu) → cỏ → cây bụi → cây gỗ → hình thành <b>quần xã tương đối ổn định</b> (đỉnh cực).",
   r"<b>Diễn thế thứ sinh</b>: xảy ra ở môi trường <b>đã có một quần xã</b> nhưng bị huỷ diệt hoặc suy thoái (cháy rừng, chặt phá, bỏ hoang nương rẫy) → các quần xã thay thế nhau → có thể hình thành quần xã ổn định hoặc quần xã bị suy thoái tuỳ điều kiện. Ví dụ: rừng lim Hữu Lũng (Lạng Sơn) bị chặt phá → rừng thưa cây gỗ nhỏ → cây gỗ nhỏ, cây bụi → cây bụi, cỏ chiếm ưu thế.",
   r"<b>Nguyên nhân</b>: bên ngoài (thay đổi khí hậu, thiên tai, hoạt động con người) và bên trong (sự cạnh tranh gay gắt giữa các loài; hoạt động của chính quần xã làm biến đổi môi trường, ví dụ cây tiên phong làm đất giàu mùn, tạo điều kiện cho loài khác). Con người là nhân tố quan trọng có thể làm diễn thế theo hướng suy thoái hoặc phục hồi.",
   r"Xu hướng của diễn thế nguyên sinh: sinh khối và tổng sản lượng tăng, độ đa dạng tăng, lưới thức ăn phức tạp, kích thước và tuổi thọ các loài tăng, quần xã ổn định hơn. <b>Ý nghĩa</b>: chủ động điều khiển diễn thế, khai thác hợp lí tài nguyên, phục hồi rừng, khắc phục biến đổi bất lợi của môi trường.",
  ], S(420, 160, chain(6, 30, 92, 54, 12, [["Đá trọc,", "đất trống"], ["Địa y, rêu", "(tiên phong)"], ["Cỏ,", "cây bụi"], ["Rừng", "cây gỗ", "(đỉnh cực)"]]),
      T(210, 20, "Diễn thế nguyên sinh", "t sm b"),
      T(210, 110, "Độ đa dạng, sinh khối, độ phức tạp của lưới thức ăn tăng dần →", "t sm a"),
      T(210, 140, "Diễn thế thứ sinh: bắt đầu từ quần xã đã bị phá huỷ (rừng sau cháy, đất bỏ hoang)", "t sm"),
      cap="Các giai đoạn của diễn thế nguyên sinh"),
  [(r"Phân biệt diễn thế nguyên sinh và thứ sinh", r"Xét môi trường khởi đầu: chưa có sinh vật → nguyên sinh; đã có quần xã nhưng bị phá huỷ (còn đất, hạt, mầm) → thứ sinh.",
    [(r"Sau khi núi lửa phun, dung nham nguội tạo vùng đá mới; vài năm sau xuất hiện địa y, rêu rồi cỏ. Ở nơi khác, một khu rừng bị cháy, sau vài năm mọc lên cỏ, cây bụi. Đó là những loại diễn thế nào?", [
      r"Vùng đá dung nham mới chưa từng có sinh vật → diễn thế nguyên sinh.",
      r"Khu rừng cháy vẫn còn đất, hạt giống, mầm cây của quần xã cũ → diễn thế thứ sinh.",
      r"Vậy trường hợp 1 là diễn thế nguyên sinh, trường hợp 2 là diễn thế thứ sinh."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 13 ─────────────────────────────
CH(r"Chương 13. Hệ sinh thái và sinh quyển", [
  r"<b>Hệ sinh thái</b> = quần xã sinh vật + sinh cảnh; trong đó diễn ra <b>trao đổi vật chất</b> (theo chu trình) và <b>dòng năng lượng</b> (một chiều, hiệu suất truyền khoảng 10%).",
  r"Các nguyên tố tuần hoàn qua <b>chu trình sinh địa hoá</b> (carbon, nitrogen, nước…); toàn bộ các hệ sinh thái trên Trái Đất tạo nên <b>sinh quyển</b> với các <b>khu sinh học</b>.",
 ], [
 U(r"Hệ sinh thái. Chuỗi và lưới thức ăn", [
   r"<b>Hệ sinh thái</b> gồm quần xã sinh vật và môi trường vô sinh (<b>sinh cảnh</b>) của quần xã; là một hệ thống sinh học hoàn chỉnh, tương đối ổn định, có khả năng tự điều chỉnh. <b>Thành phần</b>: vô sinh (ánh sáng, nhiệt độ, nước, chất vô cơ, chất hữu cơ); hữu sinh gồm <b>sinh vật sản xuất</b> (thực vật, tảo, vi khuẩn quang hợp/hoá tổng hợp), <b>sinh vật tiêu thụ</b> (động vật), <b>sinh vật phân giải</b> (vi khuẩn, nấm, một số động vật đất).",
   r"<b>Các kiểu hệ sinh thái</b>: <b>tự nhiên</b> (trên cạn: rừng, sa mạc, thảo nguyên…; dưới nước: biển, sông, hồ, đầm lầy) và <b>nhân tạo</b> (đồng ruộng, ao nuôi, rừng trồng, thành phố). Hệ nhân tạo có độ đa dạng thấp, lưới thức ăn đơn giản, kém ổn định, cần con người bổ sung vật chất, năng lượng (phân bón, thức ăn) và chăm sóc.",
   r"<b>Chuỗi thức ăn</b>: dãy các loài có quan hệ dinh dưỡng, loài trước là thức ăn của loài sau. Hai loại: bắt đầu từ <b>sinh vật sản xuất</b> (cỏ → châu chấu → ếch → rắn) và bắt đầu từ <b>mùn bã hữu cơ</b> (mùn → giun đất → gà). <b>Lưới thức ăn</b>: tập hợp các chuỗi thức ăn có mắt xích chung; quần xã càng đa dạng thì lưới thức ăn càng phức tạp, hệ càng ổn định.",
   r"<b>Bậc dinh dưỡng</b>: tập hợp các loài có cùng mức năng lượng trong lưới thức ăn – bậc 1 (sinh vật sản xuất), bậc 2 (tiêu thụ bậc 1), bậc 3 (tiêu thụ bậc 2)… <b>Tháp sinh thái</b> gồm các hình chữ nhật xếp chồng biểu diễn các bậc: tháp <b>số lượng</b>, tháp <b>sinh khối</b>, tháp <b>năng lượng</b> (luôn có dạng chuẩn – đáy rộng, đỉnh hẹp).",
  ], S(420, 170, chain(6, 20, 70, 36, 14, ["Cỏ", ["Châu", "chấu"], "Ếch", "Rắn", ["Đại", "bàng"]]),
      T(41, 74, "sản xuất", "t sm"), T(125, 74, "tiêu thụ 1", "t sm"), T(209, 74, "tiêu thụ 2", "t sm"), T(293, 74, "tiêu thụ 3", "t sm"), T(377, 74, "tiêu thụ 4", "t sm"),
      T(41, 90, "(bậc 1)", "t sm g"), T(125, 90, "(bậc 2)", "t sm g"), T(209, 90, "(bậc 3)", "t sm g"), T(293, 90, "(bậc 4)", "t sm g"), T(377, 90, "(bậc 5)", "t sm g"),
      box(130, 122, 160, 34, ["Sinh vật phân giải", "(vi khuẩn, nấm)"], "s f2"),
      L(41, 100, 130, 132, "s d"), L(377, 100, 290, 132, "s d"), L(209, 100, 209, 122, "s d"),
      T(60, 140, "xác, chất thải", "t sm g"),
      cap="Một chuỗi thức ăn và các bậc dinh dưỡng"),
  [(r"Xác định chuỗi thức ăn, bậc dinh dưỡng", r"Sắp xếp “bị ăn → ăn”; sinh vật sản xuất là bậc 1; mỗi mắt xích sau tăng một bậc. Trong lưới thức ăn, một loài có thể ở nhiều bậc khác nhau.",
    [(r"Trong một hệ sinh thái có: lúa, sâu ăn lá lúa, chim sâu, chuột, rắn, đại bàng. Biết chuột ăn lúa; rắn ăn chuột và chim sâu; đại bàng ăn rắn. Viết các chuỗi thức ăn và cho biết rắn thuộc bậc dinh dưỡng nào.", [
      r"Chuỗi 1: lúa → sâu → chim sâu → rắn → đại bàng.",
      r"Chuỗi 2: lúa → chuột → rắn → đại bàng.",
      r"Trong chuỗi 1 rắn là tiêu thụ bậc 3 (bậc dinh dưỡng 4); trong chuỗi 2 rắn là tiêu thụ bậc 2 (bậc dinh dưỡng 3).",
      r"Vậy lưới thức ăn có 2 chuỗi; rắn vừa thuộc bậc dinh dưỡng cấp 3 vừa thuộc bậc dinh dưỡng cấp 4."])]),
  ]),
 U(r"Dòng năng lượng và hiệu suất sinh thái", [
   r"Nguồn năng lượng chủ yếu của hệ sinh thái là <b>ánh sáng Mặt Trời</b>; thực vật chỉ sử dụng khoảng 0,2 – 0,5% tổng lượng bức xạ để quang hợp, tạo <b>sản lượng sơ cấp</b>. Sản lượng sơ cấp tinh = sản lượng sơ cấp thô − phần hô hấp của thực vật.",
   r"<b>Dòng năng lượng</b> đi theo <b>một chiều</b>: Mặt Trời → sinh vật sản xuất → các bậc tiêu thụ → môi trường (dạng nhiệt), <b>không tuần hoàn</b>. Ở mỗi bậc, phần lớn năng lượng bị mất qua hô hấp (khoảng 70%), chất thải, phần rơi rụng, phần không sử dụng được; chỉ khoảng <b>10%</b> năng lượng được truyền lên bậc trên. Vì vậy chuỗi thức ăn thường không quá 4 – 6 mắt xích.",
   r"<b>Hiệu suất sinh thái</b> là tỉ lệ phần trăm năng lượng được chuyển hoá giữa hai bậc dinh dưỡng: $H = \dfrac{E_{n+1}}{E_n} \times 100\%$. Ví dụ nuôi gia súc ăn thực vật (chuỗi ngắn) hiệu quả hơn nuôi động vật ăn thịt.",
   r"Ứng dụng: rút ngắn chuỗi thức ăn để thu năng suất cao; nuôi ghép nhiều loài cá ở các tầng nước khác nhau, trồng xen canh để tận dụng năng lượng; ăn nhiều thực phẩm nguồn gốc thực vật giúp giảm áp lực lên tài nguyên.",
  ], S(420, 170, R(30, 130, 360, 30, "s f1"), T(210, 150, "Sinh vật sản xuất: 10 000 kcal", "t sm"),
      R(80, 98, 260, 30, "s f2"), T(210, 118, "Tiêu thụ bậc 1: 1 000 kcal", "t sm"),
      R(130, 66, 160, 30, "s f1"), T(210, 86, "Tiêu thụ 2: 100 kcal", "t sm"),
      R(170, 34, 80, 30, "s f2"), T(210, 54, "TT 3: 10", "t sm"),
      T(310, 54, "mỗi bậc chỉ", "t sm a", "start"), T(310, 70, "≈ 10% truyền lên", "t sm a", "start"),
      T(210, 22, "mất dần qua hô hấp (nhiệt), chất thải", "t sm g"),
      cap="Tháp năng lượng: năng lượng giảm dần qua các bậc dinh dưỡng"),
  [(r"Tính hiệu suất sinh thái", r"$H_{(n+1)/n} = \dfrac{E_{n+1}}{E_n} \times 100\%$; hiệu suất so với sinh vật sản xuất: $\dfrac{E_k}{E_1} \times 100\%$.",
    [(r"Trong một hệ sinh thái: sinh vật sản xuất tích luỹ 1 500 000 kcal; tiêu thụ bậc 1: 180 000 kcal; tiêu thụ bậc 2: 18 000 kcal; tiêu thụ bậc 3: 1 620 kcal. Tính hiệu suất sinh thái giữa các bậc liên tiếp.", [
      r"Bậc 2/bậc 1: $\dfrac{180\,000}{1\,500\,000} \times 100\% = 12\%$.",
      r"Bậc 3/bậc 2: $\dfrac{18\,000}{180\,000} \times 100\% = 10\%$.",
      r"Bậc 4/bậc 3: $\dfrac{1\,620}{18\,000} \times 100\% = 9\%$.",
      r"Vậy hiệu suất sinh thái lần lượt là 12%, 10% và 9%."])]),
  ]),
 U(r"Chu trình sinh địa hoá", [
   r"<b>Chu trình sinh địa hoá</b> là sự trao đổi liên tục các nguyên tố hoá học giữa môi trường và quần xã sinh vật: từ môi trường vào sinh vật, qua các bậc dinh dưỡng rồi trở lại môi trường. Gồm hai phần: phần tuần hoàn qua sinh vật và phần lắng đọng (trầm tích, nhiên liệu hoá thạch) tạm thời không tham gia chu trình.",
   r"<b>Chu trình carbon</b>: thực vật hấp thụ $\mathrm{CO_2}$ qua <b>quang hợp</b> tạo chất hữu cơ; carbon truyền qua chuỗi thức ăn; trở lại khí quyển qua <b>hô hấp</b> của sinh vật, <b>phân giải</b> xác và chất thải, <b>đốt nhiên liệu</b> hoá thạch; một phần lắng đọng thành than đá, dầu mỏ, đá vôi. Con người đốt nhiên liệu, phá rừng làm $\mathrm{CO_2}$ khí quyển tăng → tăng <b>hiệu ứng nhà kính</b>, Trái Đất nóng lên.",
   r"<b>Chu trình nitrogen</b>: thực vật hấp thụ nitrogen dạng $\mathrm{NH_4^+}$, $\mathrm{NO_3^-}$; $\mathrm{N_2}$ khí quyển được <b>cố định</b> nhờ vi khuẩn (Rhizobium cộng sinh nốt sần cây họ Đậu, vi khuẩn lam), sấm sét, công nghiệp phân bón; vi khuẩn phân giải và <b>nitrate hoá</b> chuyển chất hữu cơ thành $\mathrm{NO_3^-}$; vi khuẩn <b>phản nitrate hoá</b> trả $\mathrm{N_2}$ về khí quyển.",
   r"<b>Chu trình nước</b>: nước bốc hơi, ngưng tụ thành mưa, thấm vào đất, chảy ra sông, biển; thực vật hấp thụ và thoát hơi nước. Ứng dụng: trồng cây họ Đậu cải tạo đất, giảm phát thải khí nhà kính, trồng và bảo vệ rừng, sử dụng tiết kiệm nước.",
  ], S(420, 200, box(150, 8, 120, 32, ["CO₂ khí quyển"], "s f2"), box(10, 90, 100, 32, "Thực vật"), box(160, 150, 100, 32, "Động vật"),
      box(300, 100, 110, 34, ["Sinh vật", "phân giải"]), box(300, 8, 110, 32, ["Nhiên liệu", "hoá thạch"]),
      Ar(150, 30, 70, 88), T(58, 58, "quang hợp", "t sm a"),
      Ar(110, 115, 172, 148), T(115, 152, "thức ăn", "t sm"),
      Ar(210, 148, 210, 42), T(216, 100, "hô hấp", "t sm a", "start"),
      Ar(262, 160, 302, 132), T(330, 160, "xác, chất thải", "t sm"),
      Ar(330, 98, 255, 42), Ar(300, 24, 272, 24), T(286, 56, "đốt", "t sm a"),
      cap="Sơ đồ đơn giản chu trình carbon"),
  [(r"Giải thích vai trò của sinh vật và con người trong chu trình", r"Xác định quá trình làm <b>giảm</b> (quang hợp, lắng đọng) và <b>tăng</b> (hô hấp, phân giải, đốt nhiên liệu) lượng chất trong môi trường vô sinh.",
    [(r"Vì sao phá rừng và đốt nhiên liệu hoá thạch làm tăng nồng độ $\mathrm{CO_2}$ trong khí quyển? Nêu hai giải pháp.", [
      r"Rừng là nơi hấp thụ $\mathrm{CO_2}$ lớn qua quang hợp; phá rừng làm giảm lượng $\mathrm{CO_2}$ được lấy đi, đốt rừng còn giải phóng carbon trong sinh khối.",
      r"Nhiên liệu hoá thạch là carbon lắng đọng hàng triệu năm; đốt chúng đưa nhanh lượng lớn $\mathrm{CO_2}$ trở lại khí quyển.",
      r"Giải pháp: trồng và bảo vệ rừng; chuyển sang năng lượng tái tạo (Mặt Trời, gió), tiết kiệm năng lượng.",
      r"Vậy hai hoạt động trên làm mất cân bằng chu trình carbon theo hướng tăng $\mathrm{CO_2}$; cần trồng rừng và giảm dùng nhiên liệu hoá thạch."])]),
  ]),
 U(r"Sinh quyển và các khu sinh học", [
   r"<b>Sinh quyển</b> là toàn bộ sinh vật sống trên Trái Đất cùng các nhân tố môi trường của chúng; gồm nhiều hệ sinh thái lớn, có bề dày khoảng 20 km (từ đáy đại dương đến lớp không khí thấp). Sinh quyển chia thành các <b>khu sinh học</b> (biome) đặc trưng bởi khí hậu, thảm thực vật và động vật.",
   r"<b>Khu sinh học trên cạn</b> (từ cực về xích đạo): <b>đồng rêu</b> (đất đóng băng, rêu, địa y, cây bụi thấp), <b>rừng lá kim phương Bắc</b> (taiga, mùa đông dài, thông, tùng), <b>rừng ôn đới lá rộng</b> (bốn mùa rõ rệt, cây rụng lá mùa đông), <b>thảo nguyên</b>, <b>sa mạc</b> (rất khô, xương rồng, bò sát), <b>rừng mưa nhiệt đới</b> (nóng ẩm quanh năm, nhiều tầng, đa dạng sinh học cao nhất).",
   r"<b>Khu sinh học dưới nước</b>: <b>nước ngọt</b> (nước đứng: ao, hồ, đầm; nước chảy: sông, suối) và <b>nước mặn</b> (vùng ven bờ, vùng khơi; rạn san hô và rừng ngập mặn có năng suất sinh học cao). Ở biển, sinh vật phân bố theo chiều thẳng đứng và chiều ngang, tập trung ở vùng thềm lục địa.",
   r"Việt Nam có nhiều hệ sinh thái: rừng mưa nhiệt đới, rừng ngập mặn (Cần Giờ, Cà Mau), rạn san hô, đầm phá, núi đá vôi… Hiểu đặc điểm từng khu sinh học giúp khai thác hợp lí và bảo vệ chúng.",
  ], S(420, 180, table(10, 8, [["Khu sinh học", "Đặc điểm chính"],
                                ["Đồng rêu", "lạnh, đất đóng băng; rêu, địa y"],
                                ["Rừng lá kim", "mùa đông dài, tuyết; thông, tùng"],
                                ["Rừng ôn đới lá rộng", "4 mùa rõ; rụng lá mùa đông"],
                                ["Thảo nguyên", "mưa ít; cỏ chiếm ưu thế"],
                                ["Sa mạc", "rất khô; xương rồng, bò sát"],
                                ["Rừng mưa nhiệt đới", "nóng ẩm; đa dạng nhất"]], [150, 250], rh=24),
      cap="Các khu sinh học trên cạn chính (từ cực về xích đạo)"),
  [(r"Nhận biết khu sinh học qua đặc điểm", r"Dựa vào nhiệt độ, lượng mưa và thực vật ưu thế để xác định khu sinh học; liên hệ với vĩ độ.",
    [(r"Một khu vực có mùa đông dài, tuyết phủ, thực vật chủ yếu là thông, vân sam; động vật có nai sừng tấm, gấu nâu, chó sói. Đây là khu sinh học nào? Nó nằm ở đâu?", [
      r"Mùa đông dài, lạnh, cây lá kim chiếm ưu thế → rừng lá kim phương Bắc (taiga).",
      r"Phân bố ở vùng cận cực Bắc bán cầu (Bắc Âu, Siberia, Canada), giữa đồng rêu và rừng ôn đới.",
      r"Vậy đó là khu sinh học rừng lá kim phương Bắc."])]),
  ]),
 ]),
# ───────────────────────────── CHƯƠNG 14 ─────────────────────────────
CH(r"Chương 14. Sinh thái học phục hồi, bảo tồn và phát triển bền vững", [
  r"<b>Sinh thái học phục hồi</b> đưa hệ sinh thái bị suy thoái trở về gần trạng thái tự nhiên; <b>bảo tồn</b> đa dạng sinh học ở cấp gene, loài, hệ sinh thái bằng bảo tồn tại chỗ và chuyển chỗ.",
  r"<b>Phát triển bền vững</b> đáp ứng nhu cầu hiện tại mà không làm tổn hại khả năng đáp ứng của thế hệ tương lai, hài hoà kinh tế – xã hội – môi trường.",
 ], [
 U(r"Sinh thái học phục hồi và bảo tồn đa dạng sinh học", [
   r"<b>Đa dạng sinh học</b> gồm ba cấp: đa dạng <b>di truyền</b> (gene), đa dạng <b>loài</b>, đa dạng <b>hệ sinh thái</b>. Nguyên nhân suy giảm: mất và chia cắt môi trường sống (phá rừng, đô thị hoá), khai thác quá mức (săn bắt, buôn bán động vật hoang dã), <b>loài ngoại lai xâm hại</b> (ốc bươu vàng, cây mai dương, bèo tây), ô nhiễm môi trường, biến đổi khí hậu.",
   r"<b>Sinh thái học phục hồi</b> nghiên cứu và áp dụng các biện pháp phục hồi hệ sinh thái bị suy thoái: loại bỏ nguyên nhân gây suy thoái; <b>cải tạo sinh học</b> (dùng vi sinh vật, thực vật để phân huỷ, hấp thụ chất ô nhiễm – ví dụ cỏ vetiver, bèo tây hấp thụ kim loại nặng, vi khuẩn phân huỷ dầu loang); <b>bổ sung sinh học</b> (đưa thêm loài bản địa, sinh vật có ích vào hệ); trồng lại rừng, phục hồi rừng ngập mặn, cải tạo đất bạc màu.",
   r"<b>Bảo tồn tại chỗ</b> (in situ): bảo vệ sinh vật trong môi trường sống tự nhiên – vườn quốc gia, khu bảo tồn thiên nhiên, khu dự trữ sinh quyển (Việt Nam: Vườn quốc gia Cúc Phương thành lập năm 1962 là vườn quốc gia đầu tiên). <b>Bảo tồn chuyển chỗ</b> (ex situ): đưa sinh vật ra khỏi nơi sống tự nhiên để bảo vệ, nhân giống – vườn thú, vườn thực vật, trung tâm cứu hộ, <b>ngân hàng gene</b> (hạt giống, tinh trùng, phôi).",
   r"Công cụ hỗ trợ: <b>Sách Đỏ</b> liệt kê các loài bị đe doạ; luật pháp (Luật Đa dạng sinh học, công ước CITES); giáo dục cộng đồng; phát triển du lịch sinh thái bền vững; mỗi học sinh có thể tham gia: không mua bán, sử dụng sản phẩm từ động vật hoang dã, không thả loài ngoại lai ra tự nhiên.",
  ], S(420, 170, box(130, 8, 160, 30, "Bảo tồn đa dạng sinh học", "s f2"), L(210, 38, 210, 50, "s"), L(100, 50, 320, 50, "s"),
      Ar(100, 50, 100, 62), Ar(320, 50, 320, 62),
      box(20, 64, 160, 30, "Tại chỗ (in situ)"), box(240, 64, 160, 30, "Chuyển chỗ (ex situ)"),
      T(20, 114, "• vườn quốc gia", "t sm", "start"), T(20, 130, "• khu bảo tồn thiên nhiên", "t sm", "start"),
      T(20, 146, "• khu dự trữ sinh quyển", "t sm", "start"),
      T(240, 114, "• vườn thú, vườn thực vật", "t sm", "start"), T(240, 130, "• trung tâm cứu hộ", "t sm", "start"),
      T(240, 146, "• ngân hàng gene, hạt giống", "t sm", "start"),
      cap="Hai hình thức bảo tồn đa dạng sinh học"),
  [(r"Đề xuất biện pháp bảo tồn, phục hồi", r"Xác định nguyên nhân suy thoái → loại bỏ nguyên nhân; chọn hình thức bảo tồn (tại chỗ khi sinh cảnh còn tốt; chuyển chỗ khi quần thể quá nhỏ, sinh cảnh bị phá huỷ); kết hợp cải tạo và bổ sung sinh học.",
    [(r"Một loài linh trưởng quý chỉ còn khoảng 100 cá thể sống rải rác trong các mảnh rừng bị chia cắt. Đề xuất biện pháp bảo tồn.", [
      r"Bảo tồn tại chỗ: thành lập khu bảo tồn, nghiêm cấm săn bắt, chặt phá; trồng hành lang xanh nối các mảnh rừng để các nhóm giao lưu (tránh giao phối cận huyết, phiêu bạt di truyền).",
      r"Bảo tồn chuyển chỗ: cứu hộ, nhân nuôi một số cá thể ở trung tâm để tăng số lượng rồi tái thả.",
      r"Giáo dục, tạo sinh kế thay thế cho người dân địa phương để giảm áp lực lên rừng.",
      r"Vậy cần kết hợp bảo tồn tại chỗ, phục hồi sinh cảnh, bảo tồn chuyển chỗ và giáo dục cộng đồng."]),
     (r"Một hồ nước bị ô nhiễm kim loại nặng từ nước thải. Nêu biện pháp sinh thái học phục hồi phù hợp.", [
      r"Ngăn nguồn thải: xử lí nước thải trước khi xả.",
      r"Cải tạo sinh học: trồng các loài thực vật thuỷ sinh có khả năng hấp thụ kim loại nặng (bèo tây, sậy) rồi thu hoạch xử lí riêng.",
      r"Bổ sung sinh học: thả lại các loài cá, động vật đáy bản địa khi chất lượng nước đã cải thiện.",
      r"Vậy cần ngăn nguồn thải, cải tạo sinh học bằng thực vật hấp thụ và bổ sung sinh học để phục hồi hồ."])]),
  ]),
 U(r"Phát triển bền vững", [
   r"<b>Phát triển bền vững</b> là sự phát triển đáp ứng được nhu cầu của thế hệ hiện tại mà không làm tổn hại đến khả năng đáp ứng nhu cầu của các thế hệ tương lai; dựa trên sự kết hợp hài hoà ba trụ cột: <b>tăng trưởng kinh tế</b>, <b>công bằng xã hội</b> và <b>bảo vệ môi trường</b>. Liên Hợp Quốc đưa ra 17 Mục tiêu Phát triển bền vững (2015).",
   r"<b>Tài nguyên thiên nhiên</b>: <b>tài nguyên vĩnh cửu</b> (năng lượng Mặt Trời, gió, thuỷ triều), <b>tài nguyên tái sinh</b> (đất, nước, sinh vật – có thể phục hồi nếu khai thác hợp lí), <b>tài nguyên không tái sinh</b> (khoáng sản, nhiên liệu hoá thạch – cạn kiệt dần). Cần sử dụng tiết kiệm, hiệu quả; ưu tiên năng lượng tái tạo.",
   r"<b>Các vấn đề môi trường</b>: biến đổi khí hậu, ô nhiễm (không khí, nước, đất, rác thải nhựa), suy giảm đa dạng sinh học, cạn kiệt tài nguyên, bùng nổ dân số. <b>Giải pháp</b>: kiểm soát dân số; nông nghiệp bền vững (canh tác hữu cơ, quản lí dịch hại tổng hợp); kinh tế tuần hoàn (giảm thiểu – tái sử dụng – tái chế); bảo vệ rừng, biển; giảm phát thải khí nhà kính; hoàn thiện luật pháp; giáo dục môi trường.",
   r"Vai trò của sinh học: tạo giống chống chịu biến đổi khí hậu, công nghệ xử lí chất thải bằng vi sinh vật, nhiên liệu sinh học, bảo tồn nguồn gene. Mỗi cá nhân góp phần bằng lối sống xanh: tiết kiệm điện nước, phân loại rác, hạn chế đồ nhựa dùng một lần, đi phương tiện công cộng, trồng cây.",
  ], S(420, 210, C(170, 80, 62, "s a"), C(250, 80, 62, "s"), C(210, 145, 62, "s d"),
      T(140, 60, "Kinh tế", "t b"), T(282, 60, "Xã hội", "t b"), T(210, 182, "Môi trường", "t b"),
      T(210, 104, "bền vững", "t sm a"),
      cap="Ba trụ cột của phát triển bền vững"),
  [(r"Phân loại tài nguyên và đề xuất cách sử dụng bền vững", r"Hỏi: tài nguyên có vô hạn không (vĩnh cửu)? Có tự phục hồi không (tái sinh)? Hay cạn kiệt (không tái sinh)? Từ đó chọn cách sử dụng: khai thác không vượt tốc độ phục hồi, tiết kiệm, thay thế.",
    [(r"Phân loại các tài nguyên: than đá, rừng, năng lượng gió, đất nông nghiệp, dầu mỏ, cá biển. Với tài nguyên tái sinh, nêu nguyên tắc khai thác bền vững.", [
      r"Vĩnh cửu: năng lượng gió.",
      r"Tái sinh: rừng, đất nông nghiệp, cá biển.",
      r"Không tái sinh: than đá, dầu mỏ.",
      r"Với tài nguyên tái sinh: lượng khai thác không vượt quá khả năng phục hồi (ví dụ đánh bắt cá đúng mùa, đúng kích cỡ; trồng lại rừng sau khai thác; luân canh, bón phân hữu cơ cho đất).",
      r"Vậy gió là vĩnh cửu; rừng, đất, cá là tái sinh; than, dầu là không tái sinh; tài nguyên tái sinh phải khai thác trong giới hạn phục hồi."])]),
  ]),
 ]),

]

G = {"12": G12}
