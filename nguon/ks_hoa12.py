# Sổ tay Hoá học 12 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Hoá học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def box(x, y, w, h, lines, c="s f1"):
    """Hộp bo góc có 1–nhiều dòng chữ nhỏ ở giữa."""
    out = R(x, y, w, h, c, 7)
    if isinstance(lines, str): lines = [lines]
    y0 = y + h / 2 + 4 - 7 * (len(lines) - 1)
    for i, s in enumerate(lines): out += T(x + w / 2, y0 + 14 * i, s, "t sm")
    return out

def chain(x, y, w, h, gap, items, c="s f1"):
    out = ""
    for i, it in enumerate(items):
        xi = x + i * (w + gap); out += box(xi, y, w, h, it, c)
        if i < len(items) - 1: out += Ar(xi + w + 1, y + h / 2, xi + w + gap - 1, y + h / 2)
    return out

def axes(ox, oy, w, h, lx, ly):
    return (Ar(ox, oy, ox + w, oy, "s") + Ar(ox, oy, ox, oy - h, "s")
            + T(ox + w, oy + 16, lx, "t sm", "end") + T(ox + 6, oy - h + 4, ly, "t sm", "start"))

def hexv(cx, cy, r, k):
    """Đỉnh thứ k (0 = đỉnh trên, theo chiều kim đồng hồ) của lục giác đều."""
    a = math.radians(-90 + 60 * k)
    return (cx + r * math.cos(a), cy + r * math.sin(a))

def ring(cx, cy, r=16, c="s f1"):
    """Vòng lục giác (tượng trưng một gốc monosaccharide)."""
    return P([hexv(cx, cy, r, k) for k in range(6)], c)

def curve(pts, c="s"):
    return P(pts, c, False)

G12 = []
G = {"12": G12}
# ───────────────────────────── CHƯƠNG 1 ─────────────────────────────
G12 += [
CH(r"Chương 1. Ester – Lipid", [
  r"Ester đơn chức $\mathrm{RCOOR'}$ (R' ≠ H); ester no, đơn chức, mạch hở: $\mathrm{C_nH_{2n}O_2}$ ($n \ge 2$). Tên = tên gốc R' + tên gốc acid (đuôi <b>ate</b>).",
  r"Thuỷ phân trong acid là phản ứng <b>thuận nghịch</b>; thuỷ phân trong kiềm (xà phòng hoá) là phản ứng <b>một chiều</b>.",
  r"Chất béo là <b>triester</b> của glycerol với acid béo; chất béo lỏng (dầu) chứa nhiều gốc acid béo không no, có thể hydrogen hoá thành chất béo rắn.",
  r"Xà phòng là muối sodium/potassium của acid béo; chất giặt rửa tổng hợp (như sodium alkylbenzenesulfonate) không bị kết tủa trong nước cứng.",
 ], [
 U(r"Bài 1. Ester – Lipid", [
   r"<b>Khái niệm ester</b>: khi thay nhóm –OH ở nhóm carboxyl của carboxylic acid bằng nhóm –OR' thì được ester. Ester đơn chức: $\mathrm{RCOOR'}$ (R là H hoặc gốc hydrocarbon, R' là gốc hydrocarbon). Ester no, đơn chức, mạch hở có công thức chung $\mathrm{C_nH_{2n}O_2}$ ($n \ge 2$). <b>Tên gọi</b>: tên gốc R' + tên gốc acid (đổi đuôi <i>ic acid</i> thành <i>ate</i>): $\mathrm{HCOOCH_3}$ methyl formate, $\mathrm{CH_3COOC_2H_5}$ ethyl acetate, $\mathrm{CH_2{=}CHCOOCH_3}$ methyl acrylate, $\mathrm{CH_3COOCH_2CH_2CH(CH_3)_2}$ isoamyl acetate (mùi chuối chín).",
   r"<b>Tính chất vật lí</b>: giữa các phân tử ester <b>không có liên kết hydrogen</b> nên nhiệt độ sôi thấp hơn alcohol và carboxylic acid có cùng số nguyên tử C (hoặc phân tử khối tương đương); ester thường nhẹ hơn nước, ít tan trong nước, nhiều ester có mùi thơm hoa quả (ethyl butyrate mùi dứa, benzyl acetate mùi hoa nhài).",
   r"<b>Phản ứng thuỷ phân</b>: trong môi trường acid là phản ứng thuận nghịch: $\mathrm{CH_3COOC_2H_5 + H_2O \xrightleftharpoons{H^+, t^\circ} CH_3COOH + C_2H_5OH}$. Trong môi trường kiềm là phản ứng một chiều, gọi là <b>phản ứng xà phòng hoá</b>: $\mathrm{CH_3COOC_2H_5 + NaOH \xrightarrow{t^\circ} CH_3COONa + C_2H_5OH}$. Lưu ý: ester của phenol (như $\mathrm{CH_3COOC_6H_5}$) tác dụng với NaOH theo tỉ lệ 1 : 2, tạo hai muối và nước. <b>Điều chế</b>: ester hoá carboxylic acid với alcohol (xúc tác $\mathrm{H_2SO_4}$ đặc, đun nóng).",
   r"<b>Lipid</b> là những hợp chất hữu cơ có trong tế bào sống, không tan trong nước, tan trong dung môi hữu cơ không phân cực; gồm chất béo, sáp, steroid, phospholipid… <b>Chất béo</b> là triester của glycerol với acid béo (acid đơn chức, mạch không phân nhánh, số C chẵn, thường 12–24 C), gọi là triglyceride. Acid béo thường gặp: palmitic $\mathrm{C_{15}H_{31}COOH}$, stearic $\mathrm{C_{17}H_{35}COOH}$ (no); oleic $\mathrm{C_{17}H_{33}COOH}$ (1 nối đôi), linoleic $\mathrm{C_{17}H_{31}COOH}$ (2 nối đôi). Ví dụ tristearin $\mathrm{(C_{17}H_{35}COO)_3C_3H_5}$ (M = 890), triolein $\mathrm{(C_{17}H_{33}COO)_3C_3H_5}$ (M = 884).",
   r"<b>Tính chất của chất béo</b>: mỡ động vật chứa chủ yếu gốc acid béo no → thể rắn; dầu thực vật chứa chủ yếu gốc acid béo không no → thể lỏng. Chất béo bị thuỷ phân: $\mathrm{(C_{17}H_{35}COO)_3C_3H_5 + 3NaOH \xrightarrow{t^\circ} 3C_{17}H_{35}COONa + C_3H_5(OH)_3}$. <b>Hydrogen hoá</b> dầu: $\mathrm{(C_{17}H_{33}COO)_3C_3H_5 + 3H_2 \xrightarrow{Ni, t^\circ} (C_{17}H_{35}COO)_3C_3H_5}$ (sản xuất bơ thực vật). Liên kết đôi trong gốc acid béo không no dễ bị oxi hoá bởi oxygen không khí → dầu mỡ bị <b>ôi</b>. Acid béo omega-3, omega-6 cần thiết cho cơ thể.",
  ], S(430, 175,
      box(10, 10, 130, 42, ["R–COO–R'", "ester đơn chức"], "s f2"),
      box(160, 10, 120, 42, ["+ H₂O (H⁺, t°)", "thuận nghịch"]),
      box(300, 10, 120, 42, ["+ NaOH (t°)", "một chiều"]),
      T(220, 74, "RCOOH + R'OH", "t sm b"), T(360, 74, "RCOONa + R'OH", "t sm b"),
      L(220, 52, 220, 62, "s a"), L(360, 52, 360, 62, "s a"),
      R(10, 92, 410, 72, "s thin", 7),
      T(215, 110, "Chất béo = triester của glycerol với acid béo", "t sm b"),
      T(110, 132, "C₁₇H₃₅COO–CH₂", "t sm", "start"), T(110, 146, "C₁₇H₃₅COO–CH", "t sm", "start"),
      T(110, 160, "C₁₇H₃₅COO–CH₂", "t sm", "start"),
      T(250, 140, "tristearin (rắn, no)", "t sm a", "start"),
      cap="Thuỷ phân ester trong acid và trong kiềm; cấu tạo của chất béo"),
  [(r"Thuỷ phân (xà phòng hoá) ester đơn chức", r"Ester đơn chức (không phải ester của phenol): $n_{ester} = n_{\mathrm{NaOH}} = n_{\text{muối}} = n_{\text{alcohol}}$. Bảo toàn khối lượng: $m_{ester} + m_{\mathrm{NaOH}} = m_{\text{muối}} + m_{\text{alcohol}}$.",
    [(r"Xà phòng hoá hoàn toàn 8,8 g ethyl acetate bằng 150 mL dung dịch NaOH 1 M rồi cô cạn dung dịch. Tính khối lượng chất rắn khan thu được.", [
      r"$n_{\mathrm{CH_3COOC_2H_5}} = \dfrac{8{,}8}{88} = 0{,}1$ mol; $n_{\mathrm{NaOH}} = 0{,}15$ mol → NaOH dư 0,05 mol.",
      r"$\mathrm{CH_3COOC_2H_5 + NaOH \rightarrow CH_3COONa + C_2H_5OH}$ → $n_{\mathrm{CH_3COONa}} = 0{,}1$ mol.",
      r"Chất rắn gồm 0,1 mol $\mathrm{CH_3COONa}$ (8,2 g) và 0,05 mol NaOH dư (2 g).",
      r"Vậy khối lượng chất rắn khan là 10,2 g."]),
     (r"Thuỷ phân hoàn toàn 7,4 g ester X no, đơn chức, mạch hở cần vừa đủ 100 mL dung dịch NaOH 1 M, thu được 6,8 g muối. Xác định công thức cấu tạo của X.", [
      r"$n_X = n_{\mathrm{NaOH}} = 0{,}1$ mol → $M_X = 74$ → $\mathrm{C_3H_6O_2}$.",
      r"$M_{\text{muối}} = \dfrac{6{,}8}{0{,}1} = 68$ → muối là HCOONa.",
      r"Vậy X là $\mathrm{HCOOC_2H_5}$ (ethyl formate)."])]),
   (r"Bài toán về chất béo", r"Chất béo + 3NaOH → 3 muối + 1 glycerol: $n_{\mathrm{NaOH}} = 3n_{\text{chất béo}} = 3n_{\text{glycerol}}$. Hydrogen hoá: số mol $\mathrm{H_2}$ = số liên kết C=C trong gốc acid × $n_{\text{chất béo}}$.",
    [(r"Xà phòng hoá hoàn toàn 17,8 kg tristearin bằng NaOH vừa đủ. Tính khối lượng glycerol và khối lượng sodium stearate thu được.", [
      r"$n_{\text{tristearin}} = \dfrac{17{,}8}{890} = 0{,}02$ kmol.",
      r"$\mathrm{(C_{17}H_{35}COO)_3C_3H_5 + 3NaOH \rightarrow 3C_{17}H_{35}COONa + C_3H_5(OH)_3}$.",
      r"$m_{\text{glycerol}} = 0{,}02 \cdot 92 = 1{,}84$ kg; $m_{\mathrm{C_{17}H_{35}COONa}} = 0{,}06 \cdot 306 = 18{,}36$ kg.",
      r"Vậy thu được 1,84 kg glycerol và 18,36 kg sodium stearate."])]),
  ]),
 U(r"Bài 2. Xà phòng và chất giặt rửa", [
   r"<b>Xà phòng</b> là hỗn hợp muối sodium hoặc potassium của acid béo (như $\mathrm{C_{17}H_{35}COONa}$, $\mathrm{C_{15}H_{31}COONa}$) cùng một số chất phụ gia (chất tạo mùi, chất màu, chất diệt khuẩn…). <b>Chất giặt rửa tổng hợp</b> là những chất không phải muối của acid béo nhưng có tính năng giặt rửa tương tự, ví dụ sodium dodecylbenzenesulfonate $\mathrm{CH_3(CH_2)_{11}C_6H_4SO_3Na}$, sodium lauryl sulfate $\mathrm{CH_3(CH_2)_{11}OSO_3Na}$.",
   r"<b>Cấu tạo và cơ chế giặt rửa</b>: phân tử chất giặt rửa gồm <b>đầu ưa nước</b> (nhóm –COO⁻Na⁺, –SO₃⁻Na⁺) và <b>đuôi kị nước, ưa dầu mỡ</b> (gốc hydrocarbon dài). Đuôi kị nước thâm nhập vào vết bẩn dầu mỡ, đầu ưa nước hướng ra nước; vết bẩn bị chia nhỏ thành các hạt (micelle) phân tán vào nước và bị rửa trôi. Xà phòng và chất giặt rửa làm giảm sức căng bề mặt của nước.",
   r"<b>Ưu, nhược điểm</b>: xà phòng dễ bị vi sinh vật phân huỷ, ít gây ô nhiễm nhưng <b>kém tác dụng trong nước cứng</b> vì tạo kết tủa: $\mathrm{2C_{17}H_{35}COONa + Ca^{2+} \rightarrow (C_{17}H_{35}COO)_2Ca\downarrow + 2Na^+}$; xà phòng cũng giảm tác dụng trong môi trường acid. Chất giặt rửa tổng hợp dùng được trong nước cứng (muối calcium của chúng tan được) nhưng một số loại khó phân huỷ sinh học, gây ô nhiễm nguồn nước.",
   r"<b>Điều chế</b>: xà phòng được sản xuất bằng cách đun chất béo với dung dịch NaOH hoặc KOH (phản ứng xà phòng hoá), sau đó thêm muối ăn để tách xà phòng nổi lên (sản phẩm phụ glycerol). Chất giặt rửa tổng hợp được sản xuất từ sản phẩm của dầu mỏ: alkylbenzene → alkylbenzenesulfonic acid → trung hoà bằng NaOH. <b>Sử dụng hợp lí</b>: dùng đúng liều lượng, ưu tiên sản phẩm dễ phân huỷ sinh học, có nguồn gốc thiên nhiên (bồ kết, bồ hòn chứa saponin).",
  ], S(430, 196,
      C(110, 92, 42, "s f2"), T(110, 96, "dầu mỡ", "t sm b"),
      *[L(110 + 42 * math.cos(math.radians(a)), 92 + 42 * math.sin(math.radians(a)), 110 + 66 * math.cos(math.radians(a)), 92 + 66 * math.sin(math.radians(a)), "s") for a in range(0, 360, 30)],
      *[C(110 + 72 * math.cos(math.radians(a)), 92 + 72 * math.sin(math.radians(a)), 6, "s f1") for a in range(0, 360, 30)],
      T(110, 190, "micelle trong nước", "t sm g"),
      L(230, 62, 326, 62, "s"), C(334, 62, 8, "s f1"),
      T(275, 52, "đuôi kị nước", "t sm"), T(346, 58, "đầu ưa nước", "t sm", "start"),
      T(268, 80, "(gốc hydrocarbon dài)", "t sm g"), T(346, 74, "–COO⁻ Na⁺", "t sm g", "start"),
      box(240, 112, 180, 46, ["Xà phòng: kết tủa trong nước cứng", "Chất giặt rửa tổng hợp: không"], "s thin"),
      cap="Phân tử chất giặt rửa và sự tạo micelle bao lấy vết dầu mỡ"),
  [(r"Tính khối lượng xà phòng sản xuất từ chất béo", r"$n_{\text{muối}} = 3n_{\text{chất béo}}$; xà phòng chứa a% muối thì $m_{\text{xà phòng}} = \dfrac{m_{\text{muối}}}{a\%}$; nhân thêm hiệu suất H nếu có.",
    [(r"Đun 89 kg chất béo tristearin với lượng NaOH vừa đủ (hiệu suất 80%). Tính khối lượng xà phòng thu được, biết sodium stearate chiếm 72% khối lượng xà phòng.", [
      r"$n_{\text{tristearin}} = \dfrac{89}{890} = 0{,}1$ kmol → $n_{\mathrm{C_{17}H_{35}COONa}} = 0{,}3$ kmol (lí thuyết).",
      r"$m_{\text{muối}} = 0{,}3 \cdot 306 \cdot 80\% = 73{,}44$ kg.",
      r"$m_{\text{xà phòng}} = \dfrac{73{,}44}{0{,}72} = 102$ kg.",
      r"Vậy thu được 102 kg xà phòng."])]),
   (r"Giải thích hiện tượng thực tế về giặt rửa", r"Dựa vào cấu tạo (đầu ưa nước – đuôi kị nước) và phản ứng của anion acid béo với $\mathrm{Ca^{2+}, Mg^{2+}}$ hoặc $\mathrm{H^+}$.",
    [(r"Vì sao giặt quần áo bằng xà phòng trong nước giếng khoan nhiều $\mathrm{Ca^{2+}}$ thấy có váng và quần áo chóng cũ, còn bột giặt tổng hợp thì không?", [
      r"Anion stearate kết hợp $\mathrm{Ca^{2+}}$: $\mathrm{2C_{17}H_{35}COO^- + Ca^{2+} \rightarrow (C_{17}H_{35}COO)_2Ca\downarrow}$ tạo váng, bám vào sợi vải.",
      r"Xà phòng bị tiêu hao nên khả năng giặt rửa giảm; muối calcium của alkylbenzenesulfonate tan được nên không tạo váng.",
      r"Vậy trong nước cứng nên dùng chất giặt rửa tổng hợp (hoặc làm mềm nước trước khi dùng xà phòng)."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 2 ─────────────────────────────
G12 += [
CH(r"Chương 2. Carbohydrate", [
  r"Carbohydrate có công thức chung $\mathrm{C_n(H_2O)_m}$: monosaccharide (glucose, fructose $\mathrm{C_6H_{12}O_6}$), disaccharide (saccharose, maltose $\mathrm{C_{12}H_{22}O_{11}}$), polysaccharide (tinh bột, cellulose $\mathrm{(C_6H_{10}O_5)_n}$).",
  r"Glucose có nhóm –CHO và 5 nhóm –OH: hoà tan $\mathrm{Cu(OH)_2}$ tạo dung dịch xanh lam; tráng bạc; làm mất màu nước bromine; lên men tạo ethanol.",
  r"Saccharose không có tính khử; maltose có tính khử. Thuỷ phân saccharose → glucose + fructose; maltose → 2 glucose.",
  r"Tinh bột (amylose, amylopectin) tạo màu xanh tím với iodine; cellulose mạch thẳng, mỗi mắt xích có 3 nhóm –OH, tạo cellulose trinitrate, tơ acetate, tơ visco.",
 ], [
 U(r"Bài 4. Giới thiệu về carbohydrate. Glucose và fructose", [
   r"<b>Carbohydrate</b> là hợp chất hữu cơ tạp chức, thường có công thức chung $\mathrm{C_n(H_2O)_m}$. Phân loại: <b>monosaccharide</b> (không bị thuỷ phân) như glucose, fructose; <b>disaccharide</b> (thuỷ phân tạo 2 phân tử monosaccharide) như saccharose, maltose; <b>polysaccharide</b> (thuỷ phân tạo nhiều phân tử monosaccharide) như tinh bột, cellulose.",
   r"<b>Cấu tạo</b>: glucose $\mathrm{C_6H_{12}O_6}$ dạng mạch hở $\mathrm{CH_2OH[CHOH]_4CHO}$ (polyhydroxy aldehyde: 5 nhóm –OH và 1 nhóm –CHO); trong dung dịch chủ yếu tồn tại ở <b>hai dạng mạch vòng 6 cạnh</b> α và β (khác nhau ở vị trí –OH hemiacetal ở C1). Fructose dạng mạch hở $\mathrm{CH_2OH[CHOH]_3COCH_2OH}$ (polyhydroxy ketone), dạng vòng 5 cạnh. Glucose có nhiều trong quả nho chín, trong máu người (khoảng 0,1%); fructose có nhiều trong mật ong (khoảng 40%), ngọt hơn glucose.",
   r"<b>Tính chất của polyalcohol</b>: dung dịch glucose, fructose hoà tan $\mathrm{Cu(OH)_2}$ ở nhiệt độ thường tạo dung dịch màu <b>xanh lam</b>. <b>Tính chất của nhóm carbonyl</b>: glucose bị oxi hoá bởi thuốc thử Tollens (tạo lớp bạc sáng): $\mathrm{CH_2OH[CHOH]_4CHO + 2[Ag(NH_3)_2]OH \xrightarrow{t^\circ} CH_2OH[CHOH]_4COONH_4 + 2Ag + 3NH_3 + H_2O}$; bởi $\mathrm{Cu(OH)_2}$/NaOH đun nóng tạo kết tủa đỏ gạch $\mathrm{Cu_2O}$; làm mất màu nước bromine: $\mathrm{CH_2OH[CHOH]_4CHO + Br_2 + H_2O \rightarrow CH_2OH[CHOH]_4COOH + 2HBr}$.",
   r"<b>Lưu ý fructose</b>: trong môi trường kiềm fructose chuyển hoá thành glucose nên fructose cũng tráng bạc và khử $\mathrm{Cu(OH)_2}$ khi đun nóng; nhưng fructose <b>không</b> làm mất màu nước bromine (dùng để phân biệt). <b>Lên men rượu</b>: $\mathrm{C_6H_{12}O_6 \xrightarrow{enzyme, 30-35^\circ C} 2C_2H_5OH + 2CO_2}$. Dạng vòng của glucose phản ứng với methanol (xúc tác HCl) tạo methyl glucoside.",
   r"<b>Ứng dụng</b>: glucose là chất dinh dưỡng có giá trị (dịch truyền glucose 5%), dùng tráng gương, tráng ruột phích, sản xuất ethanol, vitamin C; fructose dùng trong công nghiệp thực phẩm.",
  ], S(430, 185,
      table(10, 8, [["Thuốc thử", "Glucose", "Fructose"],
                    ["Cu(OH)₂, nhiệt độ thường", "xanh lam", "xanh lam"],
                    ["Tollens, đun nóng", "kết tủa Ag", "kết tủa Ag"],
                    ["Cu(OH)₂/NaOH, đun nóng", "đỏ gạch Cu₂O", "đỏ gạch Cu₂O"],
                    ["Nước bromine", "mất màu", "không đổi"],
                    ["Lên men (enzyme)", "C₂H₅OH + CO₂", "—"]], [170, 120, 120], 26),
      cap="Phản ứng đặc trưng của glucose và fructose"),
  [(r"Bài toán phản ứng tráng bạc của glucose", r"$\mathrm{C_6H_{12}O_6 \rightarrow 2Ag}$ (glucose hoặc fructose): $n_{\mathrm{Ag}} = 2n_{\text{glucose}}$.",
    [(r"Đun nóng 27 g glucose với lượng dư thuốc thử Tollens. Tính khối lượng bạc tối đa thu được.", [
      r"$n_{\text{glucose}} = \dfrac{27}{180} = 0{,}15$ mol.",
      r"$n_{\mathrm{Ag}} = 2 \cdot 0{,}15 = 0{,}3$ mol → $m_{\mathrm{Ag}} = 0{,}3 \cdot 108 = 32{,}4$ g.",
      r"Vậy thu được tối đa 32,4 g bạc."])]),
   (r"Bài toán lên men glucose", r"$\mathrm{C_6H_{12}O_6 \rightarrow 2C_2H_5OH + 2CO_2}$; hấp thụ $\mathrm{CO_2}$ vào nước vôi trong dư: $n_{\mathrm{CaCO_3}} = n_{\mathrm{CO_2}}$. Có hiệu suất H thì nhân H khi đi xuôi, chia H khi tính ngược.",
    [(r"Lên men 360 g glucose với hiệu suất 80%. Dẫn toàn bộ khí $\mathrm{CO_2}$ sinh ra vào nước vôi trong dư. Tính khối lượng ethanol và khối lượng kết tủa thu được.", [
      r"$n_{\text{glucose}} = 2$ mol → $n_{\mathrm{C_2H_5OH}} = n_{\mathrm{CO_2}} = 2 \cdot 2 \cdot 0{,}8 = 3{,}2$ mol.",
      r"$m_{\mathrm{C_2H_5OH}} = 3{,}2 \cdot 46 = 147{,}2$ g.",
      r"$\mathrm{CO_2 + Ca(OH)_2 \rightarrow CaCO_3 + H_2O}$ → $m_{\mathrm{CaCO_3}} = 3{,}2 \cdot 100 = 320$ g.",
      r"Vậy thu được 147,2 g ethanol và 320 g kết tủa."])]),
  ]),
 U(r"Bài 5. Saccharose và maltose", [
   r"<b>Saccharose</b> $\mathrm{C_{12}H_{22}O_{11}}$ (đường mía, đường kính) là chất rắn kết tinh, không màu, vị ngọt, tan tốt trong nước; có nhiều trong cây mía, củ cải đường, thốt nốt. Phân tử gồm một gốc <b>α-glucose</b> và một gốc <b>β-fructose</b> liên kết với nhau qua nguyên tử O (liên kết α-1,2-glycoside) giữa C1 của glucose và C2 của fructose. Do không còn nhóm –OH hemiacetal nên saccharose <b>không mở vòng được</b>, không có tính khử (không tráng bạc, không làm mất màu nước bromine).",
   r"<b>Maltose</b> $\mathrm{C_{12}H_{22}O_{11}}$ (đường mạch nha) gồm hai gốc α-glucose liên kết qua liên kết <b>α-1,4-glycoside</b>. Gốc glucose thứ hai còn nhóm –OH hemiacetal nên có thể mở vòng tạo nhóm –CHO → maltose <b>có tính khử</b>: tráng bạc, khử $\mathrm{Cu(OH)_2}$/NaOH khi đun nóng. Maltose được tạo ra khi thuỷ phân tinh bột nhờ enzyme amylase (có trong mầm lúa, nước bọt).",
   r"<b>Tính chất chung</b>: dung dịch saccharose và maltose đều hoà tan $\mathrm{Cu(OH)_2}$ ở nhiệt độ thường tạo dung dịch xanh lam (có nhiều nhóm –OH kề nhau). Thuỷ phân (xúc tác acid hoặc enzyme): $\mathrm{C_{12}H_{22}O_{11}\,(saccharose) + H_2O \xrightarrow{H^+, t^\circ} C_6H_{12}O_6\,(glucose) + C_6H_{12}O_6\,(fructose)}$; $\mathrm{C_{12}H_{22}O_{11}\,(maltose) + H_2O \xrightarrow{H^+, t^\circ} 2C_6H_{12}O_6\,(glucose)}$. Dung dịch sau thuỷ phân saccharose có phản ứng tráng bạc.",
   r"<b>Ứng dụng</b>: saccharose dùng làm thực phẩm, nguyên liệu pha chế thuốc, sản xuất bánh kẹo, nước giải khát; maltose dùng làm kẹo mạch nha, nguyên liệu sản xuất bia. Quy trình sản xuất đường từ mía: ép lấy nước mía → làm sạch (vôi sữa, $\mathrm{CO_2}$) → tẩy màu ($\mathrm{SO_2}$) → cô đặc, kết tinh.",
  ], S(430, 170,
      ring(70, 60, 22), T(70, 64, "α-Glc", "t sm"),
      ring(150, 60, 22, "s f2"), T(150, 64, "β-Fru", "t sm"),
      L(92, 60, 128, 60, "s a"), T(110, 52, "O", "t sm b"),
      T(110, 104, "Saccharose", "t b"), T(110, 122, "liên kết α-1,2", "t sm"), T(110, 138, "không có tính khử", "t sm a"),
      ring(280, 60, 22), T(280, 64, "α-Glc", "t sm"),
      ring(360, 60, 22), T(360, 64, "α-Glc", "t sm"),
      L(302, 60, 338, 60, "s a"), T(320, 52, "O", "t sm b"),
      T(320, 104, "Maltose", "t b"), T(320, 122, "liên kết α-1,4", "t sm"), T(320, 138, "có tính khử (–OH hemiacetal)", "t sm a"),
      L(215, 20, 215, 150, "s d"),
      cap="Saccharose và maltose: hai disaccharide cùng công thức C₁₂H₂₂O₁₁"),
  [(r"Thuỷ phân disaccharide rồi tráng bạc", r"Saccharose → glucose + fructose → 4Ag; maltose → 2 glucose → 4Ag; maltose chưa thuỷ phân → 2Ag. Saccharose chưa thuỷ phân không tráng bạc.",
    [(r"Thuỷ phân 34,2 g saccharose với hiệu suất 75%, trung hoà acid rồi cho dung dịch thu được tác dụng với thuốc thử Tollens dư. Tính khối lượng bạc.", [
      r"$n_{\text{saccharose}} = \dfrac{34{,}2}{342} = 0{,}1$ mol; bị thuỷ phân 0,075 mol.",
      r"Tạo 0,075 mol glucose và 0,075 mol fructose → $n_{\mathrm{Ag}} = 2(0{,}075 + 0{,}075) = 0{,}3$ mol; saccharose dư không tráng bạc.",
      r"$m_{\mathrm{Ag}} = 0{,}3 \cdot 108 = 32{,}4$ g.",
      r"Vậy khối lượng bạc thu được là 32,4 g."])]),
   (r"Nhận biết các dung dịch carbohydrate", r"Dùng phản ứng tráng bạc (phân biệt chất có/không có tính khử), nước bromine (phân biệt glucose – fructose), iodine (tinh bột), thuỷ phân rồi thử lại.",
    [(r"Trình bày cách phân biệt ba dung dịch: glucose, fructose, saccharose.", [
      r"Thử với thuốc thử Tollens, đun nóng: glucose và fructose tạo kết tủa bạc; saccharose không hiện tượng.",
      r"Cho nước bromine vào hai mẫu còn lại: mẫu làm mất màu nước bromine là glucose; mẫu không làm mất màu là fructose.",
      r"Vậy dùng thuốc thử Tollens và nước bromine phân biệt được ba dung dịch."])]),
  ]),
 U(r"Bài 6. Tinh bột và cellulose", [
   r"<b>Tinh bột</b> $\mathrm{(C_6H_{10}O_5)_n}$ là chất rắn vô định hình, màu trắng, không tan trong nước lạnh; trong nước nóng hạt tinh bột trương lên tạo dung dịch keo (hồ tinh bột). Gồm hai loại: <b>amylose</b> (các gốc α-glucose nối bằng liên kết α-1,4, mạch không phân nhánh, xoắn lò xo) và <b>amylopectin</b> (mạch phân nhánh: liên kết α-1,4 trong mạch và α-1,6 ở chỗ phân nhánh). Tinh bột được tạo thành trong cây xanh nhờ quang hợp: $\mathrm{6nCO_2 + 5nH_2O \xrightarrow{\text{ánh sáng, diệp lục}} (C_6H_{10}O_5)_n + 6nO_2}$.",
   r"<b>Tính chất của tinh bột</b>: bị thuỷ phân trong acid hoặc nhờ enzyme: $\mathrm{(C_6H_{10}O_5)_n + nH_2O \xrightarrow{H^+, t^\circ} nC_6H_{12}O_6}$ (qua các giai đoạn dextrin, maltose). Hồ tinh bột tác dụng với iodine tạo màu <b>xanh tím</b> (đun nóng mất màu, để nguội màu xuất hiện lại) – dùng nhận biết tinh bột hoặc iodine. Trong cơ thể, tinh bột bị thuỷ phân thành glucose; glucose dư được tổng hợp thành glycogen dự trữ ở gan.",
   r"<b>Cellulose</b> $\mathrm{(C_6H_{10}O_5)_n}$ là chất rắn dạng sợi, màu trắng, không tan trong nước và dung môi hữu cơ thông thường, tan trong nước Schweizer $\mathrm{[Cu(NH_3)_4](OH)_2}$. Phân tử gồm các gốc <b>β-glucose</b> nối bằng liên kết β-1,4, mạch <b>không phân nhánh</b>; mỗi mắt xích có 3 nhóm –OH tự do nên viết $\mathrm{[C_6H_7O_2(OH)_3]_n}$. Bông nõn chứa gần 98% cellulose, gỗ chứa 40–50%.",
   r"<b>Tính chất của cellulose</b>: thuỷ phân trong acid đặc, đun nóng tạo glucose (động vật nhai lại tiêu hoá được nhờ enzyme cellulase). Phản ứng với nitric acid: $\mathrm{[C_6H_7O_2(OH)_3]_n + 3nHNO_3 \xrightarrow{H_2SO_4\,đặc, t^\circ} [C_6H_7O_2(ONO_2)_3]_n + 3nH_2O}$ (cellulose trinitrate dùng làm thuốc súng không khói). Với anhydride acetic tạo cellulose acetate (tơ acetate); hoà tan trong NaOH và $\mathrm{CS_2}$ rồi kéo sợi được tơ visco. Cellulose dùng làm giấy, vải sợi, vật liệu xây dựng, sản xuất ethanol sinh học.",
  ], S(430, 180,
      T(10, 22, "Amylose", "t sm b", "start"),
      *[ring(95 + 40 * i, 22, 13) for i in range(7)], *[L(108 + 40 * i, 22, 122 + 40 * i, 22, "s a") for i in range(6)],
      T(10, 78, "Amylopectin", "t sm b", "start"),
      *[ring(95 + 40 * i, 78, 13) for i in range(7)], *[L(108 + 40 * i, 78, 122 + 40 * i, 78, "s a") for i in range(6)],
      L(175, 91, 175, 104, "s a"), ring(175, 117, 13), L(188, 117, 202, 117, "s a"), ring(215, 117, 13),
      T(183, 102, "α-1,6", "t sm", "start"), T(305, 112, "nhánh (α-1,6)", "t sm g", "start"),
      T(10, 162, "Cellulose", "t sm b", "start"),
      *[ring(95 + 40 * i, 162, 13, "s f2") for i in range(7)], *[L(108 + 40 * i, 162, 122 + 40 * i, 162, "s a") for i in range(6)],
      T(400, 26, "α-1,4", "t sm g", "end"), T(400, 146, "β-1,4", "t sm g", "end"),
      cap="Mạch amylose, amylopectin (phân nhánh) và cellulose (mạch thẳng, β-glucose)"),
  [(r"Thuỷ phân tinh bột, sản xuất ethanol", r"$\mathrm{(C_6H_{10}O_5)_n \rightarrow nC_6H_{12}O_6 \rightarrow 2nC_2H_5OH}$: cứ 162 g mắt xích → 180 g glucose → 92 g ethanol (H = 100%); nhân các hiệu suất từng giai đoạn.",
    [(r"Từ 1 tấn tinh bột (chứa 81% tinh bột) sản xuất ethanol với hiệu suất cả quá trình 75%. Tính khối lượng ethanol thu được.", [
      r"$m_{\text{tinh bột}} = 0{,}81$ tấn; mỗi mắt xích $\mathrm{C_6H_{10}O_5}$ (162) cho 2 $\mathrm{C_2H_5OH}$ (92).",
      r"$m_{\mathrm{C_2H_5OH}} = 0{,}81 \cdot \dfrac{92}{162} \cdot 0{,}75 = 0{,}345$ tấn.",
      r"Vậy thu được 345 kg ethanol."])]),
   (r"Điều chế cellulose trinitrate", r"$\mathrm{[C_6H_7O_2(OH)_3]_n + 3nHNO_3 \rightarrow [C_6H_7O_2(ONO_2)_3]_n + 3nH_2O}$: mắt xích 162 → 297; $n_{\mathrm{HNO_3}} = 3 n_{\text{mắt xích}}$.",
    [(r"Tính khối lượng nitric acid cần dùng để sản xuất 59,4 kg cellulose trinitrate, biết hiệu suất 90%.", [
      r"$n_{\text{mắt xích sản phẩm}} = \dfrac{59{,}4}{297} = 0{,}2$ kmol → $n_{\mathrm{HNO_3}} = 0{,}6$ kmol (lí thuyết).",
      r"Do H = 90%: $m_{\mathrm{HNO_3}} = \dfrac{0{,}6 \cdot 63}{0{,}9} = 42$ kg.",
      r"Vậy cần 42 kg nitric acid."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 3 ─────────────────────────────
G12 += [
CH(r"Chương 3. Hợp chất chứa nitrogen", [
  r"Amine là dẫn xuất của $\mathrm{NH_3}$ khi thay nguyên tử H bằng gốc hydrocarbon; bậc amine = số gốc hydrocarbon liên kết với N. Amine no, đơn chức, mạch hở: $\mathrm{C_nH_{2n+3}N}$.",
  r"Lực base: alkylamine &gt; ammonia &gt; aniline. Aniline tạo kết tủa trắng với nước bromine.",
  r"Amino acid có nhóm $\mathrm{-NH_2}$ và $\mathrm{-COOH}$, tồn tại chủ yếu dạng ion lưỡng cực, có tính lưỡng tính; peptide gồm 2–50 gốc α-amino acid nối bằng liên kết peptide –CO–NH–.",
  r"Protein bị đông tụ bởi nhiệt, acid, base, muối kim loại nặng; có phản ứng màu biuret (tím); enzyme là chất xúc tác sinh học có tính chọn lọc cao.",
 ], [
 U(r"Bài 8. Amine", [
   r"<b>Khái niệm, phân loại</b>: khi thay thế nguyên tử H trong phân tử $\mathrm{NH_3}$ bằng gốc hydrocarbon ta được amine. Theo <b>bậc</b> (số gốc hydrocarbon liên kết với N): amine bậc một $\mathrm{RNH_2}$, bậc hai $\mathrm{RNHR'}$, bậc ba $\mathrm{RN(R')R''}$. Theo gốc: alkylamine (như $\mathrm{CH_3NH_2}$) và arylamine (như aniline $\mathrm{C_6H_5NH_2}$). Amine no, đơn chức, mạch hở có công thức $\mathrm{C_nH_{2n+3}N}$ ($n \ge 1$).",
   r"<b>Danh pháp</b>: tên gốc chức = tên gốc hydrocarbon + <i>amine</i>: $\mathrm{CH_3NH_2}$ methylamine, $\mathrm{(CH_3)_2NH}$ dimethylamine, $\mathrm{(CH_3)_3N}$ trimethylamine, $\mathrm{C_2H_5NH_2}$ ethylamine; tên thay thế: $\mathrm{CH_3CH_2NH_2}$ ethanamine, $\mathrm{CH_3NHCH_3}$ N-methylmethanamine. <b>Tính chất vật lí</b>: methylamine, dimethylamine, trimethylamine, ethylamine là chất khí, mùi khai, tan tốt trong nước; aniline là chất lỏng, ít tan, độc, dễ bị oxi hoá chuyển màu nâu đen.",
   r"<b>Tính base</b>: nguyên tử N còn cặp electron chưa liên kết nên amine nhận $\mathrm{H^+}$: $\mathrm{CH_3NH_2 + H_2O \rightleftharpoons CH_3NH_3^+ + OH^-}$ (làm quỳ tím hoá xanh); $\mathrm{CH_3NH_2 + HCl \rightarrow CH_3NH_3Cl}$; $\mathrm{3CH_3NH_2 + FeCl_3 + 3H_2O \rightarrow Fe(OH)_3\downarrow + 3CH_3NH_3Cl}$. Lực base: <b>alkylamine &gt; $\mathrm{NH_3}$ &gt; aniline</b> (gốc alkyl đẩy electron, gốc phenyl hút electron). Dung dịch aniline không làm đổi màu quỳ tím nhưng vẫn tác dụng với HCl: $\mathrm{C_6H_5NH_2 + HCl \rightarrow C_6H_5NH_3Cl}$.",
   r"<b>Phản ứng khác</b>: amine bậc một no tác dụng với nitrous acid giải phóng khí $\mathrm{N_2}$: $\mathrm{C_2H_5NH_2 + HONO \rightarrow C_2H_5OH + N_2 + H_2O}$; aniline ở 0–5 °C tạo muối diazonium: $\mathrm{C_6H_5NH_2 + HONO + HCl \rightarrow C_6H_5N_2^+Cl^- + 2H_2O}$. <b>Phản ứng thế ở nhân thơm</b>: $\mathrm{C_6H_5NH_2 + 3Br_2 \rightarrow C_6H_2Br_3NH_2\downarrow + 3HBr}$ (kết tủa trắng 2,4,6-tribromoaniline) – dùng nhận biết aniline. Amine bậc một còn tạo phức tan màu xanh với $\mathrm{Cu(OH)_2}$.",
   r"<b>Điều chế và ứng dụng</b>: alkylamine điều chế từ ammonia và alkyl halide ($\mathrm{NH_3 + CH_3I \rightarrow CH_3NH_2 + HI}$); aniline điều chế bằng cách khử nitrobenzene: $\mathrm{C_6H_5NO_2 + 6[H] \xrightarrow{Fe + HCl, t^\circ} C_6H_5NH_2 + 2H_2O}$. Amine dùng sản xuất dược phẩm, thuốc nhuộm (phẩm azo), polymer; một số amine có trong tự nhiên (nicotine trong thuốc lá) gây nghiện, độc.",
  ], S(430, 165,
      T(215, 16, "Lực base tăng dần", "t sm b"),
      Ar(30, 30, 400, 30, "s a"),
      box(15, 48, 120, 44, ["C₆H₅NH₂", "aniline"], "s f2"),
      box(155, 48, 120, 44, ["NH₃", "ammonia"]),
      box(295, 48, 120, 44, ["CH₃NH₂, (CH₃)₂NH", "alkylamine"]),
      T(75, 112, "quỳ tím: không đổi", "t sm"), T(215, 112, "quỳ tím: xanh", "t sm"), T(355, 112, "quỳ tím: xanh", "t sm"),
      T(75, 132, "phenyl hút e", "t sm g"), T(355, 132, "alkyl đẩy e", "t sm g"),
      T(215, 156, "Aniline + nước bromine → kết tủa trắng", "t sm a"),
      cap="So sánh lực base của aniline, ammonia và alkylamine"),
  [(r"Amine tác dụng với acid", r"Amine đơn chức: $n_{amine} = n_{\mathrm{HCl}}$; bảo toàn khối lượng $m_{\text{muối}} = m_{amine} + m_{\mathrm{HCl}}$; từ $M$ suy ra công thức $\mathrm{C_nH_{2n+3}N}$ ($14n + 17$).",
    [(r"Cho 9 g một amine no, đơn chức, mạch hở X tác dụng vừa đủ với dung dịch HCl thu được 16,3 g muối. Tìm công thức phân tử và viết các đồng phân của X.", [
      r"$m_{\mathrm{HCl}} = 16{,}3 - 9 = 7{,}3$ g → $n_{\mathrm{HCl}} = 0{,}2$ mol = $n_X$.",
      r"$M_X = \dfrac{9}{0{,}2} = 45$ → $14n + 17 = 45 \Rightarrow n = 2$: $\mathrm{C_2H_7N}$.",
      r"Đồng phân: $\mathrm{CH_3CH_2NH_2}$ (ethylamine, bậc một) và $\mathrm{CH_3NHCH_3}$ (dimethylamine, bậc hai).",
      r"Vậy X là $\mathrm{C_2H_7N}$, có 2 đồng phân."])]),
   (r"Phản ứng của aniline với nước bromine", r"$\mathrm{C_6H_5NH_2 + 3Br_2 \rightarrow C_6H_2Br_3NH_2 + 3HBr}$; $n_{\text{kết tủa}} = n_{\text{aniline}}$, $n_{\mathrm{Br_2}} = 3n_{\text{aniline}}$; M kết tủa = 330.",
    [(r"Cho nước bromine dư vào dung dịch chứa 4,65 g aniline. Tính khối lượng kết tủa thu được.", [
      r"$n_{\text{aniline}} = \dfrac{4{,}65}{93} = 0{,}05$ mol.",
      r"$n_{\mathrm{C_6H_2Br_3NH_2}} = 0{,}05$ mol → $m = 0{,}05 \cdot 330 = 16{,}5$ g.",
      r"Vậy thu được 16,5 g kết tủa trắng 2,4,6-tribromoaniline."])]),
  ]),
 U(r"Bài 9. Amino acid và peptide", [
   r"<b>Amino acid</b> là hợp chất hữu cơ tạp chức, phân tử chứa đồng thời nhóm amino ($\mathrm{-NH_2}$) và nhóm carboxyl (–COOH). Các amino acid thiên nhiên cấu tạo nên protein là <b>α-amino acid</b> (nhóm $\mathrm{-NH_2}$ gắn ở C số 2). Tên thường và kí hiệu: glycine (Gly) $\mathrm{H_2NCH_2COOH}$ (M = 75), alanine (Ala) $\mathrm{CH_3CH(NH_2)COOH}$ (89), valine (Val) $\mathrm{(CH_3)_2CHCH(NH_2)COOH}$ (117), lysine (Lys) $\mathrm{H_2N[CH_2]_4CH(NH_2)COOH}$ (146), glutamic acid (Glu) $\mathrm{HOOC[CH_2]_2CH(NH_2)COOH}$ (147).",
   r"<b>Cấu tạo, tính chất vật lí</b>: trong phân tử, nhóm –COOH nhường $\mathrm{H^+}$ cho nhóm $\mathrm{-NH_2}$ tạo <b>ion lưỡng cực</b> $\mathrm{H_3N^+CH_2COO^-}$. Vì vậy amino acid là chất rắn kết tinh, nhiệt độ nóng chảy cao (thường phân huỷ khi nóng chảy), dễ tan trong nước. <b>Tính điện di</b>: trong điện trường, tuỳ pH, amino acid tồn tại ở dạng cation (di chuyển về cực âm) hoặc anion (về cực dương); ở pH ≈ 6: Gly, Ala, Val hầu như không di chuyển, Lys (dư nhóm $\mathrm{-NH_2}$) về cực âm, Glu (dư nhóm –COOH) về cực dương.",
   r"<b>Tính lưỡng tính</b>: $\mathrm{H_2NCH_2COOH + HCl \rightarrow ClH_3NCH_2COOH}$; $\mathrm{H_2NCH_2COOH + NaOH \rightarrow H_2NCH_2COONa + H_2O}$. <b>Ester hoá</b>: $\mathrm{H_2NCH_2COOH + C_2H_5OH \xrightleftharpoons{HCl\,khí} H_2NCH_2COOC_2H_5 + H_2O}$. <b>Trùng ngưng</b>: các ε- và ω-amino acid tạo polyamide, ví dụ $\mathrm{nH_2N[CH_2]_5COOH \xrightarrow{t^\circ} (-NH[CH_2]_5CO-)_n + nH_2O}$ (nylon-6). Amino acid là thành phần cấu tạo protein; monosodium glutamate (mì chính) là muối của glutamic acid.",
   r"<b>Peptide</b> là hợp chất chứa từ 2 đến 50 gốc α-amino acid liên kết với nhau bằng <b>liên kết peptide</b> –CO–NH– (giữa nhóm CO của gốc này và nhóm NH của gốc kế tiếp). Peptide có n gốc thì có (n − 1) liên kết peptide. Quy ước viết từ amino acid đầu N (còn $\mathrm{-NH_2}$) đến đầu C (còn –COOH), ví dụ Gly-Ala: $\mathrm{H_2NCH_2CO{-}NHCH(CH_3)COOH}$. Từ n amino acid khác nhau (mỗi loại một gốc) tạo được $n!$ peptide chứa đủ n gốc đó.",
   r"<b>Tính chất của peptide</b>: bị thuỷ phân hoàn toàn (xúc tác acid, base hoặc enzyme) thành các α-amino acid; thuỷ phân không hoàn toàn tạo các peptide ngắn hơn. <b>Phản ứng màu biuret</b>: peptide có từ <b>2 liên kết peptide trở lên</b> (tripeptide trở lên) tác dụng với $\mathrm{Cu(OH)_2}$ trong môi trường kiềm tạo hợp chất màu <b>tím</b>; dipeptide không có phản ứng này.",
  ], S(430, 175,
      T(105, 18, "Ion lưỡng cực của glycine", "t sm b"),
      T(105, 44, "H₃N⁺–CH₂–COO⁻", "t b"),
      Ar(60, 56, 30, 86), Ar(150, 56, 180, 86),
      T(30, 102, "+ H⁺ (pH thấp)", "t sm", "start"), T(16, 120, "H₃N⁺CH₂COOH", "t sm", "start"),
      T(205, 102, "+ OH⁻ (pH cao)", "t sm", "end"), T(205, 120, "H₂NCH₂COO⁻", "t sm", "end"),
      R(230, 30, 190, 120, "s thin", 6),
      R(240, 50, 16, 80, "s f2"), T(248, 146, "–", "t b"), R(394, 50, 16, 80, "s f1"), T(402, 146, "+", "t b"),
      T(325, 46, "Điện di ở pH ≈ 6", "t sm b"),
      Ar(300, 72, 266, 72), T(320, 76, "Lys", "t sm", "start"),
      C(325, 96, 4, "s"), T(335, 100, "Gly", "t sm", "start"),
      Ar(340, 122, 384, 122), T(318, 126, "Glu", "t sm", "end"),
      T(105, 150, "liên kết peptide: –CO–NH–", "t sm a"),
      cap="Amino acid tồn tại dạng ion lưỡng cực; sự điện di phụ thuộc pH"),
  [(r"Amino acid tác dụng với acid, base", r"Gọi amino acid $\mathrm{(H_2N)_xR(COOH)_y}$: $x = \dfrac{n_{\mathrm{HCl}}}{n_{aa}}$, $y = \dfrac{n_{\mathrm{NaOH}}}{n_{aa}}$. Với HCl: $m_{\text{muối}} = m_{aa} + 36{,}5\,n_{\mathrm{HCl}}$; với NaOH: $m_{\text{muối}} = m_{aa} + 22\,n_{\mathrm{NaOH}}$.",
    [(r"Cho 0,1 mol α-amino acid X (có 1 nhóm $\mathrm{-NH_2}$, 1 nhóm –COOH) tác dụng vừa đủ với HCl thu được 12,55 g muối. Xác định X.", [
      r"$m_X = 12{,}55 - 0{,}1 \cdot 36{,}5 = 8{,}9$ g → $M_X = 89$.",
      r"$\mathrm{H_2N{-}R{-}COOH}$: $R = 89 - 16 - 45 = 28$ ($\mathrm{C_2H_4}$); X là α-amino acid.",
      r"Vậy X là alanine $\mathrm{CH_3CH(NH_2)COOH}$."])]),
   (r"Thuỷ phân peptide", r"Peptide có n gốc: $\mathrm{X_n + (n-1)H_2O \rightarrow n}$ amino acid; bảo toàn khối lượng $m_{peptide} + m_{\mathrm{H_2O}} = m_{aa}$. M peptide = tổng M các amino acid − 18(n − 1).",
    [(r"Thuỷ phân hoàn toàn 20,3 g tripeptide Gly-Ala-Gly trong môi trường acid. Tính khối lượng glycine và alanine thu được.", [
      r"$M_{\text{Gly-Ala-Gly}} = 75 \cdot 2 + 89 - 2 \cdot 18 = 203$ → $n = \dfrac{20{,}3}{203} = 0{,}1$ mol.",
      r"Gly-Ala-Gly + $\mathrm{2H_2O}$ → 2 Gly + 1 Ala → $n_{\text{Gly}} = 0{,}2$ mol, $n_{\text{Ala}} = 0{,}1$ mol.",
      r"$m_{\text{Gly}} = 0{,}2 \cdot 75 = 15$ g; $m_{\text{Ala}} = 0{,}1 \cdot 89 = 8{,}9$ g.",
      r"Vậy thu được 15 g glycine và 8,9 g alanine."])]),
  ]),
 U(r"Bài 10. Protein và enzyme", [
   r"<b>Khái niệm</b>: protein là những polypeptide cao phân tử (phân tử khối từ vài chục nghìn đến vài triệu) được tạo nên từ các chuỗi polypeptide. <b>Protein đơn giản</b> chỉ gồm các gốc α-amino acid (albumin của lòng trắng trứng, fibroin của tơ tằm, keratin của tóc); <b>protein phức tạp</b> gồm protein đơn giản kết hợp với thành phần “phi protein” (nucleoprotein chứa nucleic acid, lipoprotein chứa lipid, hemoglobin chứa nhóm heme).",
   r"<b>Cấu trúc</b>: bậc I là trình tự các gốc α-amino acid trong chuỗi polypeptide; bậc II là sự xoắn (xoắn α) hoặc gấp nếp (tấm β) nhờ liên kết hydrogen; bậc III là cấu trúc không gian ba chiều của chuỗi; bậc IV là sự kết hợp của nhiều chuỗi polypeptide. Protein dạng sợi (keratin, collagen, fibroin) không tan trong nước; protein dạng cầu (albumin, hemoglobin) tan trong nước tạo dung dịch keo.",
   r"<b>Tính chất hoá học</b>: (1) <b>Đông tụ</b> khi đun nóng hoặc gặp acid, base, muối kim loại nặng (luộc trứng, nấu canh cua, vắt chanh vào sữa) – protein bị biến tính, mất hoạt tính sinh học. (2) <b>Thuỷ phân</b> nhờ acid, base hoặc enzyme tạo các chuỗi peptide rồi các α-amino acid. (3) <b>Phản ứng màu</b>: với $\mathrm{Cu(OH)_2}$/NaOH tạo màu tím (biuret); với dung dịch $\mathrm{HNO_3}$ đặc tạo màu vàng (do nhóm thơm bị nitro hoá); vì vậy $\mathrm{HNO_3}$ dây vào da làm da vàng.",
   r"<b>Vai trò</b>: protein là thành phần cơ bản của tế bào, là nguồn dinh dưỡng thiết yếu (thịt, cá, trứng, sữa, đậu); tham gia vận chuyển (hemoglobin chở $\mathrm{O_2}$), bảo vệ (kháng thể), điều hoà (hormone insulin), xúc tác (enzyme).",
   r"<b>Enzyme</b> là những protein xúc tác cho các phản ứng hoá học, đặc biệt trong cơ thể sinh vật. Đặc điểm: tính <b>chọn lọc</b> rất cao (mỗi enzyme chỉ xúc tác cho một hoặc một nhóm phản ứng nhất định – amylase thuỷ phân tinh bột, lipase thuỷ phân chất béo, protease thuỷ phân protein); tốc độ phản ứng nhờ enzyme lớn gấp $10^9$–$10^{11}$ lần xúc tác hoá học; hoạt động tốt ở nhiệt độ (khoảng 37 °C với enzyme người) và pH thích hợp. Ứng dụng: sản xuất bia, rượu, nước mắm, bột giặt sinh học, dược phẩm.",
  ], S(430, 172,
      chain(10, 14, 92, 40, 16, [["Bậc I", "trình tự aa"], ["Bậc II", "xoắn α / tấm β"], ["Bậc III", "cuộn 3 chiều"], ["Bậc IV", "nhiều chuỗi"]]),
      curve([(30, 110), (45, 90), (60, 110), (75, 90), (90, 110), (105, 90), (120, 110), (135, 90), (150, 110)], "s a"),
      T(90, 132, "chuỗi polypeptide xoắn α", "t sm"),
      box(205, 74, 215, 82, ["Protein + nhiệt, acid, base,", "muối kim loại nặng → đông tụ", "+ Cu(OH)₂/OH⁻ → màu tím", "+ HNO₃ đặc → màu vàng"], "s f2"),
      T(90, 160, "enzyme: xúc tác chọn lọc", "t sm g"),
      cap="Các bậc cấu trúc và tính chất đặc trưng của protein"),
  [(r"Tính số mắt xích amino acid trong protein", r"Protein chứa a% amino acid X (hoặc a% nguyên tố) với phân tử khối M: số gốc X = $\dfrac{M \cdot a\% \text{ (khối lượng gốc)}}{M_X - 18}$ hoặc từ khối lượng nguyên tố: số nguyên tử = $\dfrac{M \cdot a\%}{A}$.",
    [(r"Hemoglobin của máu chứa 0,4% sắt về khối lượng; mỗi phân tử hemoglobin chứa 4 nguyên tử sắt. Tính phân tử khối gần đúng của hemoglobin.", [
      r"Khối lượng Fe trong một phân tử: $4 \cdot 56 = 224$.",
      r"$M \cdot 0{,}4\% = 224 \Rightarrow M = \dfrac{224}{0{,}004} = 56\,000$.",
      r"Vậy phân tử khối của hemoglobin khoảng 56 000."])]),
   (r"Giải thích hiện tượng liên quan đến protein", r"Vận dụng sự đông tụ, phản ứng màu, sự thuỷ phân, tính chọn lọc và điều kiện hoạt động của enzyme.",
    [(r"Vì sao khi nấu canh cua thấy có các mảng “riêu cua” nổi lên? Vì sao không nên dùng bột giặt sinh học (chứa protease) để giặt áo len, lụa tơ tằm?", [
      r"Protein trong nước cua đông tụ khi đun nóng, tạo thành mảng nhẹ nổi lên trên (riêu cua).",
      r"Len (keratin) và tơ tằm (fibroin) là protein; enzyme protease thuỷ phân liên kết peptide làm sợi bị mục, hỏng.",
      r"Vậy hiện tượng riêu cua là sự đông tụ protein, còn áo len, lụa không nên giặt bằng bột giặt chứa protease."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 4 ─────────────────────────────
G12 += [
CH(r"Chương 4. Polymer", [
  r"Polymer là hợp chất có phân tử khối rất lớn do nhiều mắt xích liên kết với nhau; n là hệ số polymer hoá: $M_{polymer} = n \cdot M_{\text{mắt xích}}$.",
  r"Trùng hợp: monomer có liên kết bội hoặc vòng kém bền; trùng ngưng: monomer có ít nhất 2 nhóm chức có khả năng phản ứng, giải phóng phân tử nhỏ (như $\mathrm{H_2O}$).",
  r"Vật liệu polymer: chất dẻo, vật liệu composite, tơ (thiên nhiên, bán tổng hợp, tổng hợp), cao su (thiên nhiên, tổng hợp), keo dán.",
 ], [
 U(r"Bài 12. Đại cương về polymer", [
   r"<b>Khái niệm</b>: polymer là những hợp chất có phân tử khối rất lớn do nhiều đơn vị nhỏ gọi là <b>mắt xích</b> liên kết với nhau. Chất ban đầu tạo nên polymer gọi là <b>monomer</b>; số mắt xích n gọi là <b>hệ số polymer hoá</b>. Ví dụ: $\mathrm{nCH_2{=}CH_2 \xrightarrow{t^\circ, p, xt} (-CH_2-CH_2-)_n}$, monomer là ethylene, mắt xích là $\mathrm{-CH_2-CH_2-}$. <b>Tên gọi</b>: poly + tên monomer (đặt trong ngoặc nếu tên monomer có nhiều từ): polyethylene (PE), polypropylene (PP), poly(vinyl chloride) (PVC), polystyrene (PS).",
   r"<b>Phân loại</b>: theo nguồn gốc – polymer thiên nhiên (tinh bột, cellulose, protein, cao su thiên nhiên), bán tổng hợp (tơ visco, tơ acetate), tổng hợp (PE, PVC, nylon-6,6); theo cấu trúc mạch – mạch không phân nhánh (PE, PVC, amylose), mạch phân nhánh (amylopectin, glycogen), mạng không gian (cao su lưu hoá, nhựa bakelite). <b>Tính chất vật lí</b>: hầu hết là chất rắn, không bay hơi, không có nhiệt độ nóng chảy xác định; nhiều polymer có tính dẻo, đàn hồi, cách điện, cách nhiệt; đa số không tan trong nước.",
   r"<b>Tính chất hoá học</b>: (1) phản ứng <b>giữ nguyên mạch</b>: thuỷ phân poly(vinyl acetate) thành poly(vinyl alcohol); (2) phản ứng <b>cắt mạch</b>: thuỷ phân tinh bột, protein, polyamide; nhiệt phân polystyrene tạo styrene (depolymer hoá); (3) phản ứng <b>tăng mạch</b>: lưu hoá cao su (tạo cầu disulfide –S–S– nối các mạch), tạo nhựa rezit (bakelite) từ nhựa rezol.",
   r"<b>Điều chế</b>: <b>trùng hợp</b> là quá trình kết hợp nhiều monomer giống nhau hay tương tự nhau thành polymer; monomer phải có liên kết bội (C=C) hoặc vòng kém bền, ví dụ $\mathrm{nCH_2{=}CHCl \xrightarrow{t^\circ, p, xt} (-CH_2-CHCl-)_n}$. <b>Trùng ngưng</b> là quá trình kết hợp nhiều monomer thành polymer đồng thời giải phóng những phân tử nhỏ (như $\mathrm{H_2O}$); monomer phải có ít nhất hai nhóm chức có khả năng phản ứng, ví dụ $\mathrm{nH_2N[CH_2]_6NH_2 + nHOOC[CH_2]_4COOH \xrightarrow{t^\circ} (-NH[CH_2]_6NHCO[CH_2]_4CO-)_n + 2nH_2O}$ (nylon-6,6).",
  ], S(430, 175,
      T(10, 20, "Trùng hợp:", "t sm b", "start"),
      T(90, 20, "n CH₂=CH₂", "t sm", "start"), Ar(168, 16, 220, 16), T(228, 20, "(–CH₂–CH₂–)ₙ", "t sm", "start"),
      T(10, 44, "Trùng ngưng:", "t sm b", "start"),
      T(100, 44, "n H₂N–R–COOH → (–NH–R–CO–)ₙ + n H₂O", "t sm", "start"),
      T(70, 74, "Mạch không phân nhánh", "t sm b"),
      curve([(15, 100), (40, 92), (65, 104), (90, 94), (115, 102), (130, 96)], "s a"),
      T(215, 74, "Mạch phân nhánh", "t sm b"),
      curve([(155, 100), (185, 96), (215, 100), (245, 96), (275, 100)], "s a"),
      L(185, 96, 175, 122, "s a"), L(215, 100, 225, 126, "s a"), L(245, 96, 255, 120, "s a"),
      T(360, 74, "Mạng không gian", "t sm b"),
      *[L(300, y, 420, y, "s a") for y in (92, 112, 132)],
      *[L(x, 92, x, 132, "s") for x in (320, 350, 380, 410)],
      T(70, 150, "PE, PVC, amylose", "t sm g"), T(215, 150, "amylopectin, glycogen", "t sm g"),
      T(360, 150, "cao su lưu hoá", "t sm g"), T(360, 166, "nhựa bakelite", "t sm g"),
      cap="Hai cách tổng hợp polymer và ba kiểu cấu trúc mạch"),
  [(r"Tính hệ số polymer hoá", r"$n = \dfrac{M_{polymer}}{M_{\text{mắt xích}}}$; mắt xích của polymer trùng hợp có M bằng M monomer (PE 28, PP 42, PVC 62,5, PS 104); polymer trùng ngưng mất đi phân tử nước.",
    [(r"Một loại PVC có phân tử khối trung bình 250 000. Tính hệ số polymer hoá.", [
      r"Mắt xích $\mathrm{-CH_2-CHCl-}$ có M = 62,5.",
      r"$n = \dfrac{250\,000}{62{,}5} = 4000$.",
      r"Vậy hệ số polymer hoá của PVC là 4000."]),
     (r"Phân tử khối trung bình của một đoạn mạch nylon-6,6 là 27 346. Tính số mắt xích trong đoạn mạch đó.", [
      r"Mắt xích $\mathrm{-NH[CH_2]_6NHCO[CH_2]_4CO-}$: $\mathrm{C_{12}H_{22}N_2O_2}$, M = 226.",
      r"$n = \dfrac{27\,346}{226} = 121$.",
      r"Vậy đoạn mạch có 121 mắt xích."])]),
   (r"Xác định monomer và loại phản ứng điều chế polymer", r"Polymer mạch C chỉ có liên kết đơn từ monomer có C=C → trùng hợp; polymer có nhóm –CO–NH– hoặc –CO–O– trong mạch → trùng ngưng (cắt ở liên kết đó, thêm –H, –OH).",
    [(r"Cho các polymer: polystyrene, nylon-6,6, poly(methyl methacrylate), poly(ethylene terephthalate). Polymer nào điều chế bằng phản ứng trùng ngưng?", [
      r"Polystyrene từ styrene $\mathrm{C_6H_5CH{=}CH_2}$, PMMA từ methyl methacrylate $\mathrm{CH_2{=}C(CH_3)COOCH_3}$ → trùng hợp.",
      r"Nylon-6,6 (từ hexamethylenediamine + adipic acid) và PET (từ terephthalic acid + ethylene glycol) giải phóng $\mathrm{H_2O}$ → trùng ngưng.",
      r"Vậy nylon-6,6 và poly(ethylene terephthalate) được điều chế bằng trùng ngưng."])]),
  ]),
 U(r"Bài 13. Vật liệu polymer", [
   r"<b>Chất dẻo</b> là vật liệu polymer có tính dẻo (bị biến dạng khi chịu tác dụng của nhiệt, áp lực và giữ nguyên biến dạng khi thôi tác dụng). Một số chất dẻo: PE (túi nylon, màng bọc), PP, PVC (ống nước, vỏ dây điện), PS (hộp xốp), PMMA – thuỷ tinh hữu cơ (trong suốt, làm kính máy bay, kính ô tô): $\mathrm{nCH_2{=}C(CH_3)COOCH_3 \rightarrow [-CH_2-C(CH_3)(COOCH_3)-]_n}$; poly(phenol formaldehyde) – PPF (nhựa novolac, rezol, rezit/bakelite) làm vỏ thiết bị điện. <b>Vật liệu composite</b> gồm vật liệu nền (polymer) và vật liệu cốt (sợi thuỷ tinh, sợi carbon, bột khoáng) – nhẹ, bền, chịu nhiệt.",
   r"<b>Tơ</b> là vật liệu polymer hình sợi dài, mảnh, có độ bền nhất định. <b>Tơ thiên nhiên</b>: bông (cellulose), len (keratin), tơ tằm (fibroin). <b>Tơ bán tổng hợp</b> (tơ nhân tạo): tơ visco, tơ acetate (chế biến từ cellulose). <b>Tơ tổng hợp</b>: polyamide – nylon-6,6, capron (nylon-6) – bền, mềm, óng mượt nhưng kém bền với nhiệt, acid, kiềm; tơ nitron (olon) từ acrylonitrile $\mathrm{nCH_2{=}CHCN \rightarrow (-CH_2-CH(CN)-)_n}$ – bền, giữ nhiệt, dệt áo len; polyester (PET).",
   r"<b>Cao su</b> là vật liệu polymer có tính đàn hồi. <b>Cao su thiên nhiên</b> lấy từ mủ cây cao su, là polyisoprene $\mathrm{(-CH_2-C(CH_3){=}CH-CH_2-)_n}$ cấu hình cis. <b>Cao su tổng hợp</b>: cao su buna (từ buta-1,3-diene), buna-S (buta-1,3-diene + styrene), buna-N (buta-1,3-diene + acrylonitrile, bền với dầu mỡ), cao su chloroprene. <b>Lưu hoá cao su</b> (đun với sulfur) tạo cầu –S–S– nối các mạch thành mạng không gian → cao su bền, đàn hồi tốt, ít tan, chịu nhiệt hơn.",
   r"<b>Keo dán</b> là vật liệu có khả năng kết dính hai bề mặt vật liệu rắn mà không làm biến đổi bản chất các vật liệu đó: keo epoxy (dán kim loại, gỗ, gốm), keo poly(urea-formaldehyde) dán gỗ, hồ tinh bột, keo dán từ cao su. <b>Vấn đề môi trường</b>: rác thải nhựa khó phân huỷ, đốt tạo khí độc (PVC sinh HCl, dioxin); cần giảm sử dụng, tái sử dụng, tái chế (3R), dùng polymer phân huỷ sinh học như poly(lactic acid) – PLA.",
  ], S(430, 185,
      box(150, 6, 130, 30, "Vật liệu polymer", "s f2"),
      *[L(215, 36, x + 44, 56, "s") for x in (4, 90, 176, 262, 348)],
      box(4, 56, 80, 30, "Chất dẻo"), box(90, 56, 80, 30, "Composite"), box(176, 56, 80, 30, "Tơ"),
      box(262, 56, 80, 30, "Cao su"), box(348, 56, 78, 30, "Keo dán"),
      T(44, 106, "PE, PP, PVC", "t sm"), T(44, 122, "PS, PMMA", "t sm"), T(44, 138, "PPF", "t sm"),
      T(130, 106, "nền polymer", "t sm"), T(130, 122, "+ cốt sợi", "t sm"),
      T(216, 106, "thiên nhiên", "t sm"), T(216, 122, "bán tổng hợp", "t sm"), T(216, 138, "tổng hợp", "t sm"),
      T(302, 106, "thiên nhiên", "t sm"), T(302, 122, "buna, buna-S", "t sm"), T(302, 138, "buna-N", "t sm"),
      T(387, 106, "epoxy", "t sm"), T(387, 122, "urea-", "t sm"), T(387, 138, "formaldehyde", "t sm"),
      T(215, 172, "Lưu hoá cao su: tạo cầu –S–S– giữa các mạch", "t sm a"),
      cap="Phân loại vật liệu polymer"),
  [(r"Tính lượng monomer – polymer", r"Phản ứng trùng hợp: $m_{polymer} = m_{monomer} \cdot H$ (bảo toàn khối lượng); chuỗi điều chế nhiều giai đoạn thì nhân các hiệu suất.",
    [(r"Trùng hợp 5,6 tấn ethylene với hiệu suất 90%. Tính khối lượng polyethylene thu được.", [
      r"Phản ứng trùng hợp không giải phóng phân tử nhỏ: $m_{PE}$ (lí thuyết) $= 5{,}6$ tấn.",
      r"$m_{PE} = 5{,}6 \cdot 90\% = 5{,}04$ tấn.",
      r"Vậy thu được 5,04 tấn polyethylene."])]),
   (r"Lưu hoá cao su", r"Mỗi cầu –S–S– thay thế 2 nguyên tử H của hai mắt xích: tính % khối lượng S theo số mắt xích k ứng với một cầu disulfide: $\%S = \dfrac{64}{68k + 64 - 2} \cdot 100\%$ (mắt xích isoprene $\mathrm{C_5H_8}$ = 68).",
    [(r"Một loại cao su lưu hoá chứa 2% sulfur về khối lượng. Hỏi khoảng bao nhiêu mắt xích isoprene có một cầu disulfide –S–S–?", [
      r"Gọi k là số mắt xích ứng với 1 cầu –S–S–: phân đoạn $\mathrm{C_{5k}H_{8k-2}S_2}$ có M = 68k + 62.",
      r"$\dfrac{64}{68k + 62} = 0{,}02 \Rightarrow 68k + 62 = 3200 \Rightarrow k \approx 46$.",
      r"Vậy khoảng 46 mắt xích isoprene có một cầu disulfide."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 5 ─────────────────────────────
G12 += [
CH(r"Chương 5. Pin điện và điện phân", [
  r"Thế điện cực chuẩn $E^\circ_{\mathrm{M^{n+}/M}}$ đo so với điện cực hydrogen chuẩn ($E^\circ_{\mathrm{2H^+/H_2}} = 0$ V); $E^\circ$ càng nhỏ, kim loại có tính khử càng mạnh.",
  r"Pin Galvani: anode (−) xảy ra sự oxi hoá, cathode (+) xảy ra sự khử; $E^\circ_{pin} = E^\circ_{cathode} - E^\circ_{anode}$.",
  r"Điện phân: cathode (−) xảy ra sự khử, anode (+) xảy ra sự oxi hoá; định luật Faraday $m = \dfrac{AIt}{nF}$, $F = 96\,485$ C/mol.",
 ], [
 U(r"Bài 15. Thế điện cực và nguồn điện hoá học", [
   r"<b>Cặp oxi hoá – khử</b> của kim loại: dạng oxi hoá $\mathrm{M^{n+}}$ và dạng khử M liên hệ qua quá trình $\mathrm{M^{n+} + ne \rightleftharpoons M}$, kí hiệu $\mathrm{M^{n+}/M}$ (như $\mathrm{Cu^{2+}/Cu}$, $\mathrm{Zn^{2+}/Zn}$, $\mathrm{Fe^{3+}/Fe^{2+}}$). <b>Thế điện cực chuẩn</b> $E^\circ$ của cặp oxi hoá – khử được xác định khi nồng độ ion là 1 M, áp suất khí 1 bar, ở 25 °C, so với điện cực hydrogen chuẩn quy ước bằng 0 V.",
   r"<b>Ý nghĩa của dãy thế điện cực chuẩn</b>: $E^\circ$ càng nhỏ thì dạng khử có tính khử càng mạnh, dạng oxi hoá có tính oxi hoá càng yếu. Một số giá trị (V): $\mathrm{K^+/K}$ −2,93; $\mathrm{Na^+/Na}$ −2,71; $\mathrm{Mg^{2+}/Mg}$ −2,37; $\mathrm{Al^{3+}/Al}$ −1,66; $\mathrm{Zn^{2+}/Zn}$ −0,76; $\mathrm{Fe^{2+}/Fe}$ −0,44; $\mathrm{Ni^{2+}/Ni}$ −0,26; $\mathrm{Pb^{2+}/Pb}$ −0,13; $\mathrm{2H^+/H_2}$ 0; $\mathrm{Cu^{2+}/Cu}$ +0,34; $\mathrm{Fe^{3+}/Fe^{2+}}$ +0,77; $\mathrm{Ag^+/Ag}$ +0,80; $\mathrm{Au^{3+}/Au}$ +1,50. <b>Quy tắc</b>: chất oxi hoá mạnh hơn phản ứng với chất khử mạnh hơn, tạo chất oxi hoá và chất khử yếu hơn. Kim loại có $E^\circ < 0$ khử được $\mathrm{H^+}$ trong dung dịch acid (HCl, $\mathrm{H_2SO_4}$ loãng) giải phóng $\mathrm{H_2}$.",
   r"<b>Pin Galvani</b> (pin điện hoá) biến hoá năng thành điện năng nhờ phản ứng oxi hoá – khử tự xảy ra. Ví dụ pin Zn–Cu: điện cực Zn nhúng trong dung dịch $\mathrm{ZnSO_4}$ 1 M là <b>anode (cực âm)</b>, xảy ra sự oxi hoá $\mathrm{Zn \rightarrow Zn^{2+} + 2e}$; điện cực Cu nhúng trong dung dịch $\mathrm{CuSO_4}$ 1 M là <b>cathode (cực dương)</b>, xảy ra sự khử $\mathrm{Cu^{2+} + 2e \rightarrow Cu}$; cầu muối ($\mathrm{KNO_3}$ hoặc $\mathrm{NH_4NO_3}$) trung hoà điện tích hai dung dịch. Phản ứng: $\mathrm{Zn + Cu^{2+} \rightarrow Zn^{2+} + Cu}$; sức điện động chuẩn $E^\circ_{pin} = E^\circ_{cathode} - E^\circ_{anode} = 0{,}34 - (-0{,}76) = 1{,}10$ V. Electron đi từ anode sang cathode qua dây dẫn.",
   r"<b>Một số nguồn điện hoá học</b>: <b>acquy chì</b> (cực âm Pb, cực dương $\mathrm{PbO_2}$, dung dịch $\mathrm{H_2SO_4}$; phản ứng khi phóng điện $\mathrm{Pb + PbO_2 + 2H_2SO_4 \rightarrow 2PbSO_4 + 2H_2O}$; sạc lại được); <b>pin lithium-ion</b> (điện thoại, xe điện; nhẹ, dung lượng lớn, sạc lại được); <b>pin nhiên liệu</b> hydrogen – oxygen ($\mathrm{2H_2 + O_2 \rightarrow 2H_2O}$, sản phẩm là nước, không gây ô nhiễm); pin kiềm Zn–$\mathrm{MnO_2}$ (pin khô dùng một lần). Pin, acquy hết hạn phải thu gom đúng quy định vì chứa kim loại nặng, chất điện li độc hại.",
  ], S(430, 190,
      L(105, 22, 105, 10, "s"), L(105, 10, 325, 10, "s"), L(325, 10, 325, 22, "s"),
      C(215, 10, 10, "s f2"), T(215, 14, "V", "t sm b"),
      Ar(150, 22, 185, 22), T(165, 34, "e⁻", "t sm a"),
      P([(40, 50), (40, 150), (170, 150), (170, 50)], "s", False), P([(260, 50), (260, 150), (390, 150), (390, 50)], "s", False),
      R(41, 85, 128, 64, "s f1"), R(261, 85, 128, 64, "s f2"),
      R(98, 22, 14, 110, "s"), R(318, 22, 14, 110, "s"),
      T(70, 72, "Zn", "t b"), T(358, 72, "Cu", "t b"),
      T(70, 124, "ZnSO₄", "t sm"), T(360, 124, "CuSO₄", "t sm"),
      P([(150, 100), (150, 66), (280, 66), (280, 100)], "s", False), P([(162, 100), (162, 78), (268, 78), (268, 100)], "s", False),
      T(215, 94, "cầu muối", "t sm"),
      T(105, 168, "Anode (−): Zn → Zn²⁺ + 2e", "t sm"), T(325, 168, "Cathode (+): Cu²⁺ + 2e → Cu", "t sm"),
      T(215, 186, "E°pin = 0,34 − (−0,76) = 1,10 V", "t sm a"),
      cap="Pin Galvani Zn–Cu"),
  [(r"Tính sức điện động chuẩn của pin", r"Cặp có $E^\circ$ nhỏ hơn là anode (cực âm), cặp có $E^\circ$ lớn hơn là cathode (cực dương); $E^\circ_{pin} = E^\circ_{(+)} - E^\circ_{(-)} > 0$.",
    [(r"Tính sức điện động chuẩn của pin Galvani tạo bởi hai cặp $\mathrm{Mg^{2+}/Mg}$ (−2,37 V) và $\mathrm{Ag^+/Ag}$ (+0,80 V). Viết phản ứng xảy ra trong pin.", [
      r"Anode (−): Mg, $\mathrm{Mg \rightarrow Mg^{2+} + 2e}$; cathode (+): Ag, $\mathrm{Ag^+ + e \rightarrow Ag}$.",
      r"Phản ứng: $\mathrm{Mg + 2Ag^+ \rightarrow Mg^{2+} + 2Ag}$.",
      r"$E^\circ_{pin} = 0{,}80 - (-2{,}37) = 3{,}17$ V.",
      r"Vậy sức điện động chuẩn của pin là 3,17 V."])]),
   (r"Dự đoán chiều phản ứng oxi hoá – khử", r"So sánh $E^\circ$: phản ứng xảy ra theo chiều chất oxi hoá của cặp có $E^\circ$ lớn hơn tác dụng với chất khử của cặp có $E^\circ$ nhỏ hơn (quy tắc α).",
    [(r"Cho $E^\circ_{\mathrm{Fe^{2+}/Fe}} = -0{,}44$ V; $E^\circ_{\mathrm{Cu^{2+}/Cu}} = +0{,}34$ V; $E^\circ_{\mathrm{Fe^{3+}/Fe^{2+}}} = +0{,}77$ V. Phản ứng $\mathrm{Cu + 2Fe^{3+} \rightarrow Cu^{2+} + 2Fe^{2+}}$ có xảy ra không? Cu có tác dụng với dung dịch $\mathrm{FeSO_4}$ không?", [
      r"$E^\circ_{\mathrm{Fe^{3+}/Fe^{2+}}} = 0{,}77 > E^\circ_{\mathrm{Cu^{2+}/Cu}} = 0{,}34$ → $\mathrm{Fe^{3+}}$ oxi hoá được Cu: phản ứng xảy ra.",
      r"$E^\circ_{\mathrm{Fe^{2+}/Fe}} = -0{,}44 < 0{,}34$ → $\mathrm{Fe^{2+}}$ không oxi hoá được Cu.",
      r"Vậy Cu tan trong dung dịch $\mathrm{Fe^{3+}}$ nhưng không phản ứng với dung dịch $\mathrm{FeSO_4}$."])]),
  ]),
 U(r"Bài 16. Điện phân", [
   r"<b>Điện phân</b> là quá trình oxi hoá – khử xảy ra trên bề mặt các điện cực khi có dòng điện một chiều đi qua chất điện li nóng chảy hoặc dung dịch chất điện li (biến điện năng thành hoá năng). Trong bình điện phân: <b>cathode là cực âm</b>, xảy ra <b>sự khử</b>; <b>anode là cực dương</b>, xảy ra <b>sự oxi hoá</b> (ngược dấu so với pin Galvani nhưng cùng quy ước: anode – oxi hoá, cathode – khử).",
   r"<b>Điện phân nóng chảy</b>: dùng điều chế kim loại mạnh. $\mathrm{2NaCl \xrightarrow{đpnc} 2Na + Cl_2}$ (cathode: $\mathrm{Na^+ + e \rightarrow Na}$; anode: $\mathrm{2Cl^- \rightarrow Cl_2 + 2e}$); $\mathrm{2Al_2O_3 \xrightarrow{đpnc, cryolite} 4Al + 3O_2}$. <b>Điện phân dung dịch</b> (điện cực trơ): ở cathode, ion kim loại có $E^\circ$ lớn hơn bị khử trước ($\mathrm{Ag^+ > Cu^{2+} > H^+}$…); các ion $\mathrm{K^+, Na^+, Mg^{2+}, Al^{3+}}$ không bị khử, thay vào đó nước bị khử: $\mathrm{2H_2O + 2e \rightarrow H_2 + 2OH^-}$. Ở anode: $\mathrm{Cl^-}$ bị oxi hoá trước nước; các anion $\mathrm{SO_4^{2-}, NO_3^-}$ không bị oxi hoá, nước bị oxi hoá: $\mathrm{2H_2O \rightarrow O_2 + 4H^+ + 4e}$.",
   r"<b>Ví dụ</b>: điện phân dung dịch $\mathrm{CuSO_4}$ (điện cực trơ): $\mathrm{2CuSO_4 + 2H_2O \xrightarrow{đpdd} 2Cu + O_2 + 2H_2SO_4}$. Điện phân dung dịch NaCl có màng ngăn: $\mathrm{2NaCl + 2H_2O \xrightarrow{đpdd, m.n} 2NaOH + H_2 + Cl_2}$ (sản xuất xút – chlorine). <b>Định luật Faraday</b>: $n_e = \dfrac{It}{F}$; khối lượng chất thu được ở điện cực $m = \dfrac{AIt}{nF}$ với I (A), t (s), F = 96 485 C/mol, n là số electron trao đổi.",
   r"<b>Ứng dụng</b>: điều chế kim loại (Na, K, Mg, Ca, Al bằng điện phân nóng chảy; Cu, Zn bằng điện phân dung dịch); <b>tinh chế kim loại</b> (anode là Cu thô tan ra, Cu tinh khiết bám vào cathode); <b>mạ điện</b> (vật cần mạ làm cathode, kim loại mạ làm anode, dung dịch chứa ion kim loại mạ – mạ kẽm, mạ niken, mạ vàng); sản xuất NaOH, $\mathrm{Cl_2}$, $\mathrm{H_2}$.",
  ], S(430, 185,
      L(110, 14, 110, 40, "s"), L(110, 14, 175, 14, "s"), L(255, 14, 320, 14, "s"), L(320, 14, 320, 40, "s"),
      L(175, 4, 175, 24, "s"), L(185, 8, 185, 20, "s"), L(245, 4, 245, 24, "s"), L(255, 8, 255, 20, "s"),
      L(185, 14, 245, 14, "s d"), T(215, 44, "nguồn một chiều", "t sm g"),
      T(166, 26, "−", "t b"), T(264, 26, "+", "t b"),
      P([(60, 50), (60, 150), (370, 150), (370, 50)], "s", False), R(61, 80, 308, 69, "s f1"),
      R(102, 40, 16, 96, "s f2"), R(312, 40, 16, 96, "s f2"),
      T(90, 64, "Cathode (−)", "t sm b", "end"), T(340, 64, "Anode (+)", "t sm b", "start"),
      T(215, 142, "dung dịch CuSO₄", "t sm"),
      Ar(170, 98, 126, 98), T(178, 102, "Cu²⁺", "t sm", "start"),
      Ar(260, 120, 304, 120), T(252, 124, "SO₄²⁻, H₂O", "t sm", "end"),
      T(110, 168, "Cu²⁺ + 2e → Cu", "t sm"), T(320, 168, "2H₂O → O₂ + 4H⁺ + 4e", "t sm"),
      T(215, 184, "Cathode: sự khử — Anode: sự oxi hoá", "t sm a"),
      cap="Điện phân dung dịch CuSO₄ với điện cực trơ"),
  [(r"Áp dụng định luật Faraday", r"$n_e = \dfrac{It}{F}$; ở cathode $n_{\mathrm{M}} = \dfrac{n_e}{n}$; ở anode $n_{\mathrm{Cl_2}} = \dfrac{n_e}{2}$, $n_{\mathrm{O_2}} = \dfrac{n_e}{4}$. Đổi thời gian ra giây.",
    [(r"Điện phân dung dịch $\mathrm{CuSO_4}$ dư (điện cực trơ) với dòng điện 5 A trong 32 phút 10 giây. Tính khối lượng Cu bám vào cathode và thể tích khí (đkc) thoát ra ở anode.", [
      r"$t = 32 \cdot 60 + 10 = 1930$ s → $n_e = \dfrac{5 \cdot 1930}{96\,485} \approx 0{,}1$ mol.",
      r"Cathode: $\mathrm{Cu^{2+} + 2e \rightarrow Cu}$ → $n_{\mathrm{Cu}} = 0{,}05$ mol → $m_{\mathrm{Cu}} = 3{,}2$ g.",
      r"Anode: $\mathrm{2H_2O \rightarrow O_2 + 4H^+ + 4e}$ → $n_{\mathrm{O_2}} = 0{,}025$ mol → $V = 0{,}025 \cdot 24{,}79 \approx 0{,}62$ L.",
      r"Vậy thu được 3,2 g Cu và khoảng 0,62 L khí $\mathrm{O_2}$."])]),
   (r"Viết quá trình ở các điện cực", r"Liệt kê ion về mỗi cực; ở cathode chọn ion có tính oxi hoá mạnh nhất (ion kim loại sau Al, nếu không thì $\mathrm{H_2O}$); ở anode ưu tiên $\mathrm{Cl^-}$ rồi đến $\mathrm{H_2O}$ (với điện cực trơ).",
    [(r"Viết các quá trình ở điện cực và phương trình điện phân dung dịch $\mathrm{CuCl_2}$ bằng điện cực than chì.", [
      r"Cathode (−): $\mathrm{Cu^{2+}}$, $\mathrm{H_2O}$ → $\mathrm{Cu^{2+}}$ bị khử: $\mathrm{Cu^{2+} + 2e \rightarrow Cu}$.",
      r"Anode (+): $\mathrm{Cl^-}$, $\mathrm{H_2O}$ → $\mathrm{Cl^-}$ bị oxi hoá: $\mathrm{2Cl^- \rightarrow Cl_2 + 2e}$.",
      r"Vậy phương trình điện phân: $\mathrm{CuCl_2 \xrightarrow{đpdd} Cu + Cl_2}$."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 6 ─────────────────────────────
def cube(x, y, s, d):
    """Hình lập phương phối cảnh: mặt trước góc trên trái (x, y), cạnh s, độ lệch sau d. Trả về (hình, 8 đỉnh)."""
    F = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    B = [(px + d, py - d) for px, py in F]
    out = P(F, "s thin") + P(B, "s d") + "".join(L(F[i][0], F[i][1], B[i][0], B[i][1], "s thin") for i in range(4))
    return out, F + B

def bcc(x, y, s=60, d=24):
    g, V = cube(x, y, s, d)
    cx = sum(p[0] for p in V) / 8; cy = sum(p[1] for p in V) / 8
    return g + "".join(C(px, py, 5, "s f1") for px, py in V) + C(cx, cy, 6, "s f2")

def fcc(x, y, s=60, d=24):
    g, V = cube(x, y, s, d)
    F, B = V[:4], V[4:]
    faces = [F, B, [F[0], F[1], B[1], B[0]], [F[3], F[2], B[2], B[3]], [F[0], F[3], B[3], B[0]], [F[1], F[2], B[2], B[1]]]
    cs = [(sum(p[0] for p in q) / 4, sum(p[1] for p in q) / 4) for q in faces]
    return g + "".join(C(px, py, 5, "s f1") for px, py in V) + "".join(C(px, py, 5, "s f2") for px, py in cs)

def hcp(cx, y, r=32, h=60):
    top = [(cx + r * math.cos(math.radians(60 * k)), y + 0.35 * r * math.sin(math.radians(60 * k))) for k in range(6)]
    bot = [(px, py + h) for px, py in top]
    out = P(top, "s thin") + P(bot, "s thin") + "".join(L(top[k][0], top[k][1], bot[k][0], bot[k][1], "s thin") for k in (0, 2, 3, 4, 5))
    out += "".join(C(px, py, 4.5, "s f1") for px, py in top + bot) + C(cx, y, 4.5, "s f1") + C(cx, y + h, 4.5, "s f1")
    out += C(cx - 10, y + h / 2, 5, "s f2") + C(cx + 12, y + h / 2 - 4, 5, "s f2") + C(cx + 2, y + h / 2 + 8, 5, "s f2")
    return out

G12 += [
CH(r"Chương 6. Đại cương về kim loại", [
  r"Kim loại có liên kết kim loại (ion dương ở nút mạng và electron hoá trị tự do); ba kiểu mạng phổ biến: lập phương tâm khối, lập phương tâm mặt, lục phương.",
  r"Electron tự do gây ra tính dẻo, dẫn điện, dẫn nhiệt và ánh kim; tính chất hoá học chung là tính khử $\mathrm{M \rightarrow M^{n+} + ne}$.",
  r"Tách kim loại: nhiệt luyện, thuỷ luyện, điện phân; hợp kim có tính chất khác kim loại thành phần.",
  r"Ăn mòn điện hoá cần: hai điện cực khác bản chất, tiếp xúc nhau, cùng nhúng trong dung dịch chất điện li; chống ăn mòn bằng phủ bề mặt hoặc điện hoá (kim loại hi sinh).",
 ], [
 U(r"Bài 18. Cấu tạo và liên kết trong tinh thể kim loại", [
   r"<b>Vị trí</b>: trong bảng tuần hoàn, kim loại gồm các nguyên tố nhóm IA (trừ H), IIA, IIIA (trừ B) và một phần nhóm IVA, VA, VIA; các nguyên tố nhóm B (kim loại chuyển tiếp), họ lanthanide và actinide. Khoảng 80% số nguyên tố đã biết là kim loại. <b>Cấu tạo nguyên tử</b>: nguyên tử kim loại thường có ít electron lớp ngoài cùng (1, 2 hoặc 3 electron), bán kính nguyên tử tương đối lớn và độ âm điện nhỏ so với phi kim cùng chu kì nên dễ nhường electron.",
   r"<b>Liên kết kim loại</b> là liên kết được hình thành do lực hút tĩnh điện giữa các electron hoá trị tự do với các ion dương kim loại ở các nút mạng tinh thể. Các electron hoá trị tách khỏi nguyên tử, chuyển động tự do trong toàn bộ mạng tinh thể (“biển electron”). Liên kết kim loại khác liên kết ion (không có sự cho nhận electron giữa hai nguyên tử xác định) và khác liên kết cộng hoá trị (electron dùng chung của cả tinh thể).",
   r"<b>Cấu tạo tinh thể</b>: ở điều kiện thường, các kim loại (trừ thuỷ ngân) ở thể rắn và có cấu tạo tinh thể. Ba kiểu mạng phổ biến: <b>lập phương tâm khối</b> (độ đặc khít 68%; Na, K, Ba, Cr, Fe ở nhiệt độ thường); <b>lập phương tâm mặt</b> (74%; Al, Cu, Ag, Au, Ni, Ca); <b>lục phương</b> (74%; Mg, Zn, Be, Ti). Độ đặc khít là phần trăm thể tích không gian do các nguyên tử chiếm trong tinh thể.",
  ], S(430, 160,
      bcc(30, 50), fcc(170, 50), hcp(350, 46),
      T(72, 140, "lập phương tâm khối", "t sm b"), T(72, 156, "68% — Na, K, Fe, Cr", "t sm"),
      T(212, 140, "lập phương tâm mặt", "t sm b"), T(212, 156, "74% — Al, Cu, Ag, Au", "t sm"),
      T(350, 140, "lục phương", "t sm b"), T(350, 156, "74% — Mg, Zn, Be", "t sm"),
      T(215, 16, "ion dương ở nút mạng + electron tự do = liên kết kim loại", "t sm a"),
      cap="Ba kiểu mạng tinh thể kim loại phổ biến"),
  [(r"Xác định vị trí và cấu hình electron của kim loại", r"Viết cấu hình electron; số lớp = chu kì; nguyên tố s, p: số electron lớp ngoài cùng = số thứ tự nhóm A; kim loại thường có 1–3 electron lớp ngoài cùng.",
    [(r"Viết cấu hình electron và xác định vị trí của Na (Z = 11), Mg (Z = 12), Al (Z = 13). Cho biết ion mà mỗi nguyên tử dễ tạo thành.", [
      r"Na: $1s^2 2s^2 2p^6 3s^1$ – chu kì 3, nhóm IA → dễ tạo $\mathrm{Na^+}$.",
      r"Mg: $1s^2 2s^2 2p^6 3s^2$ – chu kì 3, nhóm IIA → $\mathrm{Mg^{2+}}$; Al: $1s^2 2s^2 2p^6 3s^2 3p^1$ – chu kì 3, nhóm IIIA → $\mathrm{Al^{3+}}$.",
      r"Vậy ba nguyên tố cùng chu kì 3, lần lượt nhường 1, 2, 3 electron tạo ion có cấu hình khí hiếm Ne."])]),
   (r"Tính toán về tinh thể kim loại", r"Thể tích mol nguyên tử: $V_{mol} = \dfrac{M}{D}$; thể tích thật các nguyên tử = độ đặc khít × $V_{mol}$; một nguyên tử: $V_1 = \dfrac{V}{N_A}$, $r = \sqrt[3]{\dfrac{3V_1}{4\pi}}$.",
    [(r"Iron (mạng lập phương tâm khối, độ đặc khít 68%) có khối lượng riêng 7,87 g/cm³, M = 56. Tính bán kính gần đúng của nguyên tử Fe.", [
      r"Thể tích 1 mol tinh thể: $\dfrac{56}{7{,}87} \approx 7{,}116$ cm³; thể tích nguyên tử chiếm: $7{,}116 \cdot 0{,}68 \approx 4{,}839$ cm³.",
      r"$V_1 = \dfrac{4{,}839}{6{,}022 \cdot 10^{23}} \approx 8{,}04 \cdot 10^{-24}$ cm³.",
      r"$r = \sqrt[3]{\dfrac{3 \cdot 8{,}04 \cdot 10^{-24}}{4\pi}} \approx 1{,}24 \cdot 10^{-8}$ cm.",
      r"Vậy bán kính nguyên tử Fe khoảng 0,124 nm."])]),
  ]),
 U(r"Bài 19. Tính chất vật lí và tính chất hoá học của kim loại", [
   r"<b>Tính chất vật lí chung</b>: tính dẻo, tính dẫn điện, tính dẫn nhiệt, ánh kim – đều do các <b>electron tự do</b> trong mạng tinh thể gây ra. Dẫn điện tốt nhất: Ag &gt; Cu &gt; Au &gt; Al &gt; Fe; dẻo nhất: Au. <b>Tính chất riêng</b>: khối lượng riêng (nhẹ nhất Li 0,53 g/cm³, nặng nhất Os 22,6 g/cm³; kim loại nhẹ có D &lt; 5 g/cm³), nhiệt độ nóng chảy (thấp nhất Hg −39 °C, cao nhất W 3410 °C), độ cứng (mềm nhất nhóm IA cắt được bằng dao, cứng nhất Cr).",
   r"<b>Tính chất hoá học chung là tính khử</b>: $\mathrm{M \rightarrow M^{n+} + ne}$. (1) Tác dụng với phi kim: $\mathrm{2Fe + 3Cl_2 \xrightarrow{t^\circ} 2FeCl_3}$; $\mathrm{4Al + 3O_2 \xrightarrow{t^\circ} 2Al_2O_3}$; $\mathrm{Fe + S \xrightarrow{t^\circ} FeS}$; $\mathrm{Hg + S \rightarrow HgS}$ (ở nhiệt độ thường – dùng S thu gom Hg rơi vãi). (2) Tác dụng với nước: kim loại nhóm IA và Ca, Sr, Ba khử nước ở nhiệt độ thường: $\mathrm{2Na + 2H_2O \rightarrow 2NaOH + H_2}$; Fe, Zn khử hơi nước ở nhiệt độ cao.",
   r"(3) Tác dụng với acid: kim loại đứng trước H trong dãy điện hoá khử $\mathrm{H^+}$ của HCl, $\mathrm{H_2SO_4}$ loãng: $\mathrm{Fe + 2HCl \rightarrow FeCl_2 + H_2}$. Với $\mathrm{HNO_3}$, $\mathrm{H_2SO_4}$ đặc (có tính oxi hoá mạnh), hầu hết kim loại (trừ Au, Pt) bị oxi hoá lên số oxi hoá cao: $\mathrm{Cu + 2H_2SO_4\,(đặc) \xrightarrow{t^\circ} CuSO_4 + SO_2 + 2H_2O}$; $\mathrm{3Cu + 8HNO_3\,(loãng) \rightarrow 3Cu(NO_3)_2 + 2NO + 4H_2O}$. Al, Fe, Cr bị <b>thụ động</b> trong $\mathrm{HNO_3}$ và $\mathrm{H_2SO_4}$ đặc, nguội.",
   r"(4) Tác dụng với dung dịch muối: kim loại có tính khử mạnh hơn (không tan trong nước) đẩy kim loại yếu hơn ra khỏi dung dịch muối: $\mathrm{Fe + CuSO_4 \rightarrow FeSO_4 + Cu}$; $\mathrm{Cu + 2AgNO_3 \rightarrow Cu(NO_3)_2 + 2Ag}$. Lưu ý: Na, K, Ca, Ba cho vào dung dịch muối sẽ phản ứng với nước trước: $\mathrm{2Na + 2H_2O + CuSO_4 \rightarrow Cu(OH)_2 + Na_2SO_4 + H_2}$. <b>Dãy hoạt động hoá học</b>: K, Na, Ba, Ca, Mg, Al, Zn, Fe, Ni, Sn, Pb, H, Cu, Hg, Ag, Pt, Au.",
  ], S(430, 120,
      T(215, 16, "Thế điện cực chuẩn E° (V) — tính khử của kim loại giảm dần →", "t sm b"),
      Ar(20, 60, 418, 60, "s"),
      *[L(x, 55, x, 65, "s") for x in (40, 95, 150, 205, 255, 300, 345, 395)],
      *[T(x, 48, n, "t sm b") for x, n in zip((40, 95, 150, 205, 255, 300, 345, 395), ("K", "Na", "Mg", "Al", "Zn", "Fe", "H₂", "Cu"))],
      *[T(x, 82, v, "t sm") for x, v in zip((40, 95, 150, 205, 255, 300, 345, 395), ("−2,93", "−2,71", "−2,37", "−1,66", "−0,76", "−0,44", "0", "+0,34"))],
      L(322, 92, 322, 110, "s d"),
      T(316, 106, "khử được H⁺ (acid loãng) → H₂", "t sm a", "end"), T(328, 106, "không", "t sm g", "start"),
      cap="Vị trí một số kim loại trong dãy thế điện cực chuẩn"),
  [(r"Kim loại tác dụng với acid giải phóng hydrogen", r"$n_{\mathrm{H_2}} = \dfrac{1}{2}\sum(\text{hoá trị} \times n_{KL})$; với HCl: $m_{\text{muối}} = m_{KL} + 71\,n_{\mathrm{H_2}}$; với $\mathrm{H_2SO_4}$: $m_{\text{muối}} = m_{KL} + 96\,n_{\mathrm{H_2}}$.",
    [(r"Hoà tan hoàn toàn 7,8 g hỗn hợp Mg và Al bằng dung dịch HCl dư thu được 9,916 L khí $\mathrm{H_2}$ (đkc). Tính khối lượng mỗi kim loại và khối lượng muối.", [
      r"$n_{\mathrm{H_2}} = \dfrac{9{,}916}{24{,}79} = 0{,}4$ mol. Gọi x, y là số mol Mg, Al: $24x + 27y = 7{,}8$; $x + 1{,}5y = 0{,}4$.",
      r"Giải hệ: $x = 0{,}1$; $y = 0{,}2$ → $m_{\mathrm{Mg}} = 2{,}4$ g; $m_{\mathrm{Al}} = 5{,}4$ g.",
      r"$m_{\text{muối}} = 7{,}8 + 71 \cdot 0{,}4 = 36{,}2$ g.",
      r"Vậy hỗn hợp có 2,4 g Mg, 5,4 g Al; khối lượng muối là 36,2 g."])]),
   (r"Kim loại tác dụng với dung dịch muối", r"Viết phương trình theo dãy điện hoá; khối lượng thanh kim loại thay đổi: $\Delta m = m_{\text{KL bám vào}} - m_{\text{KL tan ra}}$.",
    [(r"Nhúng một thanh sắt vào dung dịch $\mathrm{CuSO_4}$; sau một thời gian lấy ra, khối lượng thanh sắt tăng 0,8 g. Tính khối lượng Cu bám vào thanh sắt.", [
      r"$\mathrm{Fe + CuSO_4 \rightarrow FeSO_4 + Cu}$: cứ 1 mol Fe tan (56 g) thì 1 mol Cu bám vào (64 g), khối lượng tăng 8 g.",
      r"Khối lượng tăng 0,8 g → $n_{\mathrm{Cu}} = \dfrac{0{,}8}{8} = 0{,}1$ mol → $m_{\mathrm{Cu}} = 6{,}4$ g.",
      r"Vậy có 6,4 g Cu bám vào thanh sắt."])]),
  ]),
 U(r"Bài 20. Kim loại trong tự nhiên và phương pháp tách kim loại", [
   r"<b>Trạng thái tự nhiên</b>: một số kim loại kém hoạt động như Au, Pt, Ag tồn tại ở dạng đơn chất; hầu hết kim loại tồn tại ở dạng hợp chất (oxide, sulfide, carbonate, muối chloride…) trong các <b>quặng</b>: bauxite ($\mathrm{Al_2O_3 \cdot 2H_2O}$), hematite ($\mathrm{Fe_2O_3}$), magnetite ($\mathrm{Fe_3O_4}$), pyrite ($\mathrm{FeS_2}$), chalcopyrite ($\mathrm{CuFeS_2}$), sphalerite (ZnS), dolomite ($\mathrm{CaCO_3 \cdot MgCO_3}$), muối mỏ NaCl. Nguyên tắc tách kim loại: <b>khử ion kim loại</b> trong hợp chất thành nguyên tử: $\mathrm{M^{n+} + ne \rightarrow M}$.",
   r"<b>Phương pháp nhiệt luyện</b>: dùng chất khử (C, CO, $\mathrm{H_2}$, Al) khử oxide kim loại ở nhiệt độ cao; áp dụng cho kim loại hoạt động trung bình và yếu (Zn, Fe, Sn, Pb, Cu…): $\mathrm{Fe_2O_3 + 3CO \xrightarrow{t^\circ} 2Fe + 3CO_2}$; $\mathrm{Cr_2O_3 + 2Al \xrightarrow{t^\circ} 2Cr + Al_2O_3}$. Với quặng sulfide cần đốt trước để chuyển thành oxide: $\mathrm{2ZnS + 3O_2 \xrightarrow{t^\circ} 2ZnO + 2SO_2}$; $\mathrm{ZnO + C \xrightarrow{t^\circ} Zn + CO}$.",
   r"<b>Phương pháp thuỷ luyện</b>: hoà tan quặng bằng dung dịch thích hợp (acid, NaCN…) rồi dùng kim loại mạnh hơn khử ion kim loại trong dung dịch: $\mathrm{Fe + CuSO_4 \rightarrow FeSO_4 + Cu}$; $\mathrm{Zn + 2[Ag(CN)_2]^- \rightarrow [Zn(CN)_4]^{2-} + 2Ag}$ – dùng cho kim loại kém hoạt động (Cu, Ag, Au). <b>Phương pháp điện phân</b>: điện phân nóng chảy để tách kim loại mạnh (Na, K, Mg, Ca, Al): $\mathrm{MgCl_2 \xrightarrow{đpnc} Mg + Cl_2}$; điện phân dung dịch để tách kim loại trung bình, yếu (Zn, Cu) với độ tinh khiết cao.",
   r"<b>Tái chế kim loại</b>: thu gom, phân loại phế liệu → xử lí sơ bộ → nấu chảy → tinh chế → đúc thành sản phẩm. Tái chế giúp tiết kiệm tài nguyên quặng, năng lượng (tái chế nhôm tiết kiệm khoảng 95% năng lượng so với sản xuất từ quặng), giảm phát thải và rác thải.",
  ], S(430, 160,
      box(140, 6, 150, 30, "Ion Mⁿ⁺ + ne → M", "s f2"),
      L(215, 36, 72, 54, "s"), L(215, 36, 215, 54, "s"), L(215, 36, 358, 54, "s"),
      box(10, 54, 125, 34, ["Nhiệt luyện", "C, CO, H₂, Al, t°"]),
      box(152, 54, 126, 34, ["Thuỷ luyện", "KL mạnh khử ion"]),
      box(295, 54, 125, 34, ["Điện phân", "nóng chảy / dd"]),
      T(72, 108, "Zn, Fe, Sn, Pb, Cu", "t sm"), T(72, 124, "Fe₂O₃ + 3CO →", "t sm"), T(72, 140, "2Fe + 3CO₂", "t sm"),
      T(215, 108, "Cu, Ag, Au", "t sm"), T(215, 124, "Fe + CuSO₄ →", "t sm"), T(215, 140, "FeSO₄ + Cu", "t sm"),
      T(358, 108, "Na, K, Mg, Ca, Al", "t sm"), T(358, 124, "2Al₂O₃ (đpnc) →", "t sm"), T(358, 140, "4Al + 3O₂", "t sm"),
      cap="Ba phương pháp tách kim loại"),
  [(r"Chọn phương pháp tách kim loại", r"Kim loại mạnh (K → Al): điện phân nóng chảy; kim loại trung bình (Zn → Pb): nhiệt luyện hoặc điện phân dung dịch; kim loại yếu (Cu, Ag, Au): thuỷ luyện, nhiệt luyện, điện phân dung dịch.",
    [(r"Có thể dùng CO để khử những oxide nào sau đây thành kim loại ở nhiệt độ cao: $\mathrm{Al_2O_3}$, MgO, CuO, $\mathrm{Fe_3O_4}$? Viết phương trình.", [
      r"CO chỉ khử được oxide của kim loại đứng sau Al trong dãy hoạt động: CuO, $\mathrm{Fe_3O_4}$.",
      r"$\mathrm{CuO + CO \xrightarrow{t^\circ} Cu + CO_2}$; $\mathrm{Fe_3O_4 + 4CO \xrightarrow{t^\circ} 3Fe + 4CO_2}$.",
      r"Vậy CO khử được CuO và $\mathrm{Fe_3O_4}$; không khử được $\mathrm{Al_2O_3}$, MgO."])]),
   (r"Tính lượng quặng, kim loại thu được", r"Tính khối lượng chất chính trong quặng (× % tinh khiết), theo phương trình hoặc tỉ lệ khối lượng nguyên tố, rồi nhân hiệu suất.",
    [(r"Tính khối lượng gang chứa 95% Fe sản xuất được từ 1 tấn quặng hematite chứa 80% $\mathrm{Fe_2O_3}$, biết hiệu suất cả quá trình là 90%.", [
      r"$m_{\mathrm{Fe_2O_3}} = 0{,}8$ tấn; trong 160 g $\mathrm{Fe_2O_3}$ có 112 g Fe → $m_{\mathrm{Fe}} = 0{,}8 \cdot \dfrac{112}{160} = 0{,}56$ tấn (lí thuyết).",
      r"Thực tế: $m_{\mathrm{Fe}} = 0{,}56 \cdot 0{,}9 = 0{,}504$ tấn.",
      r"$m_{gang} = \dfrac{0{,}504}{0{,}95} \approx 0{,}5305$ tấn.",
      r"Vậy thu được khoảng 530,5 kg gang."])]),
  ]),
 U(r"Bài 21. Hợp kim", [
   r"<b>Khái niệm</b>: hợp kim là vật liệu kim loại có chứa một kim loại cơ bản và một số kim loại hoặc phi kim khác. Ví dụ: thép là hợp kim của Fe với C (0,01–2%) và một số nguyên tố khác; gang chứa 2–5% C; duralumin là hợp kim của Al với Cu (khoảng 4%), Mg, Mn, Si.",
   r"<b>Tính chất</b>: hợp kim có tính chất hoá học tương tự các kim loại thành phần, nhưng tính chất vật lí và cơ học khác nhiều: hợp kim thường <b>cứng hơn, giòn hơn</b>, nhiệt độ nóng chảy thấp hơn và dẫn điện, dẫn nhiệt kém hơn kim loại nguyên chất (do có sự xen kẽ các nguyên tử khác làm mạng tinh thể biến dạng, giảm mật độ electron tự do). Một số hợp kim khó bị ăn mòn (thép không gỉ, inox chứa Cr, Ni).",
   r"<b>Ứng dụng</b>: thép (xây dựng, chế tạo máy, đường ray); thép không gỉ Fe–Cr–Ni (dụng cụ nhà bếp, y tế); duralumin nhẹ, bền (vỏ máy bay, ô tô, khung xe đạp); hợp kim Al–Si (silumin) đúc chi tiết máy; đồng thau Cu–Zn (chi tiết máy, nhạc cụ), đồng thiếc (bronze, Cu–Sn: tượng, chuông, trống đồng); vàng tây (Au–Ag–Cu) làm trang sức; hợp kim Sn–Pb làm thiếc hàn; hợp kim W–Co rất cứng làm mũi khoan, dao cắt.",
  ], S(430, 175,
      table(10, 6, [["Hợp kim", "Thành phần chính", "Ứng dụng"],
                    ["Gang", "Fe, C (2–5%)", "đúc bệ máy, luyện thép"],
                    ["Thép", "Fe, C (0,01–2%)", "xây dựng, chế tạo máy"],
                    ["Thép không gỉ", "Fe, Cr, Ni", "dụng cụ bếp, y tế"],
                    ["Duralumin", "Al, Cu, Mg, Mn", "vỏ máy bay, ô tô"],
                    ["Đồng thau", "Cu, Zn", "chi tiết máy, nhạc cụ"],
                    ["Đồng thiếc", "Cu, Sn", "tượng, chuông, trống"]], [110, 130, 170], 23),
      cap="Thành phần và ứng dụng của một số hợp kim"),
  [(r"Xác định thành phần hợp kim", r"Cho hợp kim tác dụng với chất chỉ phản ứng với một thành phần (acid loãng, kiềm…); lập phương trình theo số mol khí hoặc khối lượng chất rắn còn lại.",
    [(r"Cho 10 g hợp kim Cu–Zn (đồng thau) vào dung dịch HCl dư, thu được 1,2395 L khí $\mathrm{H_2}$ (đkc). Tính phần trăm khối lượng Zn trong hợp kim.", [
      r"Cu không phản ứng với HCl; $\mathrm{Zn + 2HCl \rightarrow ZnCl_2 + H_2}$.",
      r"$n_{\mathrm{Zn}} = n_{\mathrm{H_2}} = \dfrac{1{,}2395}{24{,}79} = 0{,}05$ mol → $m_{\mathrm{Zn}} = 3{,}25$ g.",
      r"$\%m_{\mathrm{Zn}} = \dfrac{3{,}25}{10} \cdot 100\% = 32{,}5\%$.",
      r"Vậy hợp kim chứa 32,5% Zn về khối lượng."]),
     (r"Một hợp kim Al – Cu nặng 5 g tác dụng với dung dịch NaOH dư thu được 3,7185 L $\mathrm{H_2}$ (đkc). Tính phần trăm khối lượng Cu.", [
      r"Chỉ Al phản ứng: $\mathrm{2Al + 2NaOH + 6H_2O \rightarrow 2Na[Al(OH)_4] + 3H_2}$; $n_{\mathrm{H_2}} = 0{,}15$ mol.",
      r"$n_{\mathrm{Al}} = 0{,}1$ mol → $m_{\mathrm{Al}} = 2{,}7$ g → $m_{\mathrm{Cu}} = 2{,}3$ g.",
      r"Vậy hợp kim chứa 46% Cu về khối lượng."])]),
  ]),
 U(r"Bài 22. Sự ăn mòn kim loại", [
   r"<b>Khái niệm</b>: ăn mòn kim loại là sự phá huỷ kim loại hoặc hợp kim do tác dụng của các chất trong môi trường: $\mathrm{M \rightarrow M^{n+} + ne}$ (kim loại bị oxi hoá). <b>Ăn mòn hoá học</b> là quá trình oxi hoá – khử trong đó electron của kim loại chuyển trực tiếp đến chất oxi hoá trong môi trường, không phát sinh dòng điện (thường gặp ở thiết bị lò đốt, chi tiết động cơ tiếp xúc khí $\mathrm{O_2}$, $\mathrm{Cl_2}$, hơi nước ở nhiệt độ cao): $\mathrm{3Fe + 2O_2 \xrightarrow{t^\circ} Fe_3O_4}$.",
   r"<b>Ăn mòn điện hoá</b> là quá trình oxi hoá – khử trong đó kim loại bị ăn mòn do tác dụng của dung dịch chất điện li, tạo nên dòng electron chuyển dời từ cực âm đến cực dương. <b>Điều kiện</b>: (1) các điện cực khác nhau về bản chất (hai kim loại khác nhau, kim loại – phi kim, kim loại – hợp chất); (2) các điện cực tiếp xúc trực tiếp hoặc gián tiếp qua dây dẫn; (3) cùng tiếp xúc với dung dịch chất điện li. Thiếu một trong ba điều kiện thì không xảy ra ăn mòn điện hoá.",
   r"<b>Ăn mòn gang, thép trong không khí ẩm</b>: Fe là cực âm (anode): $\mathrm{Fe \rightarrow Fe^{2+} + 2e}$; C là cực dương (cathode): $\mathrm{O_2 + 2H_2O + 4e \rightarrow 4OH^-}$. Tiếp theo $\mathrm{Fe^{2+}}$ kết hợp $\mathrm{OH^-}$ tạo $\mathrm{Fe(OH)_2}$, bị oxi hoá thành $\mathrm{Fe(OH)_3}$, rồi chuyển thành gỉ sắt $\mathrm{Fe_2O_3 \cdot nH_2O}$. Kim loại mạnh hơn (cực âm) là kim loại bị ăn mòn; ăn mòn điện hoá xảy ra nhanh hơn ăn mòn hoá học.",
   r"<b>Chống ăn mòn</b>: (1) <b>phương pháp bảo vệ bề mặt</b>: phủ lên bề mặt kim loại lớp sơn, dầu mỡ, chất dẻo hoặc mạ bằng kim loại khác (sắt tây là sắt mạ thiếc, tôn là sắt mạ kẽm); (2) <b>phương pháp điện hoá</b>: nối kim loại cần bảo vệ với kim loại mạnh hơn (kim loại “hi sinh”) – gắn khối Zn vào vỏ tàu biển bằng thép, ống dẫn nước, khí bằng thép nối với Mg hoặc Zn; khi đó Zn là cực âm bị ăn mòn, thép là cực dương được bảo vệ. Ngoài ra có thể dùng hợp kim chống gỉ, chất ức chế ăn mòn.",
  ], S(430, 170,
      R(20, 120, 390, 30, "s f2"), T(215, 140, "thép (Fe chứa C)", "t sm b"),
      P([(60, 120), (90, 70), (140, 56), (215, 50), (290, 56), (340, 70), (370, 120)], "s", False),
      T(215, 72, "giọt nước (dung dịch điện li)", "t sm"),
      R(240, 106, 34, 14, "s f1"), T(257, 102, "C (+)", "t sm", "middle"),
      T(140, 96, "O₂", "t sm b"), Ar(140, 100, 245, 104, "s d"),
      Ar(110, 118, 70, 92), T(74, 86, "Fe²⁺", "t sm", "end"),
      T(110, 165, "Anode Fe (−): Fe → Fe²⁺ + 2e", "t sm"),
      T(320, 165, "Cathode C (+): O₂ + 2H₂O + 4e → 4OH⁻", "t sm"),
      T(390, 40, "gỉ: Fe₂O₃·nH₂O", "t sm a", "end"),
      cap="Ăn mòn điện hoá thép trong không khí ẩm"),
  [(r"Xác định kim loại bị ăn mòn điện hoá", r"Kiểm tra đủ 3 điều kiện; kim loại có tính khử mạnh hơn (E° nhỏ hơn) là cực âm và bị ăn mòn; kim loại yếu hơn (hoặc C) là cực dương được bảo vệ.",
    [(r"Để các vật sau trong không khí ẩm: (a) tôn (sắt tráng kẽm) bị xước sâu đến lớp sắt; (b) sắt tây (sắt tráng thiếc) bị xước sâu. Kim loại nào bị ăn mòn trước trong mỗi trường hợp?", [
      r"(a) Zn có tính khử mạnh hơn Fe → Zn là cực âm, bị ăn mòn; Fe là cực dương được bảo vệ.",
      r"(b) Fe có tính khử mạnh hơn Sn → Fe là cực âm, bị ăn mòn nhanh tại vết xước.",
      r"Vậy tôn bị xước thì kẽm bị ăn mòn (sắt vẫn được bảo vệ), sắt tây bị xước thì sắt bị ăn mòn."]),
     (r"Nhúng thanh Zn vào dung dịch HCl, sau đó nhỏ thêm vài giọt dung dịch $\mathrm{CuSO_4}$. Nêu và giải thích hiện tượng.", [
      r"Ban đầu Zn tan, khí $\mathrm{H_2}$ thoát ra chậm (ăn mòn hoá học): $\mathrm{Zn + 2HCl \rightarrow ZnCl_2 + H_2}$.",
      r"Thêm $\mathrm{CuSO_4}$: $\mathrm{Zn + Cu^{2+} \rightarrow Zn^{2+} + Cu}$; Cu bám lên Zn tạo cặp điện cực Zn–Cu trong dung dịch điện li → ăn mòn điện hoá: Zn (−) tan nhanh, $\mathrm{H_2}$ thoát ra mạnh ở bề mặt Cu (+).",
      r"Vậy sau khi thêm $\mathrm{CuSO_4}$, khí thoát ra nhanh hơn do xảy ra ăn mòn điện hoá."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 7 ─────────────────────────────
G12 += [
CH(r"Chương 7. Nguyên tố nhóm IA và nhóm IIA", [
  r"Kim loại nhóm IA ($ns^1$) có tính khử rất mạnh, tăng dần từ Li đến Cs; nhiệt độ nóng chảy thấp, mềm, nhẹ; khử nước mãnh liệt ở nhiệt độ thường; nhận biết qua màu ngọn lửa.",
  r"NaCl, $\mathrm{NaHCO_3}$, $\mathrm{Na_2CO_3}$ là hợp chất quan trọng; phương pháp Solvay sản xuất soda.",
  r"Kim loại nhóm IIA ($ns^2$) có tính khử mạnh; độ tan của hydroxide tăng, của sulfate giảm từ Mg đến Ba; muối carbonate bị nhiệt phân.",
  r"Nước cứng chứa nhiều $\mathrm{Ca^{2+}, Mg^{2+}}$; làm mềm bằng cách đun sôi (nước cứng tạm thời), dùng $\mathrm{Na_2CO_3}$, $\mathrm{Na_3PO_4}$ hoặc trao đổi ion.",
 ], [
 U(r"Bài 24. Nguyên tố nhóm IA", [
   r"<b>Vị trí, cấu tạo</b>: nhóm IA gồm các kim loại kiềm Li, Na, K, Rb, Cs (và Fr phóng xạ); cấu hình electron lớp ngoài cùng $ns^1$, dễ nhường 1 electron tạo ion $\mathrm{M^+}$, số oxi hoá +1 trong hợp chất. Trong tự nhiên chỉ tồn tại ở dạng hợp chất (NaCl trong nước biển, muối mỏ; KCl trong quặng sylvinite). Tinh thể mạng lập phương tâm khối, liên kết kim loại yếu.",
   r"<b>Tính chất vật lí</b>: màu trắng bạc, ánh kim; <b>mềm</b> (cắt được bằng dao), <b>nhẹ</b> (Li, Na, K nhẹ hơn nước), nhiệt độ nóng chảy và nhiệt độ sôi thấp, giảm dần từ Li đến Cs (Li 181 °C, Na 98 °C, K 63 °C, Rb 39 °C, Cs 28 °C). <b>Màu ngọn lửa</b>: Li đỏ tía, Na vàng, K tím nhạt, Rb tím hồng, Cs xanh da trời.",
   r"<b>Tính chất hoá học</b>: tính khử rất mạnh, tăng từ Li đến Cs ($E^\circ$ rất âm). Tác dụng với nước ở nhiệt độ thường, giải phóng $\mathrm{H_2}$ và tạo dung dịch kiềm: $\mathrm{2Na + 2H_2O \rightarrow 2NaOH + H_2}$ (K phản ứng mãnh liệt, có thể gây cháy nổ). Tác dụng với chlorine: $\mathrm{2Na + Cl_2 \rightarrow 2NaCl}$; với oxygen: $\mathrm{4Na + O_2 \rightarrow 2Na_2O}$ (Na cháy trong $\mathrm{O_2}$ dư tạo $\mathrm{Na_2O_2}$). <b>Bảo quản</b> kim loại kiềm bằng cách ngâm trong dầu hoả. <b>Điều chế</b>: điện phân nóng chảy muối halide: $\mathrm{2NaCl \xrightarrow{đpnc} 2Na + Cl_2}$.",
   r"<b>Hợp chất quan trọng</b>: <b>NaCl</b> (muối ăn, nguyên liệu sản xuất NaOH, $\mathrm{Cl_2}$, nước Javel). <b>$\mathrm{NaHCO_3}$</b> (baking soda) kém bền nhiệt: $\mathrm{2NaHCO_3 \xrightarrow{t^\circ} Na_2CO_3 + CO_2 + H_2O}$, lưỡng tính, dùng làm bột nở, thuốc giảm đau dạ dày. <b>$\mathrm{Na_2CO_3}$</b> (soda) bền nhiệt, dung dịch có tính base, dùng sản xuất thuỷ tinh, xà phòng, làm mềm nước. <b>Phương pháp Solvay</b>: $\mathrm{NaCl + NH_3 + CO_2 + H_2O \rightarrow NaHCO_3\downarrow + NH_4Cl}$, sau đó nhiệt phân $\mathrm{NaHCO_3}$ thu $\mathrm{Na_2CO_3}$; $\mathrm{NH_3}$ và $\mathrm{CO_2}$ được thu hồi, tái sử dụng.",
  ], S(430, 175,
      T(130, 14, "Nhiệt độ nóng chảy (°C)", "t sm b"),
      bars(20, 140, 230, 100, [181, 98, 63, 39, 28], ["Li", "Na", "K", "Rb", "Cs"], 190, "s f1", 12),
      T(135, 172, "giảm dần từ Li đến Cs", "t sm g"),
      table(268, 14, [["KL", "Màu ngọn lửa"], ["Li", "đỏ tía"], ["Na", "vàng"], ["K", "tím nhạt"], ["Rb", "tím hồng"], ["Cs", "xanh da trời"]], [40, 112], 24),
      cap="Nhiệt độ nóng chảy và màu ngọn lửa của kim loại nhóm IA"),
  [(r"Kim loại kiềm tác dụng với nước", r"$\mathrm{2M + 2H_2O \rightarrow 2MOH + H_2}$: $n_{\mathrm{OH^-}} = n_M = 2n_{\mathrm{H_2}}$; tìm M từ $M = \dfrac{m}{n}$; dung dịch thu được có $\mathrm{pH = 14 + \lg[OH^-]}$.",
    [(r"Cho 1,95 g một kim loại kiềm M tác dụng hết với nước thu được 0,61975 L khí $\mathrm{H_2}$ (đkc). Xác định M.", [
      r"$n_{\mathrm{H_2}} = \dfrac{0{,}61975}{24{,}79} = 0{,}025$ mol → $n_M = 0{,}05$ mol.",
      r"$M = \dfrac{1{,}95}{0{,}05} = 39$.",
      r"Vậy M là potassium (K)."])]),
   (r"Nhiệt phân muối hydrogencarbonate", r"$\mathrm{2NaHCO_3 \rightarrow Na_2CO_3 + CO_2 + H_2O}$: khối lượng chất rắn giảm chính là khối lượng $\mathrm{CO_2 + H_2O}$ (62 g ứng với 2 mol $\mathrm{NaHCO_3}$).",
    [(r"Nung 20 g hỗn hợp $\mathrm{Na_2CO_3}$ và $\mathrm{NaHCO_3}$ đến khối lượng không đổi, thu được 13,8 g chất rắn. Tính phần trăm khối lượng $\mathrm{NaHCO_3}$.", [
      r"Khối lượng giảm: $20 - 13{,}8 = 6{,}2$ g = $m_{\mathrm{CO_2} + \mathrm{H_2O}}$.",
      r"Cứ 2 mol $\mathrm{NaHCO_3}$ (168 g) giảm 62 g → $n_{\mathrm{NaHCO_3}} = \dfrac{2 \cdot 6{,}2}{62} = 0{,}2$ mol → $m = 16{,}8$ g.",
      r"$\%m_{\mathrm{NaHCO_3}} = \dfrac{16{,}8}{20} \cdot 100\% = 84\%$.",
      r"Vậy $\mathrm{NaHCO_3}$ chiếm 84% khối lượng hỗn hợp."])]),
  ]),
 U(r"Bài 25. Nguyên tố nhóm IIA", [
   r"<b>Vị trí, tính chất vật lí</b>: nhóm IIA gồm Be, Mg, Ca, Sr, Ba (và Ra phóng xạ); cấu hình electron lớp ngoài cùng $ns^2$, số oxi hoá +2 trong hợp chất. Các kim loại có màu trắng bạc, tương đối mềm (cứng hơn kim loại kiềm), nhiệt độ nóng chảy biến đổi không theo quy luật do có kiểu mạng tinh thể khác nhau (Be, Mg lục phương; Ca, Sr lập phương tâm mặt; Ba lập phương tâm khối). Màu ngọn lửa: Ca đỏ cam, Sr đỏ son, Ba lục vàng.",
   r"<b>Tính chất hoá học</b>: tính khử mạnh, tăng dần từ Be đến Ba. Với nước: Be không phản ứng; Mg phản ứng chậm với nước nóng; Ca, Sr, Ba phản ứng ở nhiệt độ thường: $\mathrm{Ca + 2H_2O \rightarrow Ca(OH)_2 + H_2}$. Với oxygen: $\mathrm{2Mg + O_2 \xrightarrow{t^\circ} 2MgO}$ (cháy sáng chói). <b>Quy luật hợp chất</b>: độ tan của hydroxide <b>tăng</b> từ $\mathrm{Mg(OH)_2}$ (rất ít tan) đến $\mathrm{Ba(OH)_2}$ (tan tốt); độ tan của muối sulfate <b>giảm</b> từ $\mathrm{MgSO_4}$ (tan) đến $\mathrm{BaSO_4}$ (không tan – dùng $\mathrm{Ba^{2+}}$ nhận biết $\mathrm{SO_4^{2-}}$). Muối carbonate bị nhiệt phân, nhiệt độ phân huỷ tăng từ $\mathrm{MgCO_3}$ đến $\mathrm{BaCO_3}$: $\mathrm{CaCO_3 \xrightarrow{t^\circ} CaO + CO_2}$.",
   r"<b>Hợp chất của calcium</b>: $\mathrm{CaCO_3}$ (đá vôi, sản xuất vôi, xi măng); $\mathrm{Ca(OH)_2}$ (vôi tôi, nước vôi trong nhận biết $\mathrm{CO_2}$; khử chua đất); thạch cao sống $\mathrm{CaSO_4 \cdot 2H_2O}$, thạch cao nung $\mathrm{CaSO_4 \cdot 0{,}5H_2O}$ (bó bột, đúc tượng), thạch cao khan $\mathrm{CaSO_4}$. Hiện tượng xâm thực núi đá vôi, tạo thạch nhũ: $\mathrm{CaCO_3 + CO_2 + H_2O \rightleftharpoons Ca(HCO_3)_2}$ (chiều thuận: hoà tan đá vôi; chiều nghịch: tạo thạch nhũ, cặn ấm).",
   r"<b>Nước cứng</b> là nước chứa nhiều ion $\mathrm{Ca^{2+}}$ và $\mathrm{Mg^{2+}}$. <b>Nước cứng tạm thời</b> chứa anion $\mathrm{HCO_3^-}$ (mất tính cứng khi đun sôi); <b>nước cứng vĩnh cửu</b> chứa $\mathrm{Cl^-}$, $\mathrm{SO_4^{2-}}$; nước cứng toàn phần có cả hai. Tác hại: giảm tác dụng của xà phòng, tạo cặn trong nồi hơi, đường ống, làm thực phẩm lâu chín. <b>Làm mềm nước</b>: đun sôi $\mathrm{Ca(HCO_3)_2 \xrightarrow{t^\circ} CaCO_3 + CO_2 + H_2O}$ (chỉ với nước cứng tạm thời); dùng $\mathrm{Na_2CO_3}$: $\mathrm{Ca^{2+} + CO_3^{2-} \rightarrow CaCO_3\downarrow}$ hoặc $\mathrm{Na_3PO_4}$: $\mathrm{3Ca^{2+} + 2PO_4^{3-} \rightarrow Ca_3(PO_4)_2\downarrow}$ (cho mọi loại nước cứng); phương pháp trao đổi ion.",
  ], S(430, 185,
      table(10, 8, [["", "Mg", "Ca", "Sr", "Ba"], ["M(OH)₂", "rất ít tan", "ít tan", "tan", "tan tốt"], ["MSO₄", "tan", "ít tan", "rất ít tan", "không tan"]], [60, 72, 64, 72, 72], 24),
      Ar(80, 90, 330, 90), T(205, 104, "độ tan hydroxide tăng, độ tan sulfate giảm", "t sm"),
      box(10, 120, 130, 56, ["Nước cứng", "tạm thời", "(HCO₃⁻)"], "s f2"),
      box(150, 120, 130, 56, ["Nước cứng", "vĩnh cửu", "(Cl⁻, SO₄²⁻)"], "s f2"),
      box(290, 120, 130, 56, ["Làm mềm: đun sôi,", "Na₂CO₃, Na₃PO₄,", "trao đổi ion"], "s f1"),
      cap="Quy luật độ tan hợp chất nhóm IIA và các loại nước cứng"),
  [(r"Làm mềm nước cứng", r"Viết phương trình ion: $\mathrm{M^{2+} + CO_3^{2-} \rightarrow MCO_3}$; $\mathrm{3M^{2+} + 2PO_4^{3-} \rightarrow M_3(PO_4)_2}$; với $\mathrm{Ca(OH)_2}$: $\mathrm{HCO_3^- + OH^- \rightarrow CO_3^{2-} + H_2O}$. Tính lượng chất cần dùng theo tổng số mol $\mathrm{Ca^{2+} + Mg^{2+}}$.",
    [(r"Một mẫu nước cứng chứa 0,002 mol $\mathrm{Ca^{2+}}$, 0,001 mol $\mathrm{Mg^{2+}}$, 0,002 mol $\mathrm{Cl^-}$ và $\mathrm{HCO_3^-}$ trong 1 L. Tính khối lượng $\mathrm{Na_2CO_3}$ tối thiểu để làm mềm 1 L nước đó. Nước này thuộc loại nào?", [
      r"Bảo toàn điện tích: $n_{\mathrm{HCO_3^-}} = 2(0{,}002 + 0{,}001) - 0{,}002 = 0{,}004$ mol → nước cứng toàn phần (có cả $\mathrm{HCO_3^-}$ và $\mathrm{Cl^-}$).",
      r"$n_{\mathrm{CO_3^{2-}}} = n_{\mathrm{Ca^{2+}}} + n_{\mathrm{Mg^{2+}}} = 0{,}003$ mol → $m_{\mathrm{Na_2CO_3}} = 0{,}003 \cdot 106 = 0{,}318$ g.",
      r"Vậy cần tối thiểu 0,318 g $\mathrm{Na_2CO_3}$; mẫu nước là nước cứng toàn phần."])]),
   (r"Nhiệt phân và phản ứng của hợp chất calcium", r"$\mathrm{CaCO_3 \rightarrow CaO + CO_2}$: $n_{\mathrm{CaO}} = n_{\mathrm{CO_2}} = n_{\mathrm{CaCO_3}}$ phản ứng; độ tinh khiết, hiệu suất nhân vào khối lượng ban đầu.",
    [(r"Nung 1 tấn đá vôi chứa 90% $\mathrm{CaCO_3}$ (còn lại là tạp chất trơ) với hiệu suất 80%. Tính khối lượng vôi sống CaO thu được.", [
      r"$m_{\mathrm{CaCO_3}} = 0{,}9$ tấn; cứ 100 tấn $\mathrm{CaCO_3}$ tạo 56 tấn CaO.",
      r"$m_{\mathrm{CaO}} = 0{,}9 \cdot \dfrac{56}{100} \cdot 0{,}8 = 0{,}4032$ tấn.",
      r"Vậy thu được 403,2 kg vôi sống."])]),
  ]),
 ]),
]
# ───────────────────────────── CHƯƠNG 8 ─────────────────────────────
def geo(cx, cy, pts, M="M", Lg="L"):
    """Phức chất: nguyên tử trung tâm M ở (cx, cy), các phối tử ở toạ độ tương đối pts."""
    out = "".join(L(cx, cy, cx + dx, cy + dy, "s" + (" d" if back else "")) for dx, dy, back in pts)
    out += "".join(C(cx + dx, cy + dy, 9, "s f1") + T(cx + dx, cy + dy + 4, Lg, "t sm") for dx, dy, back in pts)
    return out + C(cx, cy, 12, "s f2") + T(cx, cy + 4, M, "t sm b")

G12 += [
CH(r"Chương 8. Sơ lược về dãy kim loại chuyển tiếp thứ nhất và phức chất", [
  r"Dãy kim loại chuyển tiếp thứ nhất từ Sc đến Cu (chu kì 4) có electron điền vào phân lớp 3d; cấu hình đặc biệt: Cr $[\mathrm{Ar}]3d^5 4s^1$, Cu $[\mathrm{Ar}]3d^{10} 4s^1$.",
  r"Kim loại chuyển tiếp cứng, nhiệt độ nóng chảy cao, có nhiều số oxi hoá, ion thường có màu; nhiều chất là xúc tác.",
  r"Phức chất gồm nguyên tử trung tâm và các phối tử liên kết với nhau bằng liên kết cho – nhận; số phối trí thường 4 (tứ diện, vuông phẳng) hoặc 6 (bát diện).",
  r"Phản ứng thay thế phối tử thường kèm đổi màu: $\mathrm{[Cu(OH_2)_6]^{2+}}$ (xanh nhạt) + $\mathrm{NH_3}$ → $\mathrm{[Cu(NH_3)_4(OH_2)_2]^{2+}}$ (xanh lam đậm).",
 ], [
 U(r"Bài 27. Đại cương về kim loại chuyển tiếp dãy thứ nhất", [
   r"<b>Vị trí, cấu hình electron</b>: dãy kim loại chuyển tiếp thứ nhất gồm các nguyên tố từ Sc (Z = 21) đến Cu (Z = 29) thuộc chu kì 4, các nhóm IIIB → IB; electron cuối cùng điền vào phân lớp 3d. Cấu hình chung $[\mathrm{Ar}]3d^{1-10}4s^{1-2}$: Sc $3d^1 4s^2$, Ti $3d^2 4s^2$, V $3d^3 4s^2$, <b>Cr $3d^5 4s^1$</b>, Mn $3d^5 4s^2$, Fe $3d^6 4s^2$, Co $3d^7 4s^2$, Ni $3d^8 4s^2$, <b>Cu $3d^{10} 4s^1$</b> (Cr, Cu có cấu hình bán bão hoà, bão hoà bền hơn). Khi tạo ion, electron 4s bị tách trước: $\mathrm{Fe^{2+}}$ $[\mathrm{Ar}]3d^6$, $\mathrm{Fe^{3+}}$ $[\mathrm{Ar}]3d^5$.",
   r"<b>Tính chất vật lí</b>: các kim loại chuyển tiếp dãy thứ nhất (trừ Sc, Ti) có khối lượng riêng lớn (kim loại nặng), cứng (Cr cứng nhất), nhiệt độ nóng chảy cao (do có cả electron 3d tham gia liên kết kim loại), dẫn điện, dẫn nhiệt tốt (Cu dẫn điện chỉ sau Ag). Fe, Co, Ni có tính sắt từ.",
   r"<b>Tính chất hoá học</b>: có <b>nhiều số oxi hoá</b> (Mn từ +2 đến +7; Cr: +2, +3, +6; Fe: +2, +3; Cu: +1, +2). Hợp chất ở số oxi hoá cao có tính oxi hoá mạnh ($\mathrm{KMnO_4}$, $\mathrm{K_2Cr_2O_7}$). Ion trong dung dịch nước thường có màu: $\mathrm{Mn^{2+}}$ hồng nhạt, $\mathrm{Fe^{2+}}$ lục nhạt, $\mathrm{Fe^{3+}}$ vàng nâu, $\mathrm{Co^{2+}}$ hồng, $\mathrm{Ni^{2+}}$ lục, $\mathrm{Cu^{2+}}$ xanh lam, $\mathrm{Cr^{3+}}$ tím xanh; $\mathrm{MnO_4^-}$ tím, $\mathrm{Cr_2O_7^{2-}}$ da cam, $\mathrm{CrO_4^{2-}}$ vàng. Nhiều kim loại và hợp chất là chất xúc tác (Fe trong tổng hợp $\mathrm{NH_3}$, $\mathrm{V_2O_5}$ trong sản xuất $\mathrm{H_2SO_4}$, Ni trong hydrogen hoá, $\mathrm{MnO_2}$ phân huỷ $\mathrm{H_2O_2}$).",
   r"<b>Chuẩn độ xác định hàm lượng $\mathrm{Fe^{2+}}$ bằng $\mathrm{KMnO_4}$</b> (phương pháp permanganate) trong môi trường $\mathrm{H_2SO_4}$: $\mathrm{5Fe^{2+} + MnO_4^- + 8H^+ \rightarrow 5Fe^{3+} + Mn^{2+} + 4H_2O}$. Dung dịch $\mathrm{KMnO_4}$ màu tím bị mất màu khi nhỏ vào; điểm tương đương nhận ra khi dung dịch có màu hồng nhạt bền khoảng 20 giây (không cần chất chỉ thị). Tương tự với dichromate: $\mathrm{Cr_2O_7^{2-} + 6Fe^{2+} + 14H^+ \rightarrow 2Cr^{3+} + 6Fe^{3+} + 7H_2O}$.",
   r"<b>Ứng dụng</b>: Fe (gang, thép), Cr (mạ, thép không gỉ), Ti (hợp kim nhẹ, bền cho máy bay, khớp nhân tạo), Mn, V (thép đặc biệt), Cu (dây điện, hợp kim), Co, Ni (pin, nam châm, mạ).",
  ], S(430, 180,
      table(8, 6, [["Ion", "Cấu hình", "Màu dd"],
                   ["Mn²⁺", "[Ar]3d⁵", "hồng nhạt"],
                   ["Fe²⁺", "[Ar]3d⁶", "lục nhạt"],
                   ["Fe³⁺", "[Ar]3d⁵", "vàng nâu"],
                   ["Co²⁺", "[Ar]3d⁷", "hồng"],
                   ["Ni²⁺", "[Ar]3d⁸", "lục"],
                   ["Cu²⁺", "[Ar]3d⁹", "xanh lam"]], [50, 70, 74], 24),
      T(318, 18, "Chuẩn độ Fe²⁺ bằng KMnO₄", "t sm b"),
      R(306, 30, 24, 72, "s thin", 3), R(307, 40, 22, 60, "s f2"), L(318, 102, 318, 116, "s"),
      T(338, 60, "KMnO₄", "t sm", "start"),
      P([(298, 128), (338, 128), (354, 166), (282, 166)], "s"), P([(292, 150), (344, 150), (351, 165), (285, 165)], "s f1"),
      T(318, 145, "Fe²⁺, H⁺", "t sm"),
      T(318, 178, "điểm cuối: hồng nhạt bền", "t sm a"),
      cap="Màu ion kim loại chuyển tiếp và chuẩn độ permanganate"),
  [(r"Chuẩn độ permanganate", r"$\mathrm{5Fe^{2+} + MnO_4^- + 8H^+ \rightarrow 5Fe^{3+} + Mn^{2+} + 4H_2O}$: $n_{\mathrm{Fe^{2+}}} = 5\,n_{\mathrm{MnO_4^-}}$ (bảo toàn electron: Mn +7 → +2 nhận 5e, Fe +2 → +3 nhường 1e).",
    [(r"Chuẩn độ 20,0 mL dung dịch $\mathrm{FeSO_4}$ (môi trường $\mathrm{H_2SO_4}$) cần vừa đủ 15,0 mL dung dịch $\mathrm{KMnO_4}$ 0,02 M. Tính nồng độ mol của dung dịch $\mathrm{FeSO_4}$.", [
      r"$n_{\mathrm{MnO_4^-}} = 0{,}015 \cdot 0{,}02 = 3 \cdot 10^{-4}$ mol.",
      r"$n_{\mathrm{Fe^{2+}}} = 5 \cdot 3 \cdot 10^{-4} = 1{,}5 \cdot 10^{-3}$ mol → $C_M = \dfrac{1{,}5 \cdot 10^{-3}}{0{,}02} = 0{,}075$ M.",
      r"Vậy dung dịch $\mathrm{FeSO_4}$ có nồng độ 0,075 M."]),
     (r"Một viên thuốc bổ sung sắt nặng 0,5 g, hoà tan trong $\mathrm{H_2SO_4}$ loãng rồi chuẩn độ cần 10,0 mL $\mathrm{KMnO_4}$ 0,01 M. Tính phần trăm khối lượng sắt (dạng $\mathrm{Fe^{2+}}$) trong viên thuốc.", [
      r"$n_{\mathrm{MnO_4^-}} = 10^{-4}$ mol → $n_{\mathrm{Fe^{2+}}} = 5 \cdot 10^{-4}$ mol → $m_{\mathrm{Fe}} = 0{,}028$ g.",
      r"$\%m_{\mathrm{Fe}} = \dfrac{0{,}028}{0{,}5} \cdot 100\% = 5{,}6\%$.",
      r"Vậy viên thuốc chứa 5,6% sắt về khối lượng."])]),
   (r"Viết cấu hình electron của nguyên tử, ion kim loại chuyển tiếp", r"Viết theo thứ tự mức năng lượng rồi sắp lại theo lớp; lưu ý Cr, Cu chuyển 1 electron 4s vào 3d; khi tạo cation, bỏ electron 4s trước rồi đến 3d.",
    [(r"Viết cấu hình electron của Cr (Z = 24), $\mathrm{Cr^{3+}}$, Cu (Z = 29), $\mathrm{Cu^{2+}}$.", [
      r"Cr: $[\mathrm{Ar}]3d^5 4s^1$ → $\mathrm{Cr^{3+}}$: bỏ 1 electron 4s và 2 electron 3d: $[\mathrm{Ar}]3d^3$.",
      r"Cu: $[\mathrm{Ar}]3d^{10} 4s^1$ → $\mathrm{Cu^{2+}}$: $[\mathrm{Ar}]3d^9$.",
      r"Vậy $\mathrm{Cr^{3+}}$ là $[\mathrm{Ar}]3d^3$ và $\mathrm{Cu^{2+}}$ là $[\mathrm{Ar}]3d^9$."])]),
  ]),
 U(r"Bài 28. Sơ lược về phức chất", [
   r"<b>Khái niệm</b>: phức chất là hợp chất có chứa <b>nguyên tử trung tâm</b> (thường là ion kim loại chuyển tiếp như $\mathrm{Fe^{3+}, Co^{3+}, Cu^{2+}, Ag^+, Pt^{2+}}$…) liên kết với các <b>phối tử</b> (phân tử hoặc anion có cặp electron chưa liên kết: $\mathrm{H_2O, NH_3, Cl^-, CN^-, OH^-, SCN^-}$…). Phần nguyên tử trung tâm và phối tử viết trong dấu ngoặc vuông gọi là <b>cầu phối trí</b> (cầu nội), có thể mang điện tích (ion phức) hoặc trung hoà. Ví dụ: $\mathrm{[Ag(NH_3)_2]^+}$, $\mathrm{[Fe(CN)_6]^{3-}}$, $\mathrm{[PtCl_2(NH_3)_2]}$, $\mathrm{K_4[Fe(CN)_6]}$.",
   r"<b>Liên kết trong phức chất</b>: mỗi phối tử cho một cặp electron chưa liên kết vào orbital trống của nguyên tử trung tâm, tạo <b>liên kết cho – nhận</b> (liên kết phối trí) $\mathrm{M \leftarrow L}$. <b>Số phối trí</b> là số liên kết σ giữa nguyên tử trung tâm và phối tử (với phối tử một càng bằng số phối tử). Điện tích cầu phối trí = điện tích nguyên tử trung tâm + tổng điện tích phối tử, ví dụ $\mathrm{[Fe(CN)_6]^{3-}}$: $+3 + 6 \cdot (-1) = -3$.",
   r"<b>Dạng hình học</b> thường gặp: số phối trí 4 – <b>tứ diện</b> ($\mathrm{[Zn(NH_3)_4]^{2+}}$, $\mathrm{[CoCl_4]^{2-}}$) hoặc <b>vuông phẳng</b> ($\mathrm{[PtCl_4]^{2-}}$, $\mathrm{[Ni(CN)_4]^{2-}}$, $\mathrm{[PtCl_2(NH_3)_2]}$); số phối trí 6 – <b>bát diện</b> ($\mathrm{[Fe(OH_2)_6]^{3+}}$, $\mathrm{[Co(NH_3)_6]^{3+}}$, $\mathrm{[Cu(NH_3)_4(OH_2)_2]^{2+}}$); số phối trí 2 – thẳng ($\mathrm{[Ag(NH_3)_2]^+}$). Dạng hình học liên quan đến kiểu lai hoá orbital của nguyên tử trung tâm: tứ diện ($sp^3$), vuông phẳng ($dsp^2$), bát diện ($sp^3d^2$ hoặc $d^2sp^3$).",
   r"<b>Phức chất aqua</b>: khi hoà tan muối kim loại chuyển tiếp vào nước, ion kim loại liên kết với phân tử nước tạo phức chất aqua, thường là bát diện $\mathrm{[M(OH_2)_6]^{n+}}$, ví dụ $\mathrm{[Cu(OH_2)_6]^{2+}}$ màu xanh, $\mathrm{[Fe(OH_2)_6]^{2+}}$ màu lục nhạt. Màu dung dịch muối kim loại chuyển tiếp chủ yếu là màu của phức chất aqua.",
  ], S(430, 175,
      geo(70, 72, [(0, -40, 0), (-34, 20, 0), (34, 20, 0), (8, 30, 1)], "Zn", "N"),
      T(70, 140, "tứ diện (sp³)", "t sm b"), T(70, 156, "[Zn(NH₃)₄]²⁺", "t sm"),
      geo(215, 72, [(-40, 0, 0), (40, 0, 0), (-22, -26, 1), (22, 26, 0)], "Pt", "Cl"),
      T(215, 140, "vuông phẳng (dsp²)", "t sm b"), T(215, 156, "[PtCl₄]²⁻", "t sm"),
      geo(360, 72, [(0, -46, 0), (0, 46, 0), (-44, 0, 0), (44, 0, 0), (-22, 22, 0), (22, -22, 1)], "Fe", "O"),
      T(360, 140, "bát diện (sp³d²)", "t sm b"), T(360, 156, "[Fe(OH₂)₆]³⁺", "t sm"),
      T(215, 172, "phối tử cho cặp electron → liên kết cho – nhận M ← L", "t sm a"),
      cap="Ba dạng hình học thường gặp của phức chất"),
  [(r"Xác định nguyên tử trung tâm, phối tử, số phối trí, điện tích", r"Trong cầu phối trí $\mathrm{[ML_n]^{x}}$: x = điện tích của M + tổng điện tích các phối tử (phối tử trung hoà $\mathrm{H_2O, NH_3}$ có điện tích 0); số phối trí = số nguyên tử cho cặp electron.",
    [(r"Cho các phức chất: $\mathrm{[Co(NH_3)_6]Cl_3}$, $\mathrm{K_3[Fe(CN)_6]}$, $\mathrm{[PtCl_2(NH_3)_2]}$. Xác định nguyên tử trung tâm (kèm số oxi hoá), phối tử và số phối trí.", [
      r"$\mathrm{[Co(NH_3)_6]^{3+}}$ (vì có 3 $\mathrm{Cl^-}$ ngoài cầu): $\mathrm{Co^{3+}}$, phối tử $\mathrm{NH_3}$, số phối trí 6.",
      r"$\mathrm{[Fe(CN)_6]^{3-}}$ (vì có 3 $\mathrm{K^+}$): $x - 6 = -3 \Rightarrow \mathrm{Fe^{3+}}$, phối tử $\mathrm{CN^-}$, số phối trí 6.",
      r"$\mathrm{[PtCl_2(NH_3)_2]}$ trung hoà: $x - 2 = 0 \Rightarrow \mathrm{Pt^{2+}}$, phối tử $\mathrm{Cl^-}$ và $\mathrm{NH_3}$, số phối trí 4 (vuông phẳng).",
      r"Vậy số oxi hoá của Co, Fe, Pt lần lượt là +3, +3, +2; số phối trí lần lượt 6, 6, 4."])]),
   (r"Xác định công thức phức chất bằng phản ứng tạo kết tủa AgCl", r"Chỉ ion $\mathrm{Cl^-}$ ở ngoài cầu phối trí (cầu ngoại) mới tạo kết tủa AgCl với $\mathrm{AgNO_3}$; $\mathrm{Cl^-}$ là phối tử không phản ứng.",
    [(r"Dung dịch chứa 0,01 mol phức chất có công thức thực nghiệm $\mathrm{CoCl_3 \cdot 5NH_3}$ tác dụng với $\mathrm{AgNO_3}$ dư thu được 2,87 g AgCl. Viết công thức phức chất (số phối trí của Co là 6).", [
      r"$n_{\mathrm{AgCl}} = \dfrac{2{,}87}{143{,}5} = 0{,}02$ mol → mỗi phân tử có 2 $\mathrm{Cl^-}$ ở cầu ngoại.",
      r"Cầu phối trí còn 5 $\mathrm{NH_3}$ và 1 $\mathrm{Cl^-}$ → số phối trí 6, điện tích $+3 - 1 = +2$.",
      r"Vậy công thức phức chất là $\mathrm{[Co(NH_3)_5Cl]Cl_2}$."])]),
  ]),
 U(r"Bài 29. Một số tính chất và ứng dụng của phức chất", [
   r"<b>Phản ứng thay thế phối tử</b>: phối tử trong phức chất có thể bị thay thế bởi phối tử khác, thường kèm theo sự thay đổi màu sắc (hoặc dạng hình học). Nhỏ dung dịch $\mathrm{NH_3}$ vào dung dịch $\mathrm{CuSO_4}$: ban đầu tạo kết tủa xanh $\mathrm{[Cu(OH)_2(OH_2)_4]}$; khi $\mathrm{NH_3}$ dư, kết tủa tan tạo dung dịch xanh lam đậm: $\mathrm{[Cu(OH_2)_6]^{2+} + 4NH_3 \rightleftharpoons [Cu(NH_3)_4(OH_2)_2]^{2+} + 4H_2O}$. Thêm HCl đặc vào dung dịch $\mathrm{CuSO_4}$: $\mathrm{[Cu(OH_2)_6]^{2+} + 4Cl^- \rightleftharpoons [CuCl_4]^{2-} + 6H_2O}$ (màu xanh → vàng lục; bát diện → tứ diện).",
   r"<b>Một số phản ứng nhận biết nhờ tạo phức</b>: $\mathrm{Fe^{3+}}$ + ion thiocyanate $\mathrm{SCN^-}$ tạo phức màu đỏ máu: $\mathrm{[Fe(OH_2)_6]^{3+} + SCN^- \rightleftharpoons [Fe(SCN)(OH_2)_5]^{2+} + H_2O}$; $\mathrm{AgCl}$ tan trong dung dịch $\mathrm{NH_3}$: $\mathrm{AgCl + 2NH_3 \rightarrow [Ag(NH_3)_2]Cl}$; $\mathrm{Cu(OH)_2}$ tan trong glycerol, glucose tạo phức xanh lam; phản ứng biuret tạo phức màu tím.",
   r"<b>Ứng dụng của phức chất</b>: trong <b>y học</b> – cisplatin $\mathrm{[PtCl_2(NH_3)_2]}$ (dạng cis) là thuốc điều trị ung thư; EDTA tạo phức bền với ion kim loại nặng (giải độc chì). Trong <b>tự nhiên</b> – hemoglobin chứa phức của $\mathrm{Fe^{2+}}$ vận chuyển oxygen; chlorophyll là phức của $\mathrm{Mg^{2+}}$; vitamin $\mathrm{B_{12}}$ chứa Co. Trong <b>hoá học và công nghiệp</b> – thuốc thử Tollens $\mathrm{[Ag(NH_3)_2]OH}$ (tráng gương), nước Schweizer hoà tan cellulose; tách vàng bằng cyanide: $\mathrm{4Au + 8NaCN + O_2 + 2H_2O \rightarrow 4Na[Au(CN)_2] + 4NaOH}$, sau đó dùng Zn khử; chuẩn độ complexon xác định độ cứng của nước.",
  ], S(430, 170,
      box(10, 20, 120, 46, ["[Cu(OH₂)₆]²⁺", "xanh nhạt"], "s f1"),
      box(160, 20, 120, 46, ["[Cu(OH)₂(OH₂)₄]", "kết tủa xanh"], "s f2"),
      box(310, 20, 112, 46, ["[Cu(NH₃)₄(OH₂)₂]²⁺", "xanh lam đậm"], "s f1"),
      Ar(131, 43, 159, 43), Ar(281, 43, 309, 43),
      T(145, 82, "NH₃ ít", "t sm"), T(295, 82, "NH₃ dư", "t sm"),
      Ar(70, 67, 70, 110), T(78, 92, "+ HCl đặc", "t sm", "start"),
      box(10, 112, 120, 46, ["[CuCl₄]²⁻", "vàng lục (tứ diện)"], "s f2"),
      box(160, 112, 262, 46, ["Fe³⁺ + SCN⁻ → [Fe(SCN)(OH₂)₅]²⁺", "màu đỏ máu (nhận biết Fe³⁺)"], "s thin"),
      cap="Phản ứng thay thế phối tử của ion Cu²⁺ và nhận biết Fe³⁺"),
  [(r"Giải thích hiện tượng thay thế phối tử", r"Xác định phức chất ban đầu (thường là phức aqua), phối tử mới thêm vào, phức chất mới và màu của nó; viết phương trình thay thế phối tử (thuận nghịch).",
    [(r"Nhỏ từ từ dung dịch $\mathrm{NH_3}$ đến dư vào ống nghiệm chứa dung dịch $\mathrm{CuSO_4}$. Nêu hiện tượng và viết phương trình.", [
      r"Ban đầu: $\mathrm{NH_3}$ tạo môi trường base → kết tủa xanh: $\mathrm{[Cu(OH_2)_6]^{2+} + 2OH^- \rightarrow [Cu(OH)_2(OH_2)_4] + 2H_2O}$.",
      r"$\mathrm{NH_3}$ dư: kết tủa tan, phối tử $\mathrm{NH_3}$ thay thế: $\mathrm{[Cu(OH)_2(OH_2)_4] + 4NH_3 \rightarrow [Cu(NH_3)_4(OH_2)_2]^{2+} + 2OH^- + 2H_2O}$.",
      r"Vậy hiện tượng: xuất hiện kết tủa xanh, sau đó kết tủa tan tạo dung dịch màu xanh lam đậm."])]),
   (r"Bài toán tách kim loại bằng phương pháp tạo phức", r"Viết chuỗi phản ứng: $\mathrm{4Au + 8CN^- + O_2 + 2H_2O \rightarrow 4[Au(CN)_2]^- + 4OH^-}$; $\mathrm{Zn + 2[Au(CN)_2]^- \rightarrow [Zn(CN)_4]^{2-} + 2Au}$; tính theo tỉ lệ mol.",
    [(r"Để thu được 3,94 g vàng từ dung dịch $\mathrm{Na[Au(CN)_2]}$ cần tối thiểu bao nhiêu gam kẽm?", [
      r"$n_{\mathrm{Au}} = \dfrac{3{,}94}{197} = 0{,}02$ mol.",
      r"$\mathrm{Zn + 2[Au(CN)_2]^- \rightarrow [Zn(CN)_4]^{2-} + 2Au}$ → $n_{\mathrm{Zn}} = 0{,}01$ mol.",
      r"$m_{\mathrm{Zn}} = 0{,}01 \cdot 65 = 0{,}65$ g.",
      r"Vậy cần tối thiểu 0,65 g kẽm."])]),
  ]),
 ]),
]
G = {"12": G12}
