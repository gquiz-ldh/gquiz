# Sổ tay Hoá học 11 (Kết nối tri thức). Lời giải: list các bước ("#..." tiêu đề phần, "Vậy..." kết luận)
from ku_common import *
SUBJ = "Hoá học"

def CH(t, k, units, f=""):
    return {"t": t, "k": k, "f": f, "u": units}

def box(x, y, w, h, lines, c="s f1"):
    """Hộp bo góc có 1–2 dòng chữ nhỏ ở giữa."""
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

def benz(cx, cy, r=22, c="s"):
    """Vòng benzene: lục giác đều có vòng tròn bên trong."""
    return P([hexv(cx, cy, r, k) for k in range(6)], c) + C(cx, cy, r * 0.58, "s thin")

def bond(p, q, k=0.0):
    """Đoạn liên kết rút ngắn hai đầu một tỉ lệ k (để không đè lên chữ)."""
    x1, y1 = p; x2, y2 = q
    return L(x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, x2 - (x2 - x1) * k, y2 - (y2 - y1) * k, "s")

def curve(pts, c="s"):
    return P(pts, c, False)

G11 = []
# ───────────────────────────── CHƯƠNG 1 ─────────────────────────────
G11 += [
CH(r"Chương 1. Cân bằng hoá học", [
  r"Phản ứng thuận nghịch đạt <b>trạng thái cân bằng</b> khi $v_t = v_n$; đây là cân bằng động.",
  r"Hằng số cân bằng $K_C = \dfrac{[\mathrm{C}]^c[\mathrm{D}]^d}{[\mathrm{A}]^a[\mathrm{B}]^b}$ chỉ phụ thuộc nhiệt độ; không ghi nồng độ chất rắn.",
  r"Nguyên lí Le Chatelier: cân bằng chuyển dịch theo chiều <b>làm giảm</b> tác động bên ngoài (nồng độ, áp suất, nhiệt độ).",
  r"Thuyết Brønsted – Lowry: acid cho $\mathrm{H^+}$, base nhận $\mathrm{H^+}$; $\mathrm{pH = -\lg[H^+]}$; ở 25 °C $[\mathrm{H^+}][\mathrm{OH^-}] = 10^{-14}$.",
 ], [
 U(r"Bài 1. Khái niệm về cân bằng hoá học", [
   r"<b>Phản ứng một chiều</b> chỉ xảy ra theo chiều từ chất đầu tạo thành sản phẩm (dùng mũi tên →), ví dụ $\mathrm{2KClO_3 \xrightarrow{MnO_2, t^\circ} 2KCl + 3O_2}$. <b>Phản ứng thuận nghịch</b> xảy ra đồng thời theo hai chiều ngược nhau trong cùng điều kiện (dùng mũi tên ⇌), ví dụ $\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}$.",
   r"<b>Trạng thái cân bằng</b>: lúc đầu tốc độ phản ứng thuận $v_t$ lớn nhất, $v_n = 0$; theo thời gian $v_t$ giảm, $v_n$ tăng đến khi $v_t = v_n$. Khi đó nồng độ các chất <b>không đổi</b> nhưng phản ứng vẫn tiếp diễn theo hai chiều – đó là <b>cân bằng động</b>.",
   r"<b>Hằng số cân bằng</b> của phản ứng $a\mathrm{A} + b\mathrm{B} \rightleftharpoons c\mathrm{C} + d\mathrm{D}$: $K_C = \dfrac{[\mathrm{C}]^c[\mathrm{D}]^d}{[\mathrm{A}]^a[\mathrm{B}]^b}$, với $[\ ]$ là nồng độ mol/L lúc cân bằng. Chất rắn không có mặt trong biểu thức, ví dụ $\mathrm{C(s) + CO_2(g) \rightleftharpoons 2CO(g)}$ có $K_C = \dfrac{[\mathrm{CO}]^2}{[\mathrm{CO_2}]}$. $K_C$ chỉ phụ thuộc nhiệt độ; $K_C$ càng lớn, phản ứng thuận càng chiếm ưu thế.",
   r"<b>Nguyên lí chuyển dịch cân bằng Le Chatelier</b>: một phản ứng đang ở trạng thái cân bằng, khi chịu tác động từ bên ngoài (biến đổi nồng độ, áp suất, nhiệt độ) thì cân bằng sẽ chuyển dịch theo chiều <b>làm giảm tác động</b> đó.",
   r"Cụ thể: tăng nồng độ một chất → cân bằng chuyển theo chiều làm giảm chất đó; tăng áp suất → chuyển theo chiều làm <b>giảm tổng số mol khí</b> (nếu hai vế có số mol khí bằng nhau thì áp suất không ảnh hưởng); tăng nhiệt độ → chuyển theo chiều <b>thu nhiệt</b> ($\Delta_r H > 0$). <b>Chất xúc tác</b> chỉ làm phản ứng nhanh đạt cân bằng, không làm chuyển dịch cân bằng.",
  ], S(430, 175,
      axes(40, 150, 215, 135, "thời gian", "tốc độ"),
      curve([(44, 32), (60, 52), (80, 70), (100, 82), (120, 89), (140, 92), (245, 92)], "s a"),
      curve([(44, 148), (60, 128), (80, 112), (100, 102), (120, 96), (140, 92)], "s"),
      L(140, 92, 140, 150, "s d"), T(140, 166, "bắt đầu cân bằng", "t sm"),
      T(70, 40, "v thuận", "t sm a", "start"), T(80, 140, "v nghịch", "t sm", "start"),
      T(195, 84, "v thuận = v nghịch", "t sm b"),
      box(270, 22, 155, 40, ["aA + bB ⇌ cC + dD", "Kc chỉ phụ thuộc t°"], "s f2"),
      box(270, 74, 155, 70, ["Le Chatelier:", "cân bằng chuyển dịch", "làm GIẢM tác động", "bên ngoài"], "s f1"),
      cap="Tốc độ thuận và nghịch tiến tới bằng nhau ở trạng thái cân bằng"),
  [(r"Tính hằng số cân bằng $K_C$ và nồng độ cân bằng", r"Viết biểu thức $K_C$ (không ghi chất rắn); lập bảng: ban đầu – phản ứng – cân bằng theo ẩn $x$; thay nồng độ cân bằng vào $K_C$.",
    [(r"Ở 430 °C, hệ $\mathrm{H_2(g) + I_2(g) \rightleftharpoons 2HI(g)}$ đạt cân bằng với $[\mathrm{H_2}] = [\mathrm{I_2}] = 0{,}107$ M và $[\mathrm{HI}] = 0{,}786$ M. Tính $K_C$.", [
      r"$K_C = \dfrac{[\mathrm{HI}]^2}{[\mathrm{H_2}][\mathrm{I_2}]} = \dfrac{0{,}786^2}{0{,}107 \cdot 0{,}107}$.",
      r"$K_C = \dfrac{0{,}6178}{0{,}01145} \approx 54$.",
      r"Vậy $K_C \approx 54$ ở 430 °C."]),
     (r"Cho phản ứng $\mathrm{CO(g) + H_2O(g) \rightleftharpoons CO_2(g) + H_2(g)}$ có $K_C = 1$ ở nhiệt độ T. Ban đầu $[\mathrm{CO}] = [\mathrm{H_2O}] = 0{,}1$ M. Tính nồng độ các chất lúc cân bằng.", [
      r"Gọi $x$ là nồng độ CO phản ứng: cân bằng có $[\mathrm{CO}] = [\mathrm{H_2O}] = 0{,}1 - x$; $[\mathrm{CO_2}] = [\mathrm{H_2}] = x$.",
      r"$K_C = \dfrac{x^2}{(0{,}1 - x)^2} = 1 \Rightarrow x = 0{,}1 - x \Rightarrow x = 0{,}05$.",
      r"Vậy lúc cân bằng mỗi chất đều có nồng độ 0,05 M."])]),
   (r"Dự đoán chiều chuyển dịch cân bằng", r"Xác định tác động; áp dụng Le Chatelier: tăng chất nào → giảm chất đó; tăng áp suất → về phía ít mol khí; tăng nhiệt độ → chiều thu nhiệt; xúc tác không ảnh hưởng.",
    [(r"Cho cân bằng $\mathrm{N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g)}$, $\Delta_r H^\circ_{298} = -92$ kJ. Cân bằng chuyển dịch theo chiều nào khi: (a) tăng áp suất; (b) tăng nhiệt độ; (c) thêm $\mathrm{N_2}$; (d) thêm bột Fe xúc tác?", [
      r"(a) Vế trái 4 mol khí, vế phải 2 mol khí; tăng áp suất → chuyển về phía ít mol khí → chiều thuận.",
      r"(b) Phản ứng thuận toả nhiệt nên chiều nghịch thu nhiệt; tăng nhiệt độ → chiều nghịch.",
      r"(c) Thêm $\mathrm{N_2}$ → cân bằng chuyển theo chiều làm giảm $\mathrm{N_2}$ → chiều thuận.",
      r"(d) Chất xúc tác không làm chuyển dịch cân bằng.",
      r"Vậy (a), (c): chiều thuận; (b): chiều nghịch; (d): không chuyển dịch."])]),
  ]),
 U(r"Bài 2. Cân bằng trong dung dịch nước", [
   r"<b>Sự điện li</b> là quá trình phân li các chất thành ion khi tan trong nước. <b>Chất điện li mạnh</b> phân li hoàn toàn (acid mạnh HCl, $\mathrm{HNO_3}$, $\mathrm{H_2SO_4}$; base mạnh NaOH, KOH, $\mathrm{Ba(OH)_2}$; hầu hết muối tan), viết mũi tên →: $\mathrm{NaCl \rightarrow Na^+ + Cl^-}$. <b>Chất điện li yếu</b> phân li một phần (acid yếu $\mathrm{CH_3COOH}$, HF, $\mathrm{H_2S}$; base yếu $\mathrm{NH_3}$…), viết ⇌: $\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}$. Đường, ethanol là chất không điện li.",
   r"<b>Thuyết Brønsted – Lowry</b>: acid là chất <b>cho</b> proton $\mathrm{H^+}$, base là chất <b>nhận</b> proton. Ví dụ $\mathrm{HCl + H_2O \rightarrow H_3O^+ + Cl^-}$ (HCl là acid); $\mathrm{NH_3 + H_2O \rightleftharpoons NH_4^+ + OH^-}$ ($\mathrm{NH_3}$ là base, nước là acid); $\mathrm{CO_3^{2-} + H_2O \rightleftharpoons HCO_3^- + OH^-}$. Chất vừa có thể cho vừa có thể nhận $\mathrm{H^+}$ là chất <b>lưỡng tính</b> ($\mathrm{HCO_3^-}$, $\mathrm{H_2O}$).",
   r"<b>Khái niệm pH</b>: $\mathrm{pH = -\lg[H^+]}$ (hay $[\mathrm{H^+}] = 10^{-\mathrm{pH}}$). Ở 25 °C, tích số ion của nước $K_w = [\mathrm{H^+}][\mathrm{OH^-}] = 10^{-14}$. Môi trường acid: pH &lt; 7; trung tính: pH = 7; base: pH &gt; 7. Chất chỉ thị: quỳ tím hoá đỏ trong acid, xanh trong base; phenolphthalein không màu ở pH &lt; 8,3, hồng ở pH ≥ 8,3.",
   r"<b>Chuẩn độ acid – base</b>: xác định nồng độ một dung dịch bằng dung dịch đã biết nồng độ. Ví dụ chuẩn độ NaOH (trong burette) vào HCl (trong bình tam giác) có phenolphthalein; điểm tương đương khi $n_{\mathrm{NaOH}} = n_{\mathrm{HCl}}$, nhận ra khi dung dịch chuyển sang màu hồng nhạt bền khoảng 20 giây.",
   r"<b>Sự thuỷ phân ion</b>: ion $\mathrm{Al^{3+}}$, $\mathrm{Fe^{3+}}$, $\mathrm{NH_4^+}$ thuỷ phân tạo môi trường acid ($\mathrm{Al^{3+} + H_2O \rightleftharpoons Al(OH)^{2+} + H^+}$) nên phèn chua, phèn sắt dùng làm trong nước; ion $\mathrm{CO_3^{2-}}$ thuỷ phân tạo môi trường base nên dung dịch soda có pH &gt; 7. pH có ý nghĩa lớn với đời sống: máu người pH ≈ 7,35–7,45; cây trồng cần đất có pH thích hợp.",
  ], S(430, 150,
      R(20, 40, 390, 24, "s f2"), R(20, 40, 195, 24, "s f1"),
      "".join(L(20 + 27.857 * i, 64, 20 + 27.857 * i, 70, "s thin") + T(20 + 27.857 * i, 84, str(i), "t sm") for i in range(15)),
      T(117, 32, "môi trường ACID", "t sm b"), T(215, 32, "7", "t sm b"), T(312, 32, "môi trường BASE", "t sm b"),
      L(215, 36, 215, 70, "s a"),
      "".join(L(20 + 27.857 * v, 64, 20 + 27.857 * v, yl, "s thin") + D(20 + 27.857 * v, 52) + T(20 + 27.857 * v, yt, n, "t sm") for v, n, yl, yt in ((1.5, "dịch vị", 98, 110), (2.5, "giấm ăn", 120, 132), (7.4, "máu", 98, 110), (10.5, "xà phòng", 120, 132), (12.4, "nước vôi", 98, 110))),
      T(215, 146, "nước nguyên chất: pH = 7", "t sm g"),
      cap="Thang pH ở 25 °C: pH &lt; 7 acid, pH = 7 trung tính, pH &gt; 7 base"),
  [(r"Tính pH của dung dịch acid mạnh, base mạnh", r"Acid mạnh: $[\mathrm{H^+}]$ = nồng độ ion $\mathrm{H^+}$ do acid phân li; base mạnh: tính $[\mathrm{OH^-}]$ rồi $[\mathrm{H^+}] = \dfrac{10^{-14}}{[\mathrm{OH^-}]}$; $\mathrm{pH = -\lg[H^+]}$.",
    [(r"Tính pH của dung dịch HCl 0,01 M và dung dịch NaOH 0,001 M (25 °C).", [
      r"HCl phân li hoàn toàn: $[\mathrm{H^+}] = 0{,}01 = 10^{-2}$ M → pH = 2.",
      r"NaOH phân li hoàn toàn: $[\mathrm{OH^-}] = 10^{-3}$ M → $[\mathrm{H^+}] = \dfrac{10^{-14}}{10^{-3}} = 10^{-11}$ M → pH = 11.",
      r"Vậy dung dịch HCl có pH = 2, dung dịch NaOH có pH = 11."]),
     (r"Trộn 100 mL dung dịch HCl 0,03 M với 100 mL dung dịch NaOH 0,01 M. Tính pH dung dịch sau phản ứng.", [
      r"$n_{\mathrm{H^+}} = 0{,}003$ mol; $n_{\mathrm{OH^-}} = 0{,}001$ mol; $\mathrm{H^+ + OH^- \rightarrow H_2O}$.",
      r"$\mathrm{H^+}$ dư $0{,}002$ mol trong 0,2 L → $[\mathrm{H^+}] = 0{,}01$ M.",
      r"Vậy pH = 2."])]),
   (r"Chuẩn độ acid – base", r"Tại điểm tương đương: $n_{\mathrm{H^+}} = n_{\mathrm{OH^-}}$, tức $C_a V_a \cdot (\text{số H}) = C_b V_b \cdot (\text{số OH})$.",
    [(r"Chuẩn độ 10,0 mL dung dịch HCl chưa biết nồng độ bằng dung dịch NaOH 0,100 M, dùng phenolphthalein, thấy hết 12,5 mL NaOH. Tính nồng độ HCl.", [
      r"$\mathrm{HCl + NaOH \rightarrow NaCl + H_2O}$; $n_{\mathrm{NaOH}} = 0{,}100 \cdot 0{,}0125 = 1{,}25 \cdot 10^{-3}$ mol.",
      r"$n_{\mathrm{HCl}} = n_{\mathrm{NaOH}} = 1{,}25 \cdot 10^{-3}$ mol → $C_{\mathrm{HCl}} = \dfrac{1{,}25 \cdot 10^{-3}}{0{,}010} = 0{,}125$ M.",
      r"Vậy nồng độ dung dịch HCl là 0,125 M."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 2 ─────────────────────────────
G11 += [
CH(r"Chương 2. Nitrogen và sulfur", [
  r"$\mathrm{N_2}$ có liên kết ba bền nên kém hoạt động ở nhiệt độ thường; thể hiện cả tính oxi hoá ($\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}$) và tính khử ($\mathrm{N_2 + O_2 \rightleftharpoons 2NO}$).",
  r"$\mathrm{NH_3}$ có tính base yếu và tính khử; muối ammonium tác dụng với kiềm giải phóng $\mathrm{NH_3}$ (nhận biết $\mathrm{NH_4^+}$).",
  r"$\mathrm{HNO_3}$ và $\mathrm{H_2SO_4}$ đặc có tính oxi hoá mạnh; Al, Fe, Cr bị thụ động trong hai acid đặc, nguội.",
  r"Sulfur và $\mathrm{SO_2}$ vừa có tính oxi hoá vừa có tính khử; $\mathrm{NO_x}$, $\mathrm{SO_2}$ là nguyên nhân gây mưa acid.",
 ], [
 U(r"Bài 4. Nitrogen", [
   r"<b>Trạng thái tự nhiên</b>: dạng đơn chất $\mathrm{N_2}$ chiếm khoảng 78% thể tích không khí; dạng hợp chất có trong muối nitrate (diêm tiêu $\mathrm{NaNO_3}$), protein, nucleic acid của cơ thể sống. Nitrogen (Z = 7) ở ô số 7, chu kì 2, nhóm VA; cấu hình $1s^2 2s^2 2p^3$; các số oxi hoá thường gặp: −3, 0, +1, +2, +3, +4, +5.",
   r"<b>Cấu tạo và tính chất vật lí</b>: phân tử $\mathrm{N_2}$ có <b>liên kết ba</b> $\mathrm{N \equiv N}$ (1 liên kết σ, 2 liên kết π), năng lượng liên kết rất lớn (945 kJ/mol), không phân cực. $\mathrm{N_2}$ là khí không màu, không mùi, không vị, nhẹ hơn không khí một chút, rất ít tan trong nước, không duy trì sự cháy và sự hô hấp.",
   r"<b>Tính chất hoá học</b>: ở nhiệt độ thường $\mathrm{N_2}$ khá trơ; ở nhiệt độ cao thể hiện <b>tính oxi hoá</b>: $\mathrm{N_2 + 3H_2 \xrightleftharpoons{t^\circ, p, xt} 2NH_3}$; $\mathrm{3Mg + N_2 \xrightarrow{t^\circ} Mg_3N_2}$; và <b>tính khử</b> khi gặp oxygen ở khoảng 3000 °C (hoặc tia lửa điện, sét): $\mathrm{N_2 + O_2 \rightleftharpoons 2NO}$; sau đó $\mathrm{2NO + O_2 \rightarrow 2NO_2}$ (khí màu nâu đỏ).",
   r"<b>Chu trình nitrogen</b>: vi khuẩn cố định đạm (nốt sần cây họ đậu) chuyển $\mathrm{N_2}$ thành $\mathrm{NH_4^+}$; vi khuẩn nitrate hoá chuyển $\mathrm{NH_4^+}$ thành $\mathrm{NO_3^-}$ để cây hấp thụ; xác sinh vật phân huỷ trả lại $\mathrm{NH_4^+}$; vi khuẩn phản nitrate hoá trả $\mathrm{N_2}$ về khí quyển. Mưa giông cũng tạo ra $\mathrm{NO}$ rồi $\mathrm{HNO_3}$ cung cấp đạm cho đất (“lúa chiêm lấp ló đầu bờ, hễ nghe tiếng sấm phất cờ mà lên”).",
   r"<b>Ứng dụng</b>: sản xuất ammonia, nitric acid, phân đạm; làm môi trường trơ trong luyện kim, bảo quản thực phẩm (bơm vào bao bì); nitrogen lỏng (−196 °C) dùng bảo quản mẫu sinh học, làm lạnh nhanh.",
  ], S(430, 190,
      box(155, 8, 120, 30, "N₂ (không khí)", "s f2"),
      box(15, 80, 120, 30, "NH₄⁺ trong đất"), box(295, 80, 120, 30, "NO₃⁻ trong đất"),
      box(135, 150, 160, 30, "protein động, thực vật"),
      Ar(165, 38, 95, 78), T(118, 54, "cố định đạm", "t sm", "end"),
      Ar(337, 78, 268, 40), T(312, 54, "phản nitrate hoá", "t sm", "start"),
      Ar(137, 95, 293, 95), T(215, 88, "nitrate hoá", "t sm"),
      Ar(330, 112, 272, 148), T(312, 140, "cây hấp thụ", "t sm", "start"),
      Ar(158, 148, 92, 112), T(118, 140, "phân huỷ", "t sm", "end"),
      cap="Chu trình nitrogen (đơn giản hoá) trong tự nhiên"),
  [(r"Xác định vai trò của nitrogen trong phản ứng", r"Tính số oxi hoá của N trước và sau phản ứng: số oxi hoá giảm → $\mathrm{N_2}$ là chất oxi hoá; tăng → chất khử.",
    [(r"Trong hai phản ứng $\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}$ và $\mathrm{N_2 + O_2 \rightleftharpoons 2NO}$, $\mathrm{N_2}$ đóng vai trò gì?", [
      r"Phản ứng (1): N từ 0 xuống −3 trong $\mathrm{NH_3}$ → $\mathrm{N_2}$ nhận electron, là chất oxi hoá.",
      r"Phản ứng (2): N từ 0 lên +2 trong NO → $\mathrm{N_2}$ nhường electron, là chất khử.",
      r"Vậy $\mathrm{N_2}$ vừa có tính oxi hoá (với $\mathrm{H_2}$, kim loại) vừa có tính khử (với $\mathrm{O_2}$)."])]),
   (r"Hiệu suất phản ứng tổng hợp ammonia", r"$H = \dfrac{\text{lượng thực tế}}{\text{lượng lí thuyết}} \cdot 100\%$; tính lí thuyết theo chất thiếu (so sánh tỉ lệ mol với hệ số 1 : 3). Khí ở đkc: $V = 24{,}79\,n$ (L).",
    [(r"Trộn 1 mol $\mathrm{N_2}$ với 3 mol $\mathrm{H_2}$ trong bình kín có xúc tác, đun nóng; sau phản ứng thu được 0,5 mol $\mathrm{NH_3}$. Tính hiệu suất phản ứng và tổng số mol khí sau phản ứng.", [
      r"Tỉ lệ $\mathrm{N_2 : H_2} = 1 : 3$ đúng hệ số → nếu phản ứng hoàn toàn tạo 2 mol $\mathrm{NH_3}$.",
      r"$H = \dfrac{0{,}5}{2} \cdot 100\% = 25\%$.",
      r"Cứ tạo 2 mol $\mathrm{NH_3}$ thì số mol khí giảm 2 → tạo 0,5 mol thì giảm 0,5 mol: $n_{sau} = 4 - 0{,}5 = 3{,}5$ mol.",
      r"Vậy hiệu suất là 25%, sau phản ứng có 3,5 mol khí."]),
     (r"Cần bao nhiêu lít $\mathrm{N_2}$ và $\mathrm{H_2}$ (đkc) để điều chế 3,4 g $\mathrm{NH_3}$, biết hiệu suất 25%?", [
      r"$n_{\mathrm{NH_3}} = \dfrac{3{,}4}{17} = 0{,}2$ mol → theo phương trình cần 0,1 mol $\mathrm{N_2}$ và 0,3 mol $\mathrm{H_2}$ (nếu H = 100%).",
      r"Do H = 25%: $n_{\mathrm{N_2}} = \dfrac{0{,}1}{0{,}25} = 0{,}4$ mol; $n_{\mathrm{H_2}} = 1{,}2$ mol.",
      r"$V_{\mathrm{N_2}} = 0{,}4 \cdot 24{,}79 = 9{,}916$ L; $V_{\mathrm{H_2}} = 1{,}2 \cdot 24{,}79 = 29{,}748$ L.",
      r"Vậy cần ≈ 9,92 L $\mathrm{N_2}$ và ≈ 29,75 L $\mathrm{H_2}$."])]),
  ]),
 U(r"Bài 5. Ammonia. Muối ammonium", [
   r"<b>Cấu tạo</b>: phân tử $\mathrm{NH_3}$ có dạng <b>chóp tam giác</b>, nguyên tử N ở đỉnh còn một cặp electron chưa liên kết; liên kết N–H phân cực nên phân tử phân cực. <b>Tính chất vật lí</b>: khí không màu, mùi khai, nhẹ hơn không khí, <b>tan rất nhiều</b> trong nước (tạo liên kết hydrogen với nước) – thí nghiệm “đài phun nước”; dễ hoá lỏng.",
   r"<b>Tính base yếu</b>: $\mathrm{NH_3 + H_2O \rightleftharpoons NH_4^+ + OH^-}$ (quỳ tím ẩm hoá xanh); tác dụng với acid: $\mathrm{NH_3 + HCl \rightarrow NH_4Cl}$ (khói trắng); tạo kết tủa hydroxide với dung dịch muối: $\mathrm{AlCl_3 + 3NH_3 + 3H_2O \rightarrow Al(OH)_3\downarrow + 3NH_4Cl}$. Ngoài ra $\mathrm{NH_3}$ tạo phức với $\mathrm{Cu^{2+}}$, $\mathrm{Ag^+}$ (dung dịch xanh lam đậm $[\mathrm{Cu(NH_3)_4}]^{2+}$).",
   r"<b>Tính khử</b> (N có số oxi hoá −3 thấp nhất): $\mathrm{4NH_3 + 3O_2 \xrightarrow{t^\circ} 2N_2 + 6H_2O}$; với xúc tác Pt, 850–900 °C: $\mathrm{4NH_3 + 5O_2 \xrightarrow{Pt, t^\circ} 4NO + 6H_2O}$ (giai đoạn đầu sản xuất nitric acid); $\mathrm{2NH_3 + 3CuO \xrightarrow{t^\circ} 3Cu + N_2 + 3H_2O}$.",
   r"<b>Sản xuất</b> theo quá trình Haber: $\mathrm{N_2 + 3H_2 \rightleftharpoons 2NH_3}$, $\Delta_r H^\circ_{298} = -92$ kJ; điều kiện khoảng 400–450 °C, 150–200 bar, xúc tác Fe; hoá lỏng tách $\mathrm{NH_3}$, hỗn hợp $\mathrm{N_2}$, $\mathrm{H_2}$ dư được tuần hoàn. <b>Ứng dụng</b>: sản xuất phân đạm (urea, ammonium nitrate…), nitric acid; $\mathrm{NH_3}$ lỏng làm chất làm lạnh.",
   r"<b>Muối ammonium</b> ($\mathrm{NH_4^+}$) đều tan, là chất điện li mạnh. Tác dụng với kiềm khi đun giải phóng $\mathrm{NH_3}$ mùi khai làm xanh quỳ ẩm – dùng <b>nhận biết</b>: $\mathrm{NH_4Cl + NaOH \xrightarrow{t^\circ} NaCl + NH_3\uparrow + H_2O}$. Dễ bị nhiệt phân: $\mathrm{NH_4Cl \xrightarrow{t^\circ} NH_3 + HCl}$; $\mathrm{NH_4HCO_3 \xrightarrow{t^\circ} NH_3 + CO_2 + H_2O}$ (bột nở); $\mathrm{NH_4NO_3 \xrightarrow{t^\circ} N_2O + 2H_2O}$. Không bón phân đạm ammonium cùng vôi vì mất đạm.",
  ], S(430, 170,
      C(95, 50, 13, "s f2"), T(95, 55, "N", "t b"),
      D(89, 24), D(101, 24),
      bond((95, 50), (45, 118), 0.2), bond((95, 50), (100, 138), 0.17), bond((95, 50), (150, 112), 0.2),
      C(45, 118, 10, "s f1"), C(100, 138, 10, "s f1"), C(150, 112, 10, "s f1"),
      T(45, 122, "H", "t sm"), T(100, 142, "H", "t sm"), T(150, 116, "H", "t sm"),
      P([(45, 118), (100, 138), (150, 112)], "s d"),
      T(110, 28, "cặp e tự do", "t sm", "start"),
      T(95, 164, "NH₃: chóp tam giác", "t sm b"),
      box(240, 10, 180, 32, "N₂ + 3H₂ (tỉ lệ 1 : 3)", "s f2"),
      Ar(330, 42, 330, 62), box(240, 62, 180, 40, ["400–450 °C, 150–200 bar", "xúc tác Fe"], "s"),
      Ar(330, 102, 330, 122), box(240, 122, 180, 32, "làm lạnh → NH₃ lỏng", "s f1"),
      P([(240, 26), (225, 26), (225, 138), (240, 138)], "s thin", False),
      T(220, 86, "khí dư", "t sm", "end"), T(220, 100, "quay lại", "t sm", "end"),
      cap="Cấu tạo phân tử ammonia và sơ đồ quá trình Haber"),
  [(r"Nhận biết muối ammonium", r"Dùng dung dịch kiềm (NaOH, $\mathrm{Ba(OH)_2}$), đun nhẹ: có khí mùi khai làm xanh quỳ tím ẩm → có $\mathrm{NH_4^+}$. Dùng $\mathrm{Ba(OH)_2}$ thì nhận thêm được $\mathrm{SO_4^{2-}}$ (kết tủa trắng $\mathrm{BaSO_4}$).",
    [(r"Chỉ dùng một thuốc thử, phân biệt 4 dung dịch: $\mathrm{NH_4Cl}$, $\mathrm{(NH_4)_2SO_4}$, $\mathrm{Na_2SO_4}$, NaCl.", [
      r"Chọn thuốc thử dung dịch $\mathrm{Ba(OH)_2}$, đun nhẹ từng mẫu.",
      r"$\mathrm{NH_4Cl}$: chỉ có khí mùi khai: $\mathrm{2NH_4Cl + Ba(OH)_2 \rightarrow BaCl_2 + 2NH_3\uparrow + 2H_2O}$.",
      r"$\mathrm{(NH_4)_2SO_4}$: vừa có khí mùi khai vừa có kết tủa trắng: $\mathrm{(NH_4)_2SO_4 + Ba(OH)_2 \rightarrow BaSO_4\downarrow + 2NH_3\uparrow + 2H_2O}$.",
      r"$\mathrm{Na_2SO_4}$: chỉ có kết tủa trắng: $\mathrm{Na_2SO_4 + Ba(OH)_2 \rightarrow BaSO_4\downarrow + 2NaOH}$; NaCl: không có hiện tượng.",
      r"Vậy dung dịch $\mathrm{Ba(OH)_2}$ phân biệt được cả 4 dung dịch."])]),
   (r"Bài toán muối ammonium tác dụng với kiềm", r"$\mathrm{NH_4^+ + OH^- \xrightarrow{t^\circ} NH_3 + H_2O}$ → $n_{\mathrm{NH_3}} = n_{\mathrm{NH_4^+}}$.",
    [(r"Đun nóng 5,35 g $\mathrm{NH_4Cl}$ với dung dịch NaOH dư. Tính thể tích khí $\mathrm{NH_3}$ (đkc) thu được.", [
      r"$n_{\mathrm{NH_4Cl}} = \dfrac{5{,}35}{53{,}5} = 0{,}1$ mol.",
      r"$\mathrm{NH_4Cl + NaOH \rightarrow NaCl + NH_3 + H_2O}$ → $n_{\mathrm{NH_3}} = 0{,}1$ mol.",
      r"$V = 0{,}1 \cdot 24{,}79 = 2{,}479$ L.",
      r"Vậy thu được ≈ 2,48 L khí $\mathrm{NH_3}$."])]),
  ]),
 U(r"Bài 6. Một số hợp chất của nitrogen với oxygen", [
   r"<b>Các oxide của nitrogen</b> ($\mathrm{NO_x}$): $\mathrm{N_2O}$, NO, $\mathrm{N_2O_3}$, $\mathrm{NO_2}$, $\mathrm{N_2O_4}$, $\mathrm{N_2O_5}$. NO là khí không màu, hoá nâu ngay trong không khí do tạo $\mathrm{NO_2}$ (khí nâu đỏ, độc). Nguồn phát thải: khí thải động cơ đốt trong, nhà máy nhiệt điện, sấm sét. $\mathrm{NO_x}$ gây <b>mưa acid</b> (nước mưa có pH &lt; 5,6): $\mathrm{4NO_2 + O_2 + 2H_2O \rightarrow 4HNO_3}$, và tạo sương mù quang hoá.",
   r"<b>Nitric acid</b> $\mathrm{HNO_3}$: N có số oxi hoá +5; chất lỏng không màu, bốc khói mạnh trong không khí ẩm, tan vô hạn trong nước; kém bền, khi có ánh sáng bị phân huỷ một phần: $\mathrm{4HNO_3 \rightarrow 4NO_2 + O_2 + 2H_2O}$ (dung dịch ngả vàng) nên được đựng trong chai sẫm màu.",
   r"<b>Tính acid mạnh</b>: $\mathrm{HNO_3 \rightarrow H^+ + NO_3^-}$; làm quỳ đỏ, tác dụng với base, oxide base, muối: $\mathrm{CaCO_3 + 2HNO_3 \rightarrow Ca(NO_3)_2 + CO_2 + H_2O}$. <b>Tính oxi hoá mạnh</b>: oxi hoá hầu hết kim loại (trừ Au, Pt) lên số oxi hoá cao, sản phẩm khử là $\mathrm{NO_2}$, NO, $\mathrm{N_2O}$, $\mathrm{N_2}$, $\mathrm{NH_4NO_3}$ tuỳ nồng độ và kim loại – <b>không giải phóng $\mathrm{H_2}$</b>: $\mathrm{Cu + 4HNO_3(đặc) \rightarrow Cu(NO_3)_2 + 2NO_2 + 2H_2O}$; $\mathrm{3Cu + 8HNO_3(loãng) \rightarrow 3Cu(NO_3)_2 + 2NO + 4H_2O}$; $\mathrm{Fe + 4HNO_3(loãng) \rightarrow Fe(NO_3)_3 + NO + 2H_2O}$.",
   r"Al, Fe, Cr bị <b>thụ động</b> trong $\mathrm{HNO_3}$ đặc, nguội. $\mathrm{HNO_3}$ đặc, nóng còn oxi hoá phi kim: $\mathrm{C + 4HNO_3 \xrightarrow{t^\circ} CO_2 + 4NO_2 + 2H_2O}$; $\mathrm{S + 6HNO_3 \xrightarrow{t^\circ} H_2SO_4 + 6NO_2 + 2H_2O}$.",
   r"<b>Sản xuất</b> (quá trình Ostwald): $\mathrm{NH_3 \rightarrow NO \rightarrow NO_2 \rightarrow HNO_3}$; giai đoạn cuối $\mathrm{4NO_2 + O_2 + 2H_2O \rightarrow 4HNO_3}$. <b>Ứng dụng</b>: sản xuất phân bón ($\mathrm{NH_4NO_3}$, $\mathrm{KNO_3}$), thuốc nổ, dược phẩm. <b>Hiện tượng phú dưỡng</b>: nước thải chứa nhiều $\mathrm{NO_3^-}$, $\mathrm{PO_4^{3-}}$ làm tảo phát triển mạnh, nước thiếu oxygen, sinh vật chết.",
  ], S(430, 150,
      T(215, 14, "Sản xuất nitric acid (quá trình Ostwald)", "t sm b"),
      chain(10, 26, 80, 32, 30, ["NH₃", "NO", "NO₂", "HNO₃"], "s f1"),
      T(105, 72, "+O₂, Pt", "t sm"), T(215, 72, "+O₂", "t sm"), T(325, 72, "+O₂, H₂O", "t sm"),
      box(10, 92, 200, 48, ["Cu + HNO₃ đặc", "→ NO₂ (nâu đỏ)"], "s f2"),
      box(220, 92, 200, 48, ["Cu + HNO₃ loãng", "→ NO (hoá nâu trong không khí)"], "s"),
      cap="Sơ đồ sản xuất HNO₃ và sản phẩm khử khi Cu tác dụng với HNO₃"),
  [(r"Viết phương trình kim loại tác dụng với nitric acid", r"Kim loại lên số oxi hoá cao nhất; N(+5) xuống số oxi hoá tương ứng sản phẩm khử; cân bằng bằng phương pháp thăng bằng electron; không có $\mathrm{H_2}$.",
    [(r"Hoàn thành và cân bằng: $\mathrm{Al + HNO_3(loãng) \rightarrow \dots + N_2O + H_2O}$.", [
      r"Al: $\mathrm{Al^0 \rightarrow Al^{+3} + 3e}$; N: $\mathrm{2N^{+5} + 8e \rightarrow 2N^{+1}}$ (trong $\mathrm{N_2O}$).",
      r"Bội chung nhỏ nhất 24: hệ số Al là 8, $\mathrm{N_2O}$ là 3.",
      r"$\mathrm{8Al + 30HNO_3 \rightarrow 8Al(NO_3)_3 + 3N_2O + 15H_2O}$ (N: 30 = 24 + 6; H: 30 = 30).",
      r"Vậy phương trình đã cân bằng là $\mathrm{8Al + 30HNO_3 \rightarrow 8Al(NO_3)_3 + 3N_2O + 15H_2O}$."])]),
   (r"Bài toán kim loại + $\mathrm{HNO_3}$ (bảo toàn electron)", r"Số mol electron kim loại nhường = số mol electron $\mathrm{N^{+5}}$ nhận: NO nhận 3e, $\mathrm{NO_2}$ nhận 1e, $\mathrm{N_2O}$ nhận 8e, $\mathrm{N_2}$ nhận 10e.",
    [(r"Hoà tan hết 1,92 g Cu trong dung dịch $\mathrm{HNO_3}$ loãng dư, thu được khí NO (sản phẩm khử duy nhất). Tính thể tích NO (đkc).", [
      r"$n_{\mathrm{Cu}} = \dfrac{1{,}92}{64} = 0{,}03$ mol; $\mathrm{Cu \rightarrow Cu^{2+} + 2e}$ → $n_e = 0{,}06$ mol.",
      r"$\mathrm{N^{+5} + 3e \rightarrow N^{+2}}$ → $n_{\mathrm{NO}} = \dfrac{0{,}06}{3} = 0{,}02$ mol.",
      r"$V_{\mathrm{NO}} = 0{,}02 \cdot 24{,}79 = 0{,}4958$ L.",
      r"Vậy thể tích NO ≈ 0,496 L."])]),
  ]),
 U(r"Bài 7. Sulfur và sulfur dioxide", [
   r"<b>Sulfur</b> (Z = 16) ở chu kì 3, nhóm VIA; cấu hình $[\mathrm{Ne}]3s^2 3p^4$; số oxi hoá −2, 0, +4, +6. Trạng thái tự nhiên: đơn chất ở vùng núi lửa; hợp chất trong quặng pyrite $\mathrm{FeS_2}$, thạch cao $\mathrm{CaSO_4 \cdot 2H_2O}$, protein. Sulfur là chất rắn màu vàng, không tan trong nước, tan trong một số dung môi hữu cơ; có hai dạng thù hình là sulfur tà phương và sulfur đơn tà.",
   r"<b>Tính oxi hoá</b> (tác dụng với kim loại, hydrogen): $\mathrm{Fe + S \xrightarrow{t^\circ} FeS}$; $\mathrm{H_2 + S \xrightarrow{t^\circ} H_2S}$; với thuỷ ngân ngay ở nhiệt độ thường: $\mathrm{Hg + S \rightarrow HgS}$ (dùng thu hồi thuỷ ngân rơi vãi). <b>Tính khử</b> (với phi kim mạnh hơn): $\mathrm{S + O_2 \xrightarrow{t^\circ} SO_2}$; $\mathrm{S + 3F_2 \rightarrow SF_6}$. Ứng dụng: lưu hoá cao su, sản xuất sulfuric acid, thuốc súng đen, diêm, thuốc trị nấm.",
   r"<b>Sulfur dioxide</b> $\mathrm{SO_2}$: khí không màu, mùi hắc, độc, nặng hơn không khí, tan nhiều trong nước. Là <b>oxide acid</b>: $\mathrm{SO_2 + H_2O \rightleftharpoons H_2SO_3}$; với kiềm tạo muối sulfite ($\mathrm{SO_2 + 2NaOH \rightarrow Na_2SO_3 + H_2O}$) hoặc hydrogensulfite ($\mathrm{SO_2 + NaOH \rightarrow NaHSO_3}$).",
   r"S trong $\mathrm{SO_2}$ có số oxi hoá +4 (trung gian) nên $\mathrm{SO_2}$ vừa có <b>tính khử</b>: $\mathrm{SO_2 + Br_2 + 2H_2O \rightarrow H_2SO_4 + 2HBr}$ (làm mất màu nước bromine), $\mathrm{2SO_2 + O_2 \xrightleftharpoons{V_2O_5, t^\circ} 2SO_3}$; vừa có <b>tính oxi hoá</b>: $\mathrm{SO_2 + 2H_2S \rightarrow 3S + 2H_2O}$.",
   r"<b>Điều chế</b>: phòng thí nghiệm $\mathrm{Na_2SO_3 + H_2SO_4 \rightarrow Na_2SO_4 + SO_2 + H_2O}$; công nghiệp: đốt sulfur hoặc quặng pyrite $\mathrm{4FeS_2 + 11O_2 \xrightarrow{t^\circ} 2Fe_2O_3 + 8SO_2}$. <b>Ứng dụng</b>: sản xuất $\mathrm{H_2SO_4}$, tẩy trắng giấy và bột giấy, chống nấm mốc lương thực. <b>Tác hại</b>: $\mathrm{SO_2}$ từ đốt than đá, dầu mỏ gây bệnh đường hô hấp và mưa acid ($\mathrm{2SO_2 + O_2 + 2H_2O \rightarrow 2H_2SO_4}$).",
  ], S(430, 150,
      Ar(20, 60, 420, 60, "s"),
      "".join(L(x, 54, x, 66, "s") + T(x, 46, n, "t b") + T(x, 88, sp, "t sm") for x, n, sp in ((60, "−2", "H₂S, FeS"), (160, "0", "S"), (270, "+4", "SO₂, Na₂SO₃"), (375, "+6", "SO₃, H₂SO₄"))),
      T(20, 24, "số oxi hoá của S:", "t sm g", "start"),
      box(20, 104, 80, 38, ["chỉ có", "tính khử"], "s f1"),
      box(125, 104, 190, 38, ["vừa có tính khử,", "vừa có tính oxi hoá"], "s f2"),
      box(330, 104, 90, 38, ["chỉ có", "tính oxi hoá"], "s f1"),
      cap="Các số oxi hoá của sulfur và tính chất tương ứng"),
  [(r"Viết phương trình thể hiện tính chất của S, $\mathrm{SO_2}$", r"Xác định số oxi hoá của S trước và sau: tăng → tính khử; giảm → tính oxi hoá; không đổi → tính chất của oxide acid.",
    [(r"Viết phương trình chứng minh $\mathrm{SO_2}$ là oxide acid, có tính khử và có tính oxi hoá.", [
      r"Oxide acid: $\mathrm{SO_2 + 2NaOH \rightarrow Na_2SO_3 + H_2O}$ (số oxi hoá S giữ +4).",
      r"Tính khử: $\mathrm{SO_2 + Br_2 + 2H_2O \rightarrow H_2SO_4 + 2HBr}$ (S: +4 → +6).",
      r"Tính oxi hoá: $\mathrm{SO_2 + 2H_2S \rightarrow 3S + 2H_2O}$ (S trong $\mathrm{SO_2}$: +4 → 0).",
      r"Vậy $\mathrm{SO_2}$ vừa là oxide acid, vừa có tính khử, vừa có tính oxi hoá."])]),
   (r"Bài toán $\mathrm{SO_2}$ tác dụng với dung dịch kiềm", r"Lập tỉ lệ $T = \dfrac{n_{\mathrm{NaOH}}}{n_{\mathrm{SO_2}}}$: $T \le 1$ → $\mathrm{NaHSO_3}$; $1 &lt; T &lt; 2$ → hai muối; $T \ge 2$ → $\mathrm{Na_2SO_3}$. Lập hệ theo bảo toàn S và Na.",
    [(r"Dẫn 2,479 L $\mathrm{SO_2}$ (đkc) vào 150 mL dung dịch NaOH 1 M. Tính khối lượng muối thu được.", [
      r"$n_{\mathrm{SO_2}} = 0{,}1$ mol; $n_{\mathrm{NaOH}} = 0{,}15$ mol → $T = 1{,}5$ → tạo hai muối $\mathrm{NaHSO_3}$ ($x$ mol) và $\mathrm{Na_2SO_3}$ ($y$ mol).",
      r"Bảo toàn S: $x + y = 0{,}1$; bảo toàn Na: $x + 2y = 0{,}15$ → $y = 0{,}05$; $x = 0{,}05$.",
      r"$m = 0{,}05 \cdot 104 + 0{,}05 \cdot 126 = 5{,}2 + 6{,}3 = 11{,}5$ g.",
      r"Vậy thu được 11,5 g muối (5,2 g $\mathrm{NaHSO_3}$ và 6,3 g $\mathrm{Na_2SO_3}$)."])]),
  ]),
 U(r"Bài 8. Sulfuric acid và muối sulfate", [
   r"<b>Cấu tạo, tính chất vật lí</b>: trong $\mathrm{H_2SO_4}$, S có số oxi hoá +6. Là chất lỏng sánh như dầu, không màu, không bay hơi, nặng gần gấp 2 lần nước (98% có D ≈ 1,84 g/cm³), tan vô hạn trong nước và <b>toả rất nhiều nhiệt</b>. Quy tắc pha loãng: <b>rót từ từ acid vào nước</b> và khuấy đều, tuyệt đối không làm ngược lại. Acid đặc gây bỏng nặng – phải đeo găng, kính bảo hộ.",
   r"<b>Dung dịch loãng</b> có tính acid mạnh: làm quỳ đỏ; tác dụng với kim loại đứng trước H tạo $\mathrm{H_2}$ ($\mathrm{Fe + H_2SO_4 \rightarrow FeSO_4 + H_2}$), với oxide base, base, muối ($\mathrm{BaCl_2 + H_2SO_4 \rightarrow BaSO_4\downarrow + 2HCl}$).",
   r"<b>Acid đặc</b> có tính oxi hoá mạnh: oxi hoá hầu hết kim loại (trừ Au, Pt) lên số oxi hoá cao, sản phẩm khử thường là $\mathrm{SO_2}$: $\mathrm{Cu + 2H_2SO_4 \xrightarrow{t^\circ} CuSO_4 + SO_2 + 2H_2O}$; $\mathrm{2Fe + 6H_2SO_4 \xrightarrow{t^\circ} Fe_2(SO_4)_3 + 3SO_2 + 6H_2O}$; oxi hoá phi kim: $\mathrm{C + 2H_2SO_4 \xrightarrow{t^\circ} CO_2 + 2SO_2 + 2H_2O}$. Al, Fe, Cr bị thụ động trong acid đặc, nguội. <b>Tính háo nước</b>: than hoá đường $\mathrm{C_{12}H_{22}O_{11} \xrightarrow{H_2SO_4 đặc} 12C + 11H_2O}$, làm bỏng da.",
   r"<b>Sản xuất</b> bằng phương pháp tiếp xúc: (1) tạo $\mathrm{SO_2}$ từ S hoặc $\mathrm{FeS_2}$; (2) $\mathrm{2SO_2 + O_2 \xrightleftharpoons{V_2O_5, 450^\circ C} 2SO_3}$; (3) hấp thụ $\mathrm{SO_3}$ bằng $\mathrm{H_2SO_4}$ 98% tạo oleum $\mathrm{H_2SO_4 \cdot nSO_3}$, rồi pha loãng oleum bằng nước được $\mathrm{H_2SO_4}$. Không hấp thụ $\mathrm{SO_3}$ trực tiếp bằng nước vì tạo sương mù acid.",
   r"<b>Muối sulfate</b>: $\mathrm{BaSO_4}$ (không tan, chất cản quang khi chụp X-quang dạ dày), $\mathrm{CaSO_4}$ (thạch cao – bó bột, sản xuất xi măng), $\mathrm{MgSO_4}$ (thuốc nhuận tràng, phân bón), $\mathrm{CuSO_4}$ (thuốc diệt nấm), phèn chua $\mathrm{KAl(SO_4)_2 \cdot 12H_2O}$. <b>Nhận biết ion sulfate</b> bằng dung dịch chứa $\mathrm{Ba^{2+}}$: kết tủa trắng $\mathrm{BaSO_4}$ không tan trong acid: $\mathrm{Ba^{2+} + SO_4^{2-} \rightarrow BaSO_4\downarrow}$.",
  ], S(430, 160,
      T(215, 14, "Sản xuất H₂SO₄ bằng phương pháp tiếp xúc", "t sm b"),
      chain(8, 26, 72, 36, 15, ["S, FeS₂", "SO₂", "SO₃", "oleum", "H₂SO₄"], "s f1"),
      T(87, 80, "+O₂, t°", "t sm"), T(260, 80, "+H₂SO₄ 98%", "t sm"), T(173, 96, "+O₂, V₂O₅", "t sm"), T(173, 110, "450 °C", "t sm"), T(347, 96, "+H₂O", "t sm"),
      box(60, 118, 310, 34, "Pha loãng: rót từ từ ACID vào NƯỚC, khuấy đều", "s f2"),
      cap="Các giai đoạn sản xuất sulfuric acid và quy tắc pha loãng"),
  [(r"Kim loại tác dụng với $\mathrm{H_2SO_4}$ đặc (bảo toàn electron)", r"Kim loại lên số oxi hoá cao nhất; $\mathrm{S^{+6} + 2e \rightarrow S^{+4}}$ ($\mathrm{SO_2}$): $n_{\mathrm{SO_2}} = \dfrac{n_e}{2}$; muối sulfate có $n_{\mathrm{SO_4^{2-}}} = n_{\mathrm{SO_2}}$.",
    [(r"Cho 6,4 g Cu tác dụng hết với $\mathrm{H_2SO_4}$ đặc, nóng dư. Tính thể tích $\mathrm{SO_2}$ (đkc) và khối lượng muối.", [
      r"$n_{\mathrm{Cu}} = 0{,}1$ mol; $\mathrm{Cu + 2H_2SO_4 \xrightarrow{t^\circ} CuSO_4 + SO_2 + 2H_2O}$.",
      r"$n_{\mathrm{SO_2}} = n_{\mathrm{CuSO_4}} = 0{,}1$ mol → $V = 2{,}479$ L; $m_{\mathrm{CuSO_4}} = 0{,}1 \cdot 160 = 16$ g.",
      r"Vậy thu được ≈ 2,48 L $\mathrm{SO_2}$ và 16 g $\mathrm{CuSO_4}$."]),
     (r"Hoà tan 5,6 g Fe trong $\mathrm{H_2SO_4}$ đặc, nóng dư. Tính thể tích $\mathrm{SO_2}$ (đkc).", [
      r"$n_{\mathrm{Fe}} = 0{,}1$ mol; $\mathrm{Fe \rightarrow Fe^{3+} + 3e}$ → $n_e = 0{,}3$ mol.",
      r"$n_{\mathrm{SO_2}} = \dfrac{0{,}3}{2} = 0{,}15$ mol → $V = 0{,}15 \cdot 24{,}79 \approx 3{,}72$ L.",
      r"Vậy thể tích $\mathrm{SO_2}$ ≈ 3,72 L."])]),
   (r"Bài toán sản xuất sulfuric acid", r"Lập sơ đồ bảo toàn nguyên tố S: $\mathrm{FeS_2 \rightarrow 2H_2SO_4}$; $\mathrm{S \rightarrow H_2SO_4}$; nhân với hiệu suất toàn quá trình.",
    [(r"Từ 1 tấn quặng chứa 60% $\mathrm{FeS_2}$ sản xuất được bao nhiêu tấn $\mathrm{H_2SO_4}$, biết hiệu suất cả quá trình là 80%?", [
      r"Khối lượng $\mathrm{FeS_2}$: $1 \cdot 0{,}6 = 0{,}6$ tấn.",
      r"Sơ đồ: $\mathrm{FeS_2 \rightarrow 2H_2SO_4}$: cứ 120 tấn $\mathrm{FeS_2}$ tạo $2 \cdot 98 = 196$ tấn $\mathrm{H_2SO_4}$.",
      r"$m_{\mathrm{H_2SO_4}} = \dfrac{0{,}6 \cdot 196}{120} \cdot 0{,}8 = 0{,}784$ tấn.",
      r"Vậy thu được 0,784 tấn $\mathrm{H_2SO_4}$."])]),
  ]),
 ]),
]

def mol(atoms, bonds, k=0.3):
    """Công thức cấu tạo: atoms = {tên: (x, y, nhãn)}, bonds = [(a, b) hoặc (a, b, 2) liên kết đôi]."""
    out = ""
    for bd in bonds:
        p, q = atoms[bd[0]][:2], atoms[bd[1]][:2]
        if len(bd) > 2 and bd[2] == 2:
            dx, dy = q[0] - p[0], q[1] - p[1]; ln = math.hypot(dx, dy); nx, ny = -dy / ln * 2.5, dx / ln * 2.5
            out += bond((p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), k) + bond((p[0] - nx, p[1] - ny), (q[0] - nx, q[1] - ny), k)
        else: out += bond(p, q, k)
    for x, y, lb in atoms.values(): out += T(x, y + 5, lb, "t sm b")
    return out

# ───────────────────────────── CHƯƠNG 3 ─────────────────────────────
G11 += [
CH(r"Chương 3. Đại cương về hoá học hữu cơ", [
  r"Hợp chất hữu cơ là hợp chất của carbon (trừ CO, $\mathrm{CO_2}$, muối carbonate, cyanide, carbide…); gồm hydrocarbon và dẫn xuất của hydrocarbon.",
  r"Tách biệt, tinh chế bằng chưng cất, chiết, kết tinh, sắc kí cột; xác định nhóm chức bằng phổ hồng ngoại (IR), phân tử khối bằng phổ khối lượng (MS).",
  r"Lập công thức phân tử: từ % khối lượng tính tỉ lệ $x : y : z = \dfrac{\%C}{12} : \dfrac{\%H}{1} : \dfrac{\%O}{16}$ → công thức đơn giản nhất → kết hợp $M$.",
  r"Thuyết cấu tạo hoá học; đồng đẳng (hơn kém nhau một hay nhiều nhóm $\mathrm{CH_2}$) và đồng phân (cùng công thức phân tử, khác cấu tạo).",
 ], [
 U(r"Bài 10. Hợp chất hữu cơ và hoá học hữu cơ", [
   r"<b>Hợp chất hữu cơ</b> là hợp chất của carbon (trừ một số hợp chất như CO, $\mathrm{CO_2}$, $\mathrm{H_2CO_3}$, muối carbonate, muối cyanide, muối carbide…). <b>Hoá học hữu cơ</b> nghiên cứu các hợp chất hữu cơ. Thành phần chủ yếu: C, H; thường có thêm O, N, S, halogen…",
   r"<b>Đặc điểm chung</b>: liên kết trong phân tử chủ yếu là <b>liên kết cộng hoá trị</b>; thường có nhiệt độ nóng chảy, nhiệt độ sôi thấp, dễ bay hơi; thường không tan hoặc ít tan trong nước, tan trong dung môi hữu cơ; kém bền nhiệt, dễ cháy; phản ứng thường xảy ra chậm, không hoàn toàn, theo nhiều hướng tạo hỗn hợp sản phẩm.",
   r"<b>Phân loại</b>: <b>hydrocarbon</b> (chỉ chứa C, H): alkane, alkene, alkyne, arene…; <b>dẫn xuất của hydrocarbon</b> (có thêm nguyên tố khác): dẫn xuất halogen, alcohol, phenol, aldehyde, ketone, carboxylic acid, ester, amine… <b>Nhóm chức</b> là nguyên tử hoặc nhóm nguyên tử gây ra tính chất hoá học đặc trưng: –OH (alcohol, phenol), –CHO (aldehyde), &gt;C=O (ketone), –COOH (carboxylic acid), –COO– (ester), $\mathrm{-NH_2}$ (amine).",
   r"<b>Phổ hồng ngoại (IR)</b>: chiếu bức xạ hồng ngoại qua mẫu, mỗi loại liên kết hấp thụ ở vùng số sóng đặc trưng, tạo các <b>peak</b> (tín hiệu) trên phổ. Dựa vào peak đặc trưng xác định nhóm chức: liên kết O–H alcohol ≈ 3650–3200 cm⁻¹ (peak rộng); C=O ≈ 1750–1670 cm⁻¹ (peak mạnh); O–H của acid ≈ 3300–2500 cm⁻¹ (rất rộng).",
  ], S(430, 168,
      table(15, 10, [["Loại hợp chất", "Liên kết đặc trưng", "Số sóng (cm⁻¹)"], ["alcohol", "O–H", "3650–3200"], ["aldehyde", "C=O; C–H (CHO)", "1740–1720; 2900–2700"],
                     ["ketone", "C=O", "1725–1700"], ["carboxylic acid", "O–H; C=O", "3300–2500; 1725–1700"], ["ester", "C=O", "1750–1735"]], [110, 120, 170], 22),
      T(215, 160, "Peak trên phổ IR cho biết nhóm chức có trong phân tử", "t sm g"),
      cap="Một số vùng hấp thụ đặc trưng trên phổ hồng ngoại"),
  [(r"Phân loại hợp chất hữu cơ", r"Loại bỏ các chất vô cơ chứa C (CO, $\mathrm{CO_2}$, carbonate…); chỉ chứa C, H → hydrocarbon; có thêm nguyên tố khác → dẫn xuất; nhận nhóm chức để gọi loại hợp chất.",
    [(r"Cho các chất: $\mathrm{CH_4}$, $\mathrm{CO_2}$, $\mathrm{C_2H_5OH}$, $\mathrm{CaCO_3}$, $\mathrm{CH_3COOH}$, $\mathrm{C_6H_6}$, $\mathrm{CH_3Cl}$. Chất nào là hydrocarbon, chất nào là dẫn xuất hydrocarbon?", [
      r"$\mathrm{CO_2}$, $\mathrm{CaCO_3}$ là hợp chất vô cơ (dù chứa carbon).",
      r"Hydrocarbon (chỉ có C, H): $\mathrm{CH_4}$, $\mathrm{C_6H_6}$.",
      r"Dẫn xuất: $\mathrm{C_2H_5OH}$ (alcohol, nhóm –OH), $\mathrm{CH_3COOH}$ (carboxylic acid, –COOH), $\mathrm{CH_3Cl}$ (dẫn xuất halogen).",
      r"Vậy có 2 hydrocarbon, 3 dẫn xuất hydrocarbon và 2 chất vô cơ."])]),
   (r"Dùng phổ IR xác định nhóm chức", r"Đối chiếu peak trên phổ với bảng số sóng: peak rộng ~3300 → O–H; peak mạnh ~1700 → C=O; có cả O–H rất rộng (3300–2500) và C=O → –COOH.",
    [(r"Phổ IR của chất X ($\mathrm{C_3H_6O}$) có peak mạnh ở 1715 cm⁻¹ và không có peak trong vùng 3650–3200 cm⁻¹, cũng không có peak ở 2900–2700 cm⁻¹. X thuộc loại hợp chất nào?", [
      r"Peak 1715 cm⁻¹ → có liên kết C=O.",
      r"Không có peak O–H → không phải alcohol hay acid; không có peak C–H của nhóm CHO → không phải aldehyde.",
      r"Vậy X là ketone, cụ thể là acetone $\mathrm{CH_3COCH_3}$."])]),
  ]),
 U(r"Bài 11. Phương pháp tách biệt và tinh chế hợp chất hữu cơ", [
   r"<b>Phương pháp chưng cất</b>: dựa vào sự khác nhau về <b>nhiệt độ sôi</b> của các chất trong hỗn hợp lỏng. Đun nóng, chất có nhiệt độ sôi thấp hơn hoá hơi trước, đi qua ống sinh hàn ngưng tụ lại và được thu riêng. Có chưng cất thường, chưng cất phân đoạn (dầu mỏ), chưng cất áp suất thấp, chưng cất lôi cuốn hơi nước (tinh dầu).",
   r"<b>Phương pháp chiết</b>: dựa vào sự khác nhau về <b>độ tan</b> của chất trong hai dung môi không trộn lẫn. <i>Chiết lỏng – lỏng</i>: dùng phễu chiết tách hai lớp chất lỏng (ví dụ tách tinh dầu ra khỏi nước); <i>chiết lỏng – rắn</i>: dùng dung môi hoà tan chất cần tách từ hỗn hợp rắn (ngâm rượu thuốc, pha trà, cà phê).",
   r"<b>Phương pháp kết tinh</b>: dựa vào sự khác nhau về <b>độ tan theo nhiệt độ</b>. Hoà tan chất rắn vào dung môi nóng đến bão hoà, lọc bỏ tạp chất không tan, để nguội cho chất cần tinh chế kết tinh, lọc lấy tinh thể. Ví dụ: làm đường cát, muối kết tinh, tinh chế benzoic acid.",
   r"<b>Sắc kí cột</b>: dựa vào sự phân bố khác nhau của các chất giữa <b>pha tĩnh</b> (chất hấp phụ rắn như silica gel nhồi trong cột) và <b>pha động</b> (dung môi chảy qua cột). Chất bị hấp phụ yếu đi ra trước, chất bị hấp phụ mạnh đi ra sau, nhờ đó được tách riêng; dùng tách các chất màu, chất có tính chất gần giống nhau, lượng nhỏ.",
  ], S(430, 192,
      C(80, 115, 32, "s"), T(80, 124, "hỗn hợp", "t sm"),
      L(72, 85, 72, 45, "s"), L(88, 85, 88, 45, "s"), L(70, 45, 90, 45, "s"),
      L(80, 18, 80, 60, "s a"), C(80, 63, 3, "s a"), T(96, 22, "nhiệt kế", "t sm", "start"),
      L(88, 60, 300, 130, "s"),
      P([(116.9, 80.1), (266.9, 129.6), (273.1, 110.6), (123.1, 61.1)], "s f2"),
      L(88, 60, 300, 130, "s"),
      Ar(128, 62, 128, 40, "s a"), T(136, 40, "nước ra", "t sm", "start"),
      Ar(250, 152, 250, 127, "s a"), T(240, 166, "nước vào", "t sm"),
      T(232, 72, "ống sinh hàn", "t sm", "start"),
      L(300, 130, 300, 145, "s"), C(300, 162, 17, "s f1"), T(325, 166, "sản phẩm", "t sm", "start"),
      P([(68, 176), (80, 152), (92, 176)], "s a"), T(80, 189, "đun nóng", "t sm"),
      cap="Sơ đồ dụng cụ chưng cất thường"),
  [(r"Chọn phương pháp tách biệt, tinh chế", r"Hỗn hợp lỏng tan lẫn, nhiệt độ sôi khác nhau → chưng cất; hai chất lỏng không trộn lẫn hoặc chất tan khác nhau trong hai dung môi → chiết; chất rắn có độ tan thay đổi theo nhiệt độ → kết tinh; lượng nhỏ, tính chất gần nhau → sắc kí cột.",
    [(r"Chọn phương pháp thích hợp: (a) tách ethanol (sôi ở 78 °C) khỏi nước; (b) tách lớp dầu ăn khỏi nước; (c) thu đường từ nước mía; (d) tách các sắc tố trong lá cây.", [
      r"(a) Ethanol và nước tan lẫn, nhiệt độ sôi khác nhau → chưng cất.",
      r"(b) Dầu ăn không tan trong nước, tạo hai lớp → chiết lỏng – lỏng bằng phễu chiết.",
      r"(c) Đường tan nhiều trong nước nóng, ít hơn khi nguội → cô đặc rồi kết tinh.",
      r"(d) Các sắc tố có tính chất gần nhau, lượng nhỏ → sắc kí cột.",
      r"Vậy (a) chưng cất, (b) chiết, (c) kết tinh, (d) sắc kí cột."]),
     (r"Vì sao khi ngâm rượu thuốc người ta dùng rượu (ethanol) mà không dùng nước?", [
      r"Nhiều hoạt chất hữu cơ trong dược liệu tan tốt trong ethanol hơn trong nước.",
      r"Ngâm dược liệu trong ethanol là chiết lỏng – rắn, hoạt chất chuyển vào dung môi.",
      r"Vậy dùng ethanol để chiết được nhiều hoạt chất hơn (đồng thời ethanol có tác dụng bảo quản)."])]),
  ]),
 U(r"Bài 12. Công thức phân tử hợp chất hữu cơ", [
   r"<b>Công thức phân tử</b> cho biết số nguyên tử mỗi nguyên tố trong phân tử (ví dụ $\mathrm{C_2H_4O_2}$). <b>Công thức đơn giản nhất</b> cho biết tỉ lệ tối giản số nguyên tử các nguyên tố ($\mathrm{CH_2O}$). Công thức phân tử $= (\text{công thức đơn giản nhất})_n$; một số chất có công thức phân tử trùng công thức đơn giản nhất ($\mathrm{CH_4}$, $\mathrm{C_2H_6O}$).",
   r"<b>Xác định phân tử khối bằng phổ khối lượng (MS)</b>: phân tử bị bắn phá thành ion phân tử $[\mathrm{M}]^+$ và các mảnh ion. Peak ion phân tử thường là peak có giá trị $m/z$ <b>lớn nhất</b> và bằng phân tử khối của chất. Ví dụ phổ MS của ethanol có peak $[\mathrm{M}]^+$ tại $m/z = 46$.",
   r"<b>Lập công thức phân tử</b> hợp chất $\mathrm{C_xH_yO_z}$ từ phần trăm khối lượng: $x : y : z = \dfrac{\%C}{12} : \dfrac{\%H}{1} : \dfrac{\%O}{16}$, đưa về tỉ lệ số nguyên tối giản → công thức đơn giản nhất; dùng $M$ tìm $n$. Hoặc tính trực tiếp $x = \dfrac{M \cdot \%C}{12 \cdot 100}$, $y = \dfrac{M \cdot \%H}{100}$, $z = \dfrac{M \cdot \%O}{16 \cdot 100}$.",
   r"<b>Từ phản ứng đốt cháy</b>: $n_C = n_{\mathrm{CO_2}}$; $n_H = 2n_{\mathrm{H_2O}}$; $m_O = m_{\text{chất}} - m_C - m_H$ (nếu $m_O = 0$ thì chất không có oxygen). Lưu ý: % các nguyên tố cộng lại phải bằng 100%.",
  ], S(430, 175,
      axes(40, 140, 380, 125, "m/z", "cường độ tương đối (%)"),
      "".join(R(40 + (m - 10) * 9.5 - 3, 140 - 1.1 * i, 6, 1.1 * i, "s f1") for m, i in ((15, 10), (27, 22), (29, 24), (31, 100), (45, 50))),
      R(40 + 36 * 9.5 - 3, 140 - 1.1 * 22, 6, 1.1 * 22, "s f2"),
      "".join(T(40 + (m - 10) * 9.5, 156, str(m), "t sm") for m in (15, 27, 31, 46)),
      T(40 + 19 * 9.5, 156, "29", "t sm g"), T(40 + 35 * 9.5, 80, "45", "t sm g"),
      Ar(402, 66, 386, 110, "s a"), T(415, 58, "[M]⁺: m/z = 46", "t sm a", "end"),
      T(230, 172, "Phổ khối lượng của ethanol (M = 46)", "t sm b"),
      cap="Phổ khối lượng (đơn giản hoá) của ethanol: peak ion phân tử ở m/z = 46"),
  [(r"Lập công thức phân tử từ phần trăm khối lượng và $M$", r"Tính tỉ lệ mol nguyên tử → công thức đơn giản nhất $\mathrm{(C_aH_bO_c)}$; giải $(12a + b + 16c)\cdot n = M$.",
    [(r"Chất X chứa 40,00% C; 6,67% H, còn lại là O. Phổ MS của X có peak ion phân tử ở $m/z = 60$. Tìm công thức phân tử X.", [
      r"$\%O = 100 - 40 - 6{,}67 = 53{,}33\%$.",
      r"$x : y : z = \dfrac{40}{12} : \dfrac{6{,}67}{1} : \dfrac{53{,}33}{16} = 3{,}33 : 6{,}67 : 3{,}33 = 1 : 2 : 1$ → công thức đơn giản nhất $\mathrm{CH_2O}$.",
      r"$M = 60 \Rightarrow 30n = 60 \Rightarrow n = 2$.",
      r"Vậy công thức phân tử của X là $\mathrm{C_2H_4O_2}$."])]),
   (r"Lập công thức phân tử từ phản ứng đốt cháy", r"$n_C = n_{\mathrm{CO_2}}$, $n_H = 2n_{\mathrm{H_2O}}$, $m_O = m - 12n_C - n_H$; lập tỉ lệ $n_C : n_H : n_O$.",
    [(r"Đốt cháy hoàn toàn 2,3 g chất hữu cơ A thu được 4,4 g $\mathrm{CO_2}$ và 2,7 g $\mathrm{H_2O}$. Phổ MS của A có peak $[\mathrm{M}]^+$ ở $m/z = 46$. Tìm công thức phân tử A.", [
      r"$n_C = n_{\mathrm{CO_2}} = 0{,}1$ mol; $n_H = 2 \cdot \dfrac{2{,}7}{18} = 0{,}3$ mol.",
      r"$m_O = 2{,}3 - 0{,}1 \cdot 12 - 0{,}3 = 0{,}8$ g → $n_O = 0{,}05$ mol.",
      r"$n_C : n_H : n_O = 0{,}1 : 0{,}3 : 0{,}05 = 2 : 6 : 1$ → $\mathrm{(C_2H_6O)_n}$; $46n = 46 \Rightarrow n = 1$.",
      r"Vậy A có công thức phân tử $\mathrm{C_2H_6O}$."])]),
  ]),
 U(r"Bài 13. Cấu tạo hoá học hợp chất hữu cơ", [
   r"<b>Thuyết cấu tạo hoá học</b>: (1) trong phân tử, các nguyên tử liên kết với nhau theo đúng hoá trị và theo một <b>thứ tự nhất định</b> – thứ tự đó là cấu tạo hoá học; thay đổi thứ tự sẽ tạo chất khác. (2) Carbon có hoá trị IV; các nguyên tử C có thể liên kết với nhau tạo mạch thẳng (không nhánh), mạch nhánh hoặc mạch vòng. (3) Tính chất của chất phụ thuộc vào <b>thành phần phân tử</b> và <b>cấu tạo hoá học</b>.",
   r"<b>Công thức cấu tạo</b> biểu diễn thứ tự và cách liên kết các nguyên tử: dạng <i>đầy đủ</i> (biểu diễn mọi liên kết), <i>thu gọn</i> (viết gộp nguyên tử C với các H liên kết với nó: $\mathrm{CH_3-CH_2-OH}$ hay $\mathrm{CH_3CH_2OH}$), <i>khung phân tử</i> (chỉ vẽ mạch carbon dạng đường gấp khúc, không ghi C và H gắn với C).",
   r"<b>Đồng đẳng</b>: các chất hữu cơ có tính chất hoá học tương tự nhau, thành phần phân tử hơn kém nhau một hay nhiều nhóm $\mathrm{CH_2}$, hợp thành dãy đồng đẳng. Ví dụ $\mathrm{CH_4}$, $\mathrm{C_2H_6}$, $\mathrm{C_3H_8}$… (dãy alkane $\mathrm{C_nH_{2n+2}}$).",
   r"<b>Đồng phân</b>: các chất khác nhau có cùng công thức phân tử. <b>Đồng phân cấu tạo</b> gồm: đồng phân <i>mạch carbon</i> (butane và isobutane $\mathrm{C_4H_{10}}$), đồng phân <i>vị trí nhóm chức</i> (propan-1-ol và propan-2-ol), đồng phân <i>loại nhóm chức</i> (ethanol $\mathrm{C_2H_5OH}$ và dimethyl ether $\mathrm{CH_3OCH_3}$). Ngoài ra còn có đồng phân lập thể (ví dụ đồng phân hình học cis – trans).",
  ], S(430, 175,
      mol({"h1": (20, 70, "H"), "c1": (52, 70, "C"), "c2": (84, 70, "C"), "o": (116, 70, "O"), "h2": (148, 70, "H"),
           "a": (52, 38, "H"), "b": (52, 102, "H"), "c": (84, 38, "H"), "d": (84, 102, "H")},
          [("h1", "c1"), ("c1", "c2"), ("c2", "o"), ("o", "h2"), ("c1", "a"), ("c1", "b"), ("c2", "c"), ("c2", "d")]),
      mol({"h1": (250, 70, "H"), "c1": (282, 70, "C"), "o": (314, 70, "O"), "c2": (346, 70, "C"), "h2": (378, 70, "H"),
           "a": (282, 38, "H"), "b": (282, 102, "H"), "c": (346, 38, "H"), "d": (346, 102, "H")},
          [("h1", "c1"), ("c1", "o"), ("o", "c2"), ("c2", "h2"), ("c1", "a"), ("c1", "b"), ("c2", "c"), ("c2", "d")]),
      T(84, 128, "ethanol", "t sm b"), T(84, 144, "lỏng, sôi ở 78 °C", "t sm"),
      T(314, 128, "dimethyl ether", "t sm b"), T(314, 144, "khí, sôi ở −24 °C", "t sm"),
      L(200, 30, 200, 150, "s d"),
      T(215, 168, "Cùng C₂H₆O, khác cấu tạo → hai chất đồng phân", "t sm a"),
      cap="Hai đồng phân có công thức phân tử C₂H₆O"),
  [(r"Viết đồng phân cấu tạo", r"Tính độ bất bão hoà; lần lượt xét: loại nhóm chức có thể có → mạch carbon (thẳng, nhánh) → vị trí nhóm chức; tránh viết trùng.",
    [(r"Viết các đồng phân cấu tạo của $\mathrm{C_4H_{10}}$ và của $\mathrm{C_3H_8O}$.", [
      r"$\mathrm{C_4H_{10}}$ chỉ có liên kết đơn, khác nhau ở mạch carbon: $\mathrm{CH_3-CH_2-CH_2-CH_3}$ (butane) và $\mathrm{CH_3-CH(CH_3)-CH_3}$ (2-methylpropane).",
      r"$\mathrm{C_3H_8O}$ no: alcohol $\mathrm{CH_3CH_2CH_2OH}$ (propan-1-ol), $\mathrm{CH_3CH(OH)CH_3}$ (propan-2-ol); ether $\mathrm{CH_3-O-CH_2CH_3}$ (ethyl methyl ether).",
      r"Vậy $\mathrm{C_4H_{10}}$ có 2 đồng phân, $\mathrm{C_3H_8O}$ có 3 đồng phân cấu tạo."])]),
   (r"Nhận ra chất đồng đẳng, đồng phân", r"Đồng đẳng: cùng loại (cùng nhóm chức, cấu tạo tương tự), hơn kém $k$ nhóm $\mathrm{CH_2}$; đồng phân: cùng công thức phân tử nhưng cấu tạo khác.",
    [(r"Cho các chất: (1) $\mathrm{CH_3OH}$; (2) $\mathrm{CH_3CH_2OH}$; (3) $\mathrm{CH_3OCH_3}$; (4) $\mathrm{CH_3CH_2CH_2OH}$. Cặp nào là đồng đẳng, cặp nào là đồng phân?", [
      r"(1), (2), (4) đều là alcohol no, đơn chức, hơn kém nhau nhóm $\mathrm{CH_2}$ → đồng đẳng của nhau.",
      r"(2) và (3) cùng công thức $\mathrm{C_2H_6O}$ nhưng khác nhóm chức → đồng phân.",
      r"Vậy (1), (2), (4) là đồng đẳng; (2) và (3) là đồng phân."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 4 ─────────────────────────────
G11 += [
CH(r"Chương 4. Hydrocarbon", [
  r"Alkane $\mathrm{C_nH_{2n+2}}$ (chỉ liên kết đơn): phản ứng thế halogen, cracking, reforming, cháy ($n_{\mathrm{H_2O}} > n_{\mathrm{CO_2}}$).",
  r"Alkene $\mathrm{C_nH_{2n}}$, alkyne $\mathrm{C_nH_{2n-2}}$: phản ứng cộng ($\mathrm{H_2}$, $\mathrm{Br_2}$, HX theo Markovnikov, $\mathrm{H_2O}$), trùng hợp, oxi hoá; alk-1-yne tạo kết tủa với $\mathrm{AgNO_3/NH_3}$.",
  r"Arene (benzene $\mathrm{C_6H_6}$, toluene…): dễ thế (halogen, nitro hoá), khó cộng, bền với chất oxi hoá; toluene bị $\mathrm{KMnO_4}$ oxi hoá khi đun nóng.",
 ], [
 U(r"Bài 15. Alkane", [
   r"<b>Khái niệm</b>: alkane là hydrocarbon <b>no, mạch hở</b>, chỉ chứa liên kết đơn C–C và C–H; công thức chung $\mathrm{C_nH_{2n+2}}$ ($n \ge 1$). Mỗi nguyên tử C tạo 4 liên kết σ hướng về 4 đỉnh tứ diện (góc ≈ 109,5°), nên mạch carbon có dạng gấp khúc. Mười alkane mạch thẳng đầu: methane, ethane, propane, butane, pentane, hexane, heptane, octane, nonane, decane.",
   r"<b>Danh pháp thay thế</b>: chọn mạch chính là mạch carbon dài nhất, nhiều nhánh nhất; đánh số từ đầu gần nhánh hơn; tên = <b>số chỉ vị trí – tên nhánh + tên mạch chính + ane</b> (nhiều nhánh giống nhau dùng di, tri; khác nhau xếp theo thứ tự chữ cái). Gốc alkyl: $\mathrm{CH_3-}$ methyl, $\mathrm{C_2H_5-}$ ethyl, $\mathrm{(CH_3)_2CH-}$ isopropyl. Ví dụ $\mathrm{CH_3-CH(CH_3)-CH_2-CH_3}$: 2-methylbutane.",
   r"<b>Tính chất vật lí</b>: ở điều kiện thường, $\mathrm{C_1}$–$\mathrm{C_4}$ ở thể khí, $\mathrm{C_5}$–$\mathrm{C_{17}}$ thể lỏng, từ $\mathrm{C_{18}}$ thể rắn; nhiệt độ sôi tăng theo phân tử khối; nhẹ hơn nước, không tan trong nước, tan trong dung môi hữu cơ.",
   r"<b>Tính chất hoá học</b>: ở nhiệt độ thường alkane khá trơ (không làm mất màu nước bromine, dung dịch $\mathrm{KMnO_4}$). <b>Phản ứng thế halogen</b> (ánh sáng hoặc đun nóng): $\mathrm{CH_4 + Cl_2 \xrightarrow{as} CH_3Cl + HCl}$; nguyên tử H ở carbon bậc cao hơn dễ bị thế hơn ($\mathrm{CH_3CH_2CH_3}$ tạo sản phẩm chính 2-chloropropane). <b>Cracking</b>: $\mathrm{C_4H_{10} \xrightarrow{t^\circ, xt} CH_4 + C_3H_6}$; <b>reforming</b>: chuyển alkane mạch thẳng thành mạch nhánh hoặc mạch vòng để tăng chỉ số octane của xăng.",
   r"<b>Phản ứng cháy</b> toả nhiều nhiệt: $\mathrm{C_nH_{2n+2} + \dfrac{3n+1}{2}O_2 \xrightarrow{t^\circ} nCO_2 + (n+1)H_2O}$, luôn có $n_{\mathrm{H_2O}} > n_{\mathrm{CO_2}}$ và $n_{alkane} = n_{\mathrm{H_2O}} - n_{\mathrm{CO_2}}$. Ví dụ $\mathrm{C_3H_8 + 5O_2 \rightarrow 3CO_2 + 4H_2O}$. <b>Ứng dụng</b>: nhiên liệu (khí thiên nhiên, khí đốt hoá lỏng LPG, xăng, dầu), dung môi, nguyên liệu hoá dầu. Đốt cháy không hoàn toàn sinh CO rất độc; khí thải gây hiệu ứng nhà kính.",
  ], S(430, 168,
      table(10, 8, [["CTPT", "Tên", "CTPT", "Tên"], ["CH₄", "methane", "C₆H₁₄", "hexane"], ["C₂H₆", "ethane", "C₇H₁₆", "heptane"], ["C₃H₈", "propane", "C₈H₁₈", "octane"],
                   ["C₄H₁₀", "butane", "C₉H₂₀", "nonane"], ["C₅H₁₂", "pentane", "C₁₀H₂₂", "decane"]], [56, 74, 56, 74], 22),
      T(140, 160, "Mười alkane mạch thẳng đầu tiên", "t sm g"),
      bond((362, 72), (362, 24), 0.22), bond((362, 72), (318, 104), 0.22), bond((362, 72), (406, 104), 0.22),
      L(366, 80, 376, 112, "s d"),
      T(362, 77, "C", "t b"), T(362, 22, "H", "t sm b"), T(312, 110, "H", "t sm b"), T(412, 110, "H", "t sm b"), T(379, 126, "H", "t sm b"),
      T(362, 148, "CH₄: tứ diện đều", "t sm b"), T(362, 163, "góc HCH ≈ 109,5°", "t sm"),
      cap="Tên mười alkane đầu dãy đồng đẳng và cấu trúc tứ diện của methane"),
  [(r"Gọi tên alkane theo danh pháp thay thế", r"Chọn mạch dài nhất (nhiều nhánh nhất) → đánh số từ đầu gần nhánh → ghép: vị trí–tên nhánh (theo vần chữ cái) + tên mạch chính.",
    [(r"Gọi tên: (a) $\mathrm{CH_3-CH(CH_3)-CH_2-CH_3}$; (b) $\mathrm{CH_3-CH(CH_3)-CH(CH_3)-CH_2-CH_3}$; (c) $\mathrm{(CH_3)_3C-CH_3}$.", [
      r"(a) Mạch chính 4C (butane), nhánh methyl ở C2 → 2-methylbutane.",
      r"(b) Mạch chính 5C (pentane), đánh số từ trái: hai nhánh methyl ở C2, C3 → 2,3-dimethylpentane.",
      r"(c) Mạch chính 3C (propane), hai nhánh methyl cùng ở C2 → 2,2-dimethylpropane.",
      r"Vậy tên lần lượt là 2-methylbutane, 2,3-dimethylpentane, 2,2-dimethylpropane."])]),
   (r"Bài toán đốt cháy alkane", r"$n_{alkane} = n_{\mathrm{H_2O}} - n_{\mathrm{CO_2}}$; số C $= \dfrac{n_{\mathrm{CO_2}}}{n_{alkane}}$.",
    [(r"Đốt cháy hoàn toàn một alkane X thu được 6,6 g $\mathrm{CO_2}$ và 3,6 g $\mathrm{H_2O}$. Tìm công thức phân tử của X.", [
      r"$n_{\mathrm{CO_2}} = \dfrac{6{,}6}{44} = 0{,}15$ mol; $n_{\mathrm{H_2O}} = \dfrac{3{,}6}{18} = 0{,}2$ mol.",
      r"$n_X = 0{,}2 - 0{,}15 = 0{,}05$ mol → số C $= \dfrac{0{,}15}{0{,}05} = 3$.",
      r"Vậy X là $\mathrm{C_3H_8}$ (propane)."])]),
  ]),
 U(r"Bài 16. Hydrocarbon không no", [
   r"<b>Khái niệm</b>: <b>alkene</b> là hydrocarbon mạch hở có một liên kết đôi C=C, công thức chung $\mathrm{C_nH_{2n}}$ ($n \ge 2$); <b>alkyne</b> có một liên kết ba C≡C, công thức $\mathrm{C_nH_{2n-2}}$ ($n \ge 2$). Liên kết đôi gồm 1 σ + 1 π; liên kết ba gồm 1 σ + 2 π; liên kết π kém bền nên dễ tham gia phản ứng cộng. Tên: số chỉ vị trí nhánh – tên nhánh + tên mạch chính – số chỉ vị trí liên kết bội – <b>ene</b>/<b>yne</b>: $\mathrm{CH_2=CH-CH_2-CH_3}$ but-1-ene; $\mathrm{CH_3-C \equiv C-CH_3}$ but-2-yne. Tên thông thường: ethylene ($\mathrm{CH_2=CH_2}$), propylene, acetylene ($\mathrm{HC \equiv CH}$).",
   r"<b>Đồng phân hình học</b> (cis – trans) xuất hiện khi mỗi nguyên tử C mang liên kết đôi gắn với hai nhóm nguyên tử <b>khác nhau</b>: hai nhóm mạch chính cùng phía → <i>cis</i>, khác phía → <i>trans</i>. Ví dụ cis-but-2-ene và trans-but-2-ene; but-1-ene không có đồng phân hình học.",
   r"<b>Phản ứng cộng</b>: cộng $\mathrm{H_2}$ ($\mathrm{CH_2=CH_2 + H_2 \xrightarrow{Ni, t^\circ} CH_3-CH_3}$; alkyne cộng $\mathrm{H_2}$ với xúc tác Lindlar dừng ở alkene); cộng bromine làm <b>mất màu nước bromine</b> ($\mathrm{CH_2=CH_2 + Br_2 \rightarrow BrCH_2-CH_2Br}$); cộng HX theo <b>quy tắc Markovnikov</b>: nguyên tử H cộng vào C mang nhiều H hơn, X vào C mang ít H hơn: $\mathrm{CH_2=CH-CH_3 + HBr \rightarrow CH_3-CHBr-CH_3}$ (sản phẩm chính); cộng nước (xúc tác acid): $\mathrm{CH_2=CH_2 + H_2O \xrightarrow{H^+, t^\circ} CH_3CH_2OH}$; $\mathrm{HC \equiv CH + H_2O \xrightarrow{HgSO_4, H_2SO_4, t^\circ} CH_3CHO}$.",
   r"<b>Trùng hợp</b>: $\mathrm{nCH_2=CH_2 \xrightarrow{t^\circ, p, xt} (-CH_2-CH_2-)_n}$ (polyethylene, PE). <b>Oxi hoá</b>: alkene, alkyne làm mất màu dung dịch $\mathrm{KMnO_4}$: $\mathrm{3CH_2=CH_2 + 2KMnO_4 + 4H_2O \rightarrow 3HOCH_2CH_2OH + 2MnO_2 + 2KOH}$; cháy toả nhiều nhiệt (đèn xì acetylene hàn cắt kim loại). <b>Phản ứng của alk-1-yne</b> (có liên kết ba đầu mạch) với $\mathrm{AgNO_3/NH_3}$ tạo kết tủa vàng nhạt: $\mathrm{HC \equiv CH + 2AgNO_3 + 2NH_3 \rightarrow AgC \equiv CAg\downarrow + 2NH_4NO_3}$ – dùng nhận biết.",
   r"<b>Điều chế</b>: phòng thí nghiệm $\mathrm{C_2H_5OH \xrightarrow{H_2SO_4 đặc, 170^\circ C} CH_2=CH_2 + H_2O}$; $\mathrm{CaC_2 + 2H_2O \rightarrow C_2H_2 + Ca(OH)_2}$; công nghiệp: cracking, dehydrogen hoá alkane. <b>Ứng dụng</b>: ethylene, propylene là nguyên liệu sản xuất chất dẻo (PE, PP), ethanol; ethylene kích thích quả mau chín; acetylene dùng hàn cắt kim loại.",
  ], S(430, 160,
      mol({"a": (100, 75, "C"), "b": (145, 75, "C"), "m1": (68, 42, "CH₃"), "m2": (177, 42, "CH₃"), "h1": (72, 108, "H"), "h2": (173, 108, "H")},
          [("a", "b", 2), ("a", "m1"), ("b", "m2"), ("a", "h1"), ("b", "h2")], 0.32),
      mol({"a": (290, 75, "C"), "b": (335, 75, "C"), "m1": (258, 42, "CH₃"), "h2": (363, 42, "H"), "h1": (262, 108, "H"), "m2": (367, 108, "CH₃")},
          [("a", "b", 2), ("a", "m1"), ("b", "h2"), ("a", "h1"), ("b", "m2")], 0.32),
      T(122, 136, "cis-but-2-ene", "t sm b"), T(122, 152, "hai CH₃ cùng phía", "t sm"),
      T(312, 136, "trans-but-2-ene", "t sm b"), T(312, 152, "hai CH₃ khác phía", "t sm"),
      L(215, 20, 215, 150, "s d"),
      cap="Hai đồng phân hình học của but-2-ene"),
  [(r"Xác định sản phẩm cộng theo quy tắc Markovnikov", r"Với alkene bất đối xứng cộng HX hoặc $\mathrm{H_2O}$: H vào C mang liên kết đôi có nhiều H hơn → sản phẩm chính; H vào C còn lại → sản phẩm phụ.",
    [(r"Viết sản phẩm chính và sản phẩm phụ khi propene tác dụng với HBr và với nước (xúc tác acid).", [
      r"$\mathrm{CH_2=CH-CH_3 + HBr \rightarrow CH_3-CHBr-CH_3}$ (2-bromopropane, chính) + $\mathrm{CH_2Br-CH_2-CH_3}$ (1-bromopropane, phụ).",
      r"$\mathrm{CH_2=CH-CH_3 + H_2O \xrightarrow{H^+} CH_3-CH(OH)-CH_3}$ (propan-2-ol, chính) + $\mathrm{CH_3CH_2CH_2OH}$ (propan-1-ol, phụ).",
      r"Vậy sản phẩm chính là 2-bromopropane và propan-2-ol."])]),
   (r"Bài toán hỗn hợp hydrocarbon với bromine", r"Alkane không phản ứng; alkene cộng 1 $\mathrm{Br_2}$, alkyne cộng tối đa 2 $\mathrm{Br_2}$; khối lượng bình bromine tăng = khối lượng hydrocarbon không no bị giữ lại.",
    [(r"Dẫn 2,479 L (đkc) hỗn hợp ethane và ethylene qua dung dịch bromine dư, thấy khối lượng bình tăng 1,4 g. Tính phần trăm thể tích mỗi khí.", [
      r"$n_{hh} = 0{,}1$ mol; chỉ ethylene bị giữ lại: $n_{\mathrm{C_2H_4}} = \dfrac{1{,}4}{28} = 0{,}05$ mol.",
      r"$\%V_{\mathrm{C_2H_4}} = \dfrac{0{,}05}{0{,}1} \cdot 100\% = 50\%$ → $\%V_{\mathrm{C_2H_6}} = 50\%$.",
      r"Vậy hỗn hợp gồm 50% ethane và 50% ethylene theo thể tích."]),
     (r"Bằng phương pháp hoá học, phân biệt ba khí: methane, ethylene, acetylene.", [
      r"Dẫn từng khí vào dung dịch $\mathrm{AgNO_3/NH_3}$: khí tạo kết tủa vàng nhạt là acetylene.",
      r"Hai khí còn lại dẫn qua nước bromine: khí làm mất màu là ethylene; khí không làm mất màu là methane.",
      r"Vậy dùng lần lượt $\mathrm{AgNO_3/NH_3}$ rồi nước bromine để phân biệt ba khí."])]),
  ]),
 U(r"Bài 17. Arene (hydrocarbon thơm)", [
   r"<b>Khái niệm, cấu tạo</b>: arene là hydrocarbon trong phân tử có một hay nhiều <b>vòng benzene</b>. Benzene $\mathrm{C_6H_6}$: 6 nguyên tử C tạo vòng sáu cạnh đều, <b>phẳng</b>; các liên kết C–C dài bằng nhau (trung gian giữa đơn và đôi) do hệ electron π liên hợp, thường biểu diễn bằng lục giác có vòng tròn bên trong. Dãy đồng đẳng benzene: $\mathrm{C_nH_{2n-6}}$ ($n \ge 6$).",
   r"<b>Danh pháp</b>: toluene (methylbenzene) $\mathrm{C_6H_5CH_3}$; ethylbenzene; xylene $\mathrm{C_6H_4(CH_3)_2}$ có 3 đồng phân vị trí: <i>ortho</i> (1,2-), <i>meta</i> (1,3-), <i>para</i> (1,4-); styrene $\mathrm{C_6H_5CH=CH_2}$; naphthalene $\mathrm{C_{10}H_8}$ (băng phiến). Arene là chất lỏng hoặc rắn, không tan trong nước, có mùi; benzene độc, có thể gây ung thư.",
   r"<b>Phản ứng thế</b> (dễ hơn cộng): halogen hoá $\mathrm{C_6H_6 + Br_2 \xrightarrow{FeBr_3, t^\circ} C_6H_5Br + HBr}$; nitro hoá $\mathrm{C_6H_6 + HNO_3 \xrightarrow{H_2SO_4 đặc, t^\circ} C_6H_5NO_2 + H_2O}$ (nitrobenzene, chất lỏng màu vàng). Toluene thế dễ hơn benzene, ưu tiên vào vị trí <b>ortho</b> và <b>para</b> so với nhóm $\mathrm{-CH_3}$ (tạo 2-nitrotoluene và 4-nitrotoluene).",
   r"<b>Phản ứng cộng</b> (khó, cần điều kiện mạnh): $\mathrm{C_6H_6 + 3H_2 \xrightarrow{Ni, t^\circ} C_6H_{12}}$ (cyclohexane); $\mathrm{C_6H_6 + 3Cl_2 \xrightarrow{as} C_6H_6Cl_6}$. <b>Phản ứng oxi hoá</b>: benzene không làm mất màu dung dịch $\mathrm{KMnO_4}$; toluene làm mất màu khi đun nóng: $\mathrm{C_6H_5CH_3 + 2KMnO_4 \xrightarrow{t^\circ} C_6H_5COOK + 2MnO_2 + KOH + H_2O}$; arene cháy cho ngọn lửa nhiều muội: $\mathrm{2C_6H_6 + 15O_2 \rightarrow 12CO_2 + 6H_2O}$.",
   r"<b>Ứng dụng</b>: benzene, toluene là nguyên liệu tổng hợp polystyrene, phẩm nhuộm, thuốc nổ TNT (2,4,6-trinitrotoluene), dược phẩm; dùng làm dung môi. <b>Điều chế</b>: từ chưng cất nhựa than đá, reforming dầu mỏ (ví dụ $\mathrm{C_6H_{14} \xrightarrow{t^\circ, xt} C_6H_6 + 4H_2}$).",
  ], S(430, 160,
      benz(70, 75, 26), T(70, 128, "benzene C₆H₆", "t sm b"),
      benz(190, 82, 26), L(190, 56, 190, 38, "s"), T(190, 32, "CH₃", "t sm b"), T(190, 128, "toluene", "t sm b"),
      benz(345, 82, 26), L(345, 56, 345, 38, "s"), T(345, 32, "R", "t sm b"),
      "".join(T(hexv(345, 87, 42, k)[0], hexv(345, 87, 42, k)[1], n, "t sm a") for k, n in ((1, "o"), (5, "o"), (2, "m"), (4, "m"), (3, "p"))),
      T(345, 144, "vị trí ortho (o), meta (m), para (p)", "t sm"),
      cap="Benzene, toluene và các vị trí trên vòng benzene so với nhóm thế R"),
  [(r"Gọi tên và viết đồng phân arene", r"Một nhóm thế: tên nhóm + benzene; hai nhóm thế: đánh số vòng sao cho tổng số chỉ vị trí nhỏ nhất, hoặc dùng o-, m-, p-.",
    [(r"Viết công thức cấu tạo và gọi tên các arene có công thức $\mathrm{C_8H_{10}}$.", [
      r"Độ bất bão hoà bằng 4 → một vòng benzene và 2 nguyên tử C no ngoài vòng.",
      r"Một nhóm thế $\mathrm{-C_2H_5}$: $\mathrm{C_6H_5CH_2CH_3}$ (ethylbenzene).",
      r"Hai nhóm $\mathrm{-CH_3}$: 1,2-dimethylbenzene (o-xylene), 1,3-dimethylbenzene (m-xylene), 1,4-dimethylbenzene (p-xylene).",
      r"Vậy $\mathrm{C_8H_{10}}$ có 4 đồng phân arene."])]),
   (r"Bài toán nitro hoá, hiệu suất", r"Viết phương trình; tính theo chất phản ứng; $m_{\text{thực tế}} = m_{\text{lí thuyết}} \cdot H$.",
    [(r"Nitro hoá 7,8 g benzene bằng hỗn hợp $\mathrm{HNO_3}$ đặc/$\mathrm{H_2SO_4}$ đặc dư, hiệu suất 80%. Tính khối lượng nitrobenzene thu được.", [
      r"$n_{\mathrm{C_6H_6}} = \dfrac{7{,}8}{78} = 0{,}1$ mol; $\mathrm{C_6H_6 + HNO_3 \rightarrow C_6H_5NO_2 + H_2O}$.",
      r"Lí thuyết: $n_{\mathrm{C_6H_5NO_2}} = 0{,}1$ mol; thực tế: $0{,}1 \cdot 0{,}8 = 0{,}08$ mol.",
      r"$m = 0{,}08 \cdot 123 = 9{,}84$ g.",
      r"Vậy thu được 9,84 g nitrobenzene."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 5 ─────────────────────────────
G11 += [
CH(r"Chương 5. Dẫn xuất halogen – Alcohol – Phenol", [
  r"Dẫn xuất halogen R–X: phản ứng thế X bằng nhóm –OH (NaOH, t°) và phản ứng tách HX (KOH/ethanol) theo quy tắc Zaitsev.",
  r"Alcohol R–OH (–OH gắn C no): tác dụng với Na, tạo ether, tách nước tạo alkene, bị CuO oxi hoá (bậc I → aldehyde, bậc II → ketone); polyalcohol có nhóm –OH liền kề hoà tan $\mathrm{Cu(OH)_2}$ tạo dung dịch xanh lam.",
  r"Phenol (–OH gắn trực tiếp vòng benzene): tính acid yếu (tác dụng với NaOH), thế bromine dễ tạo kết tủa trắng 2,4,6-tribromophenol.",
 ], [
 U(r"Bài 19. Dẫn xuất halogen", [
   r"<b>Khái niệm</b>: khi thay thế một hay nhiều nguyên tử H trong phân tử hydrocarbon bằng nguyên tử halogen (F, Cl, Br, I) ta được dẫn xuất halogen, kí hiệu R–X. <b>Bậc</b> của dẫn xuất halogen bằng bậc của nguyên tử carbon liên kết với halogen: $\mathrm{CH_3CH_2Cl}$ bậc I, $\mathrm{CH_3CHClCH_3}$ bậc II, $\mathrm{(CH_3)_3CCl}$ bậc III.",
   r"<b>Danh pháp</b>: tên thay thế = số chỉ vị trí – tên halogen (fluoro, chloro, bromo, iodo) + tên hydrocarbon: $\mathrm{CH_3CHBrCH_3}$ 2-bromopropane; tên gốc – chức = tên gốc hydrocarbon + halide: $\mathrm{CH_3Cl}$ methyl chloride, $\mathrm{CH_2=CHCl}$ vinyl chloride. Một số tên thông thường: $\mathrm{CHCl_3}$ chloroform.",
   r"<b>Tính chất vật lí</b>: ở điều kiện thường một số dẫn xuất phân tử khối nhỏ ($\mathrm{CH_3Cl}$, $\mathrm{CH_3Br}$, $\mathrm{C_2H_5Cl}$…) là chất khí, còn lại là lỏng hoặc rắn; hầu như không tan trong nước, tan tốt trong dung môi hữu cơ. Liên kết C–X <b>phân cực</b> (C mang một phần điện tích dương δ+, X mang δ−) nên X dễ bị thay thế hoặc bị tách ra.",
   r"<b>Phản ứng thế nguyên tử halogen</b> bằng nhóm –OH khi đun với dung dịch kiềm: $\mathrm{CH_3CH_2Br + NaOH \xrightarrow{t^\circ} CH_3CH_2OH + NaBr}$. <b>Phản ứng tách</b> hydrogen halide khi đun với KOH trong ethanol: $\mathrm{CH_3CH_2Br + KOH \xrightarrow{ethanol, t^\circ} CH_2=CH_2 + KBr + H_2O}$. <b>Quy tắc Zaitsev</b>: nguyên tử halogen bị tách ra cùng nguyên tử H ở carbon bên cạnh <b>có bậc cao hơn</b>, tạo alkene nhiều nhóm thế hơn (sản phẩm chính).",
   r"<b>Ứng dụng và tác hại</b>: dùng làm dung môi ($\mathrm{CH_2Cl_2}$, $\mathrm{CHCl_3}$), nguyên liệu tổng hợp polymer (vinyl chloride → PVC; tetrafluoroethylene → teflon), chất gây mê, thuốc bảo vệ thực vật. Nhiều chất độc, khó phân huỷ; các CFC (freon) từng dùng làm chất làm lạnh phá huỷ tầng ozone nên đã bị cấm theo Nghị định thư Montreal.",
  ], S(430, 160,
      bond((150, 30), (226, 30), 0.12), C(150, 30, 12, "s f1"), C(230, 30, 14, "s f2"), T(150, 35, "C", "t sm b"), T(230, 35, "X", "t sm b"),
      T(132, 16, "δ+", "t sm a"), T(252, 16, "δ−", "t sm a"), T(260, 34, "liên kết C–X phân cực", "t sm", "start"),
      box(10, 74, 140, 32, "CH₃–CHBr–CH₂–CH₃", "s"), T(80, 124, "2-bromobutane", "t sm b"), T(80, 140, "KOH/ethanol, t°", "t sm"),
      Ar(152, 86, 238, 70), Ar(152, 96, 238, 126),
      box(240, 54, 180, 34, ["CH₃–CH=CH–CH₃", "but-2-ene (chính)"], "s f1"),
      box(240, 112, 180, 34, ["CH₂=CH–CH₂–CH₃", "but-1-ene (phụ)"], "s f2"),
      cap="Liên kết C–X phân cực và phản ứng tách HBr theo quy tắc Zaitsev"),
  [(r"Xác định sản phẩm tách theo quy tắc Zaitsev", r"Xác định các C bên cạnh C–X có H; tách H ở C bậc cao hơn → alkene chính (nhiều nhóm thế hơn), tách H ở C bậc thấp hơn → sản phẩm phụ.",
    [(r"Đun 2-bromobutane với KOH trong ethanol. Viết các sản phẩm và chỉ ra sản phẩm chính.", [
      r"Hai C bên cạnh C2 (mang Br) là C1 (bậc I) và C3 (bậc II).",
      r"Tách H ở C3: $\mathrm{CH_3-CHBr-CH_2-CH_3 \rightarrow CH_3-CH=CH-CH_3 + HBr}$ (but-2-ene).",
      r"Tách H ở C1: tạo $\mathrm{CH_2=CH-CH_2-CH_3}$ (but-1-ene).",
      r"Vậy sản phẩm chính là but-2-ene, sản phẩm phụ là but-1-ene."])]),
   (r"Bài toán thuỷ phân dẫn xuất halogen", r"Thuỷ phân bằng NaOH → ion $\mathrm{X^-}$; phải acid hoá bằng $\mathrm{HNO_3}$ (trung hoà NaOH dư) rồi mới nhỏ $\mathrm{AgNO_3}$; $n_{\mathrm{AgX}} = n_{RX}$.",
    [(r"Đun 10,9 g $\mathrm{C_2H_5Br}$ với dung dịch NaOH dư, sau đó acid hoá bằng $\mathrm{HNO_3}$ rồi thêm $\mathrm{AgNO_3}$ dư. Tính khối lượng kết tủa.", [
      r"$n_{\mathrm{C_2H_5Br}} = \dfrac{10{,}9}{109} = 0{,}1$ mol; $\mathrm{C_2H_5Br + NaOH \rightarrow C_2H_5OH + NaBr}$.",
      r"$\mathrm{NaBr + AgNO_3 \rightarrow AgBr\downarrow + NaNO_3}$ → $n_{\mathrm{AgBr}} = 0{,}1$ mol.",
      r"$m_{\mathrm{AgBr}} = 0{,}1 \cdot 188 = 18{,}8$ g.",
      r"Vậy thu được 18,8 g kết tủa AgBr màu vàng nhạt."])]),
  ]),
 U(r"Bài 20. Alcohol", [
   r"<b>Khái niệm</b>: alcohol là hợp chất hữu cơ có nhóm hydroxy (–OH) liên kết trực tiếp với nguyên tử <b>carbon no</b>. Alcohol no, đơn chức, mạch hở: $\mathrm{C_nH_{2n+1}OH}$ ($n \ge 1$). <b>Bậc alcohol</b> = bậc của C mang nhóm –OH: $\mathrm{CH_3CH_2OH}$ bậc I, $\mathrm{CH_3CH(OH)CH_3}$ bậc II, $\mathrm{(CH_3)_3COH}$ bậc III. Polyalcohol: ethylene glycol $\mathrm{HOCH_2CH_2OH}$, glycerol $\mathrm{HOCH_2CH(OH)CH_2OH}$.",
   r"<b>Danh pháp thay thế</b>: số chỉ vị trí nhánh – tên nhánh + tên hydrocarbon mạch chính (bỏ “e”) – số chỉ vị trí nhóm –OH – <b>ol</b>: $\mathrm{CH_3CH_2CH_2OH}$ propan-1-ol, $\mathrm{CH_3CH(OH)CH_3}$ propan-2-ol. Tên thông thường: alcohol + tên gốc + ic (ethyl alcohol, isopropyl alcohol). <b>Tính chất vật lí</b>: nhờ <b>liên kết hydrogen</b> giữa các phân tử, alcohol có nhiệt độ sôi cao hơn hydrocarbon, ether có phân tử khối tương đương; các alcohol nhỏ tan vô hạn trong nước.",
   r"<b>Tính chất hoá học</b>: (1) phản ứng với kim loại kiềm: $\mathrm{2C_2H_5OH + 2Na \rightarrow 2C_2H_5ONa + H_2}$; (2) tạo ether: $\mathrm{2C_2H_5OH \xrightarrow{H_2SO_4 đặc, 140^\circ C} C_2H_5OC_2H_5 + H_2O}$; (3) tách nước tạo alkene: $\mathrm{C_2H_5OH \xrightarrow{H_2SO_4 đặc, 170^\circ C} CH_2=CH_2 + H_2O}$ (tuân theo quy tắc Zaitsev); (4) oxi hoá bởi CuO, t°: bậc I → aldehyde ($\mathrm{CH_3CH_2OH + CuO \rightarrow CH_3CHO + Cu + H_2O}$), bậc II → ketone, bậc III không bị oxi hoá; (5) cháy: $\mathrm{C_2H_5OH + 3O_2 \rightarrow 2CO_2 + 3H_2O}$.",
   r"<b>Phản ứng đặc trưng của polyalcohol</b> có ít nhất hai nhóm –OH liền kề (ethylene glycol, glycerol): hoà tan $\mathrm{Cu(OH)_2}$ tạo dung dịch màu <b>xanh lam</b>: $\mathrm{2C_3H_5(OH)_3 + Cu(OH)_2 \rightarrow [C_3H_5(OH)_2O]_2Cu + 2H_2O}$ – dùng nhận biết.",
   r"<b>Điều chế, ứng dụng</b>: hydrate hoá ethylene $\mathrm{CH_2=CH_2 + H_2O \xrightarrow{H^+, t^\circ} C_2H_5OH}$; lên men tinh bột, đường: $\mathrm{C_6H_{12}O_6 \xrightarrow{enzyme} 2C_2H_5OH + 2CO_2}$. Ethanol dùng làm dung môi, nhiên liệu (xăng E5, E10), sát khuẩn, sản xuất đồ uống. <b>Độ cồn</b> (độ rượu) = số mL ethanol nguyên chất trong 100 mL dung dịch. Methanol rất độc (gây mù, tử vong); lạm dụng rượu bia gây hại sức khoẻ.",
  ], S(430, 160,
      T(40, 36, "C₂H₅", "t sm b"), T(75, 64, "O", "t b"), T(105, 88, "H", "t sm b"),
      bond((44, 40), (75, 58), 0.22), bond((75, 58), (105, 84), 0.25),
      T(128, 120, "O", "t b"), T(100, 150, "C₂H₅", "t sm b"), T(168, 100, "H", "t sm b"),
      bond((128, 114), (104, 140), 0.25), bond((128, 114), (168, 96), 0.25),
      L(110, 90, 123, 108, "s a d"), L(172, 92, 192, 72, "s a d"),
      T(198, 66, "O", "t b"), T(180, 36, "C₂H₅", "t sm b"), bond((198, 60), (184, 40), 0.2),
      T(104, 18, "liên kết hydrogen", "t sm a", "start"), L(136, 23, 119, 90, "s thin"),
      table(226, 22, [["Bậc", "Ví dụ", "+CuO, t°"], ["I", "CH₃CH₂OH", "aldehyde"], ["II", "CH₃CH(OH)CH₃", "ketone"], ["III", "(CH₃)₃C–OH", "không"]], [34, 104, 64], 26),
      T(328, 146, "Sản phẩm oxi hoá theo bậc alcohol", "t sm g"),
      cap="Liên kết hydrogen giữa các phân tử ethanol và phản ứng oxi hoá alcohol theo bậc"),
  [(r"Bài toán alcohol tác dụng với sodium", r"$\mathrm{R(OH)_k + kNa \rightarrow R(ONa)_k + \dfrac{k}{2}H_2}$ → alcohol đơn chức: $n_{\mathrm{H_2}} = \dfrac{1}{2}n_{alcohol}$.",
    [(r"Cho 4,6 g ethanol tác dụng với Na dư. Tính thể tích khí $\mathrm{H_2}$ (đkc).", [
      r"$n_{\mathrm{C_2H_5OH}} = \dfrac{4{,}6}{46} = 0{,}1$ mol; $\mathrm{2C_2H_5OH + 2Na \rightarrow 2C_2H_5ONa + H_2}$.",
      r"$n_{\mathrm{H_2}} = 0{,}05$ mol → $V = 0{,}05 \cdot 24{,}79 \approx 1{,}24$ L.",
      r"Vậy thu được ≈ 1,24 L khí $\mathrm{H_2}$."]),
     (r"Cho 6,0 g một alcohol no, đơn chức X tác dụng hết với Na thu được 1,2395 L $\mathrm{H_2}$ (đkc). Tìm công thức X.", [
      r"$n_{\mathrm{H_2}} = \dfrac{1{,}2395}{24{,}79} = 0{,}05$ mol → $n_X = 0{,}1$ mol → $M_X = 60$.",
      r"$\mathrm{C_nH_{2n+1}OH}$: $14n + 18 = 60 \Rightarrow n = 3$.",
      r"Vậy X là $\mathrm{C_3H_7OH}$ (propan-1-ol hoặc propan-2-ol)."])]),
   (r"Độ cồn và khối lượng ethanol", r"$V_{\mathrm{C_2H_5OH}} = \dfrac{\text{độ cồn} \cdot V_{dd}}{100}$; $m = D \cdot V$ với $D_{\mathrm{C_2H_5OH}} = 0{,}8$ g/mL.",
    [(r"Tính khối lượng ethanol có trong 500 mL rượu 40°.", [
      r"$V_{\mathrm{C_2H_5OH}} = \dfrac{40 \cdot 500}{100} = 200$ mL.",
      r"$m = 0{,}8 \cdot 200 = 160$ g.",
      r"Vậy 500 mL rượu 40° chứa 160 g ethanol."])]),
  ]),
 U(r"Bài 21. Phenol", [
   r"<b>Khái niệm</b>: phenol là hợp chất hữu cơ có nhóm –OH liên kết <b>trực tiếp</b> với nguyên tử carbon của vòng benzene. Chất tiêu biểu là phenol $\mathrm{C_6H_5OH}$. Chú ý: $\mathrm{C_6H_5CH_2OH}$ (benzyl alcohol) có –OH gắn vào C no nên là alcohol, không phải phenol.",
   r"<b>Tính chất vật lí</b>: phenol là chất rắn, không màu, để lâu bị oxi hoá chuyển màu hồng; ít tan trong nước lạnh, tan nhiều trong nước nóng và ethanol; <b>rất độc</b>, gây bỏng khi dây vào da. Trong phân tử, vòng benzene hút electron làm liên kết O–H phân cực mạnh hơn ở alcohol, đồng thời nhóm –OH làm tăng mật độ electron ở các vị trí ortho, para của vòng.",
   r"<b>Tính acid yếu</b> (mạnh hơn alcohol nhưng yếu hơn carbonic acid, không làm đổi màu quỳ tím): $\mathrm{2C_6H_5OH + 2Na \rightarrow 2C_6H_5ONa + H_2}$; $\mathrm{C_6H_5OH + NaOH \rightarrow C_6H_5ONa + H_2O}$ (alcohol không phản ứng với NaOH); sục $\mathrm{CO_2}$ vào dung dịch sodium phenolate thấy vẩn đục: $\mathrm{C_6H_5ONa + CO_2 + H_2O \rightarrow C_6H_5OH + NaHCO_3}$.",
   r"<b>Phản ứng thế ở vòng thơm</b> (dễ hơn benzene): với nước bromine tạo ngay kết tủa trắng ở điều kiện thường: $\mathrm{C_6H_5OH + 3Br_2 \rightarrow C_6H_2Br_3OH\downarrow + 3HBr}$ (2,4,6-tribromophenol) – dùng nhận biết phenol; với $\mathrm{HNO_3}$ đặc ($\mathrm{H_2SO_4}$ đặc xúc tác): $\mathrm{C_6H_5OH + 3HNO_3 \rightarrow C_6H_2(NO_2)_3OH + 3H_2O}$ (picric acid, chất rắn màu vàng).",
   r"<b>Ứng dụng</b>: sản xuất nhựa phenol – formaldehyde, phẩm nhuộm, thuốc diệt cỏ, chất diệt nấm mốc, chất sát khuẩn, dược phẩm. <b>Điều chế</b> trong công nghiệp chủ yếu từ cumene (isopropylbenzene): oxi hoá cumene rồi phân huỷ bằng acid thu được phenol và acetone; ngoài ra tách từ nhựa than đá.",
  ], S(430, 180,
      benz(80, 92, 28), L(80, 64, 80, 44, "s"), T(80, 38, "OH", "t sm b"),
      Ar(122, 92, 186, 92), T(154, 84, "+3Br₂", "t sm"), T(154, 108, "−3HBr", "t sm"),
      benz(250, 92, 28), L(250, 64, 250, 44, "s"), T(250, 38, "OH", "t sm b"),
      "".join(L(hexv(250, 92, 28, k)[0], hexv(250, 92, 28, k)[1], hexv(250, 92, 42, k)[0], hexv(250, 92, 42, k)[1], "s") + T(hexv(250, 92, 52, k)[0], hexv(250, 92, 52, k)[1] + 4, "Br", "t sm b") for k in (1, 3, 5)),
      T(80, 140, "phenol", "t sm b"), T(250, 172, "2,4,6-tribromophenol", "t sm b"),
      T(372, 86, "kết tủa", "t sm a"), T(372, 102, "trắng", "t sm a"),
      cap="Phenol tác dụng với nước bromine tạo kết tủa trắng"),
  [(r"Phân biệt alcohol, phenol; so sánh tính acid", r"Phenol: tác dụng với NaOH, tạo kết tủa trắng với nước bromine; alcohol: không. Thứ tự tính acid: alcohol &lt; phenol &lt; carbonic acid &lt; carboxylic acid.",
    [(r"Bằng phương pháp hoá học, phân biệt ba chất lỏng: ethanol, dung dịch phenol (trong ethanol), glycerol.", [
      r"Nhỏ nước bromine vào từng mẫu: mẫu tạo kết tủa trắng là phenol: $\mathrm{C_6H_5OH + 3Br_2 \rightarrow C_6H_2Br_3OH\downarrow + 3HBr}$.",
      r"Hai mẫu còn lại cho tác dụng với $\mathrm{Cu(OH)_2}$: mẫu hoà tan kết tủa tạo dung dịch xanh lam là glycerol; mẫu không hiện tượng là ethanol.",
      r"Vậy dùng nước bromine và $\mathrm{Cu(OH)_2}$ để phân biệt ba chất."])]),
   (r"Bài toán phenol", r"Phenol + 3 $\mathrm{Br_2}$ → tribromophenol ($M = 331$); phenol + NaOH tỉ lệ 1 : 1; trong hỗn hợp với alcohol, chỉ phenol phản ứng với NaOH và $\mathrm{Br_2}$.",
    [(r"Cho dung dịch chứa 9,4 g phenol tác dụng với nước bromine dư. Tính khối lượng kết tủa thu được.", [
      r"$n_{\mathrm{C_6H_5OH}} = \dfrac{9{,}4}{94} = 0{,}1$ mol.",
      r"$n_{\mathrm{C_6H_2Br_3OH}} = 0{,}1$ mol → $m = 0{,}1 \cdot 331 = 33{,}1$ g.",
      r"Vậy thu được 33,1 g kết tủa 2,4,6-tribromophenol."]),
     (r"Hỗn hợp X gồm ethanol và phenol. Cho X tác dụng với Na dư thu được 2,479 L $\mathrm{H_2}$ (đkc); cũng lượng X đó phản ứng vừa đủ 100 mL dung dịch NaOH 1 M. Tính khối lượng mỗi chất.", [
      r"Chỉ phenol phản ứng với NaOH: $n_{\mathrm{C_6H_5OH}} = n_{\mathrm{NaOH}} = 0{,}1$ mol.",
      r"Với Na: $n_{\mathrm{H_2}} = \dfrac{1}{2}(n_{ethanol} + n_{phenol}) = 0{,}1$ → $n_{ethanol} = 0{,}2 - 0{,}1 = 0{,}1$ mol.",
      r"$m_{phenol} = 9{,}4$ g; $m_{ethanol} = 0{,}1 \cdot 46 = 4{,}6$ g.",
      r"Vậy X gồm 4,6 g ethanol và 9,4 g phenol."])]),
  ]),
 ]),
]

# ───────────────────────────── CHƯƠNG 6 ─────────────────────────────
G11 += [
CH(r"Chương 6. Hợp chất carbonyl – Carboxylic acid", [
  r"Hợp chất carbonyl có nhóm &gt;C=O: aldehyde R–CHO và ketone R–CO–R'; bị khử bởi $\mathrm{NaBH_4}$ thành alcohol; aldehyde bị oxi hoá (thuốc thử Tollens, $\mathrm{Cu(OH)_2/NaOH}$, nước bromine), ketone thì không.",
  r"Hợp chất có nhóm $\mathrm{CH_3CO-}$ cho phản ứng iodoform tạo kết tủa vàng $\mathrm{CHI_3}$.",
  r"Carboxylic acid R–COOH có tính acid yếu (làm quỳ hoá đỏ, tác dụng với kim loại, base, muối carbonate) và tham gia phản ứng ester hoá với alcohol.",
 ], [
 U(r"Bài 23. Hợp chất carbonyl", [
   r"<b>Khái niệm</b>: hợp chất carbonyl là hợp chất hữu cơ có nhóm carbonyl &gt;C=O. <b>Aldehyde</b> có nhóm –CHO liên kết với gốc hydrocarbon, nguyên tử H hoặc nhóm –CHO khác (HCHO, $\mathrm{CH_3CHO}$); <b>ketone</b> có nhóm &gt;C=O liên kết với hai gốc hydrocarbon ($\mathrm{CH_3COCH_3}$).",
   r"<b>Danh pháp thay thế</b>: aldehyde = tên hydrocarbon mạch chính (tính cả C của –CHO, bỏ “e”) + <b>al</b>: HCHO methanal (formaldehyde), $\mathrm{CH_3CHO}$ ethanal (acetaldehyde), $\mathrm{CH_3CH_2CHO}$ propanal. Ketone = tên hydrocarbon mạch chính – số chỉ vị trí nhóm C=O – <b>one</b>: $\mathrm{CH_3COCH_3}$ propanone (acetone), $\mathrm{CH_3COCH_2CH_3}$ butan-2-one.",
   r"<b>Đặc điểm cấu tạo, tính chất vật lí</b>: liên kết C=O phân cực (C mang δ+, O mang δ−). Giữa các phân tử carbonyl không có liên kết hydrogen nên nhiệt độ sôi thấp hơn alcohol có phân tử khối tương đương nhưng cao hơn hydrocarbon; các chất đầu dãy tan tốt trong nước (tạo liên kết hydrogen với nước). HCHO, $\mathrm{CH_3CHO}$ là chất khí ở điều kiện thường; acetone là chất lỏng dễ bay hơi.",
   r"<b>Phản ứng khử</b> bằng $\mathrm{NaBH_4}$ (hoặc $\mathrm{LiAlH_4}$): aldehyde → alcohol bậc I ($\mathrm{CH_3CHO + 2[H] \rightarrow CH_3CH_2OH}$), ketone → alcohol bậc II ($\mathrm{CH_3COCH_3 + 2[H] \rightarrow CH_3CH(OH)CH_3}$). <b>Phản ứng oxi hoá aldehyde</b>: với nước bromine $\mathrm{CH_3CHO + Br_2 + H_2O \rightarrow CH_3COOH + 2HBr}$; với thuốc thử Tollens tạo lớp bạc sáng (tráng bạc): $\mathrm{CH_3CHO + 2[Ag(NH_3)_2]OH \xrightarrow{t^\circ} CH_3COONH_4 + 2Ag\downarrow + 3NH_3 + H_2O}$; với $\mathrm{Cu(OH)_2}$/NaOH đun nóng tạo kết tủa đỏ gạch: $\mathrm{CH_3CHO + 2Cu(OH)_2 + NaOH \xrightarrow{t^\circ} CH_3COONa + Cu_2O\downarrow + 3H_2O}$. Ketone không có các phản ứng này.",
   r"<b>Phản ứng cộng</b> HCN vào nhóm C=O tạo cyanohydrin: $\mathrm{CH_3CHO + HCN \rightarrow CH_3CH(OH)CN}$. <b>Phản ứng iodoform</b> của hợp chất có nhóm $\mathrm{CH_3CO-}$: $\mathrm{CH_3COCH_3 + 3I_2 + 4NaOH \rightarrow CHI_3\downarrow + CH_3COONa + 3NaI + 3H_2O}$ (kết tủa vàng). <b>Ứng dụng</b>: formaldehyde (dung dịch 37–40% gọi là formalin) dùng sản xuất nhựa, ngâm mẫu sinh vật; acetone là dung môi (tẩy sơn móng tay), nguyên liệu tổng hợp. Điều chế: oxi hoá alcohol bậc I, II bằng CuO; công nghiệp: $\mathrm{2CH_2=CH_2 + O_2 \xrightarrow{PdCl_2, CuCl_2} 2CH_3CHO}$, acetone từ cumene.",
  ], S(430, 165,
      mol({"c": (80, 90, "C"), "o": (80, 44, "O"), "r": (40, 118, "R"), "h": (120, 118, "H")}, [("c", "o", 2), ("c", "r"), ("c", "h")], 0.28),
      mol({"c": (215, 90, "C"), "o": (215, 44, "O"), "r": (175, 118, "R"), "h": (255, 118, "R'")}, [("c", "o", 2), ("c", "r"), ("c", "h")], 0.28),
      T(98, 40, "δ−", "t sm a", "start"), T(98, 96, "δ+", "t sm a", "start"),
      T(80, 146, "aldehyde R–CHO", "t sm b"), T(215, 146, "ketone R–CO–R'", "t sm b"),
      box(300, 20, 125, 36, ["Tollens:", "Ag ↓ (tráng bạc)"], "s f1"),
      box(300, 64, 125, 36, ["Cu(OH)₂/NaOH, t°:", "Cu₂O ↓ đỏ gạch"], "s f1"),
      box(300, 108, 125, 36, ["NaBH₄:", "→ alcohol"], "s f2"),
      T(362, 160, "(ketone chỉ bị khử)", "t sm g"),
      cap="Nhóm carbonyl trong aldehyde, ketone và các phản ứng đặc trưng"),
  [(r"Gọi tên, nhận biết aldehyde và ketone", r"Aldehyde: đánh số từ C của –CHO, đuôi “al”; ketone: đánh số gần C=O, đuôi “one”. Nhận biết aldehyde bằng thuốc thử Tollens (kết tủa Ag) hoặc $\mathrm{Cu(OH)_2}$/NaOH, t° (đỏ gạch); nhóm $\mathrm{CH_3CO-}$ bằng phản ứng iodoform.",
    [(r"Gọi tên $\mathrm{(CH_3)_2CHCH_2CHO}$ và $\mathrm{CH_3COCH_2CH_3}$; nêu cách phân biệt ethanal và propanone.", [
      r"$\mathrm{(CH_3)_2CHCH_2CHO}$: mạch chính 4C (tính cả C của CHO), nhánh methyl ở C3 → 3-methylbutanal.",
      r"$\mathrm{CH_3COCH_2CH_3}$: mạch 4C, nhóm C=O ở C2 → butan-2-one.",
      r"Cho từng chất tác dụng với thuốc thử Tollens, đun nhẹ: ethanal tạo lớp bạc sáng; propanone không phản ứng.",
      r"Vậy hai chất là 3-methylbutanal và butan-2-one; phân biệt ethanal và propanone bằng thuốc thử Tollens."])]),
   (r"Bài toán phản ứng tráng bạc", r"R–CHO → 2Ag (với R khác H); riêng HCHO → 4Ag. $n_{\mathrm{Ag}} = 2n_{RCHO}$.",
    [(r"Cho 4,4 g ethanal tác dụng với lượng dư thuốc thử Tollens, đun nóng. Tính khối lượng Ag tạo thành.", [
      r"$n_{\mathrm{CH_3CHO}} = \dfrac{4{,}4}{44} = 0{,}1$ mol.",
      r"$n_{\mathrm{Ag}} = 2 \cdot 0{,}1 = 0{,}2$ mol → $m_{\mathrm{Ag}} = 0{,}2 \cdot 108 = 21{,}6$ g.",
      r"Vậy thu được 21,6 g bạc."]),
     (r"Cho 2,9 g một aldehyde no, đơn chức, mạch hở X (khác HCHO) tác dụng hết với thuốc thử Tollens thu được 10,8 g Ag. Tìm công thức X.", [
      r"$n_{\mathrm{Ag}} = 0{,}1$ mol → $n_X = 0{,}05$ mol → $M_X = \dfrac{2{,}9}{0{,}05} = 58$.",
      r"$\mathrm{C_nH_{2n+1}CHO}$: $14n + 30 = 58 \Rightarrow n = 2$.",
      r"Vậy X là $\mathrm{C_2H_5CHO}$ (propanal)."])]),
  ]),
 U(r"Bài 24. Carboxylic acid", [
   r"<b>Khái niệm</b>: carboxylic acid là hợp chất hữu cơ có nhóm carboxyl (–COOH) liên kết với gốc hydrocarbon, nguyên tử H hoặc nhóm –COOH khác. Acid no, đơn chức, mạch hở: $\mathrm{C_nH_{2n+1}COOH}$ ($n \ge 0$). <b>Danh pháp thay thế</b>: acid + tên hydrocarbon mạch chính (tính cả C của –COOH, bỏ “e”) + <b>oic</b>: HCOOH methanoic acid (formic acid), $\mathrm{CH_3COOH}$ ethanoic acid (acetic acid), $\mathrm{CH_3CH_2COOH}$ propanoic acid, $\mathrm{(CH_3)_2CHCOOH}$ 2-methylpropanoic acid.",
   r"<b>Tính chất vật lí</b>: các acid đầu dãy là chất lỏng, tan vô hạn trong nước, có vị chua. Giữa các phân tử acid có <b>liên kết hydrogen bền</b> (tạo dạng dimer) nên nhiệt độ sôi cao hơn alcohol, aldehyde, ester có phân tử khối tương đương. Ví dụ: $\mathrm{CH_3COOH}$ sôi ở 118 °C, propan-1-ol 97 °C, propanal 49 °C, methyl formate 32 °C.",
   r"<b>Tính acid yếu</b>: $\mathrm{CH_3COOH \rightleftharpoons CH_3COO^- + H^+}$; làm quỳ tím hoá đỏ; tác dụng với kim loại đứng trước H: $\mathrm{2CH_3COOH + Mg \rightarrow (CH_3COO)_2Mg + H_2}$; với base, oxide base: $\mathrm{CH_3COOH + NaOH \rightarrow CH_3COONa + H_2O}$; với muối của acid yếu hơn: $\mathrm{2CH_3COOH + CaCO_3 \rightarrow (CH_3COO)_2Ca + CO_2 + H_2O}$ (giấm tẩy cặn ấm đun nước).",
   r"<b>Phản ứng ester hoá</b> (thuận nghịch, xúc tác $\mathrm{H_2SO_4}$ đặc, đun nóng): $\mathrm{CH_3COOH + C_2H_5OH \rightleftharpoons CH_3COOC_2H_5 + H_2O}$ (ethyl acetate, mùi thơm). Để tăng hiệu suất có thể dùng dư một chất đầu hoặc tách bớt nước (theo nguyên lí Le Chatelier); $\mathrm{H_2SO_4}$ đặc vừa xúc tác vừa hút nước.",
   r"<b>Điều chế, ứng dụng</b>: lên men giấm $\mathrm{C_2H_5OH + O_2 \xrightarrow{enzyme} CH_3COOH + H_2O}$ (giấm ăn chứa 2–5% acetic acid); công nghiệp: $\mathrm{CH_3OH + CO \xrightarrow{xt, t^\circ} CH_3COOH}$. Acetic acid dùng làm giấm ăn, sản xuất tơ acetate, dược phẩm, ester làm hương liệu; citric acid (quả chanh), lactic acid (sữa chua), malic acid (táo) có trong thực phẩm.",
  ], S(430, 182,
      T(215, 14, "Nhiệt độ sôi (°C) của các chất có phân tử khối ≈ 58–60", "t sm b"),
      bars(30, 140, 390, 105, [32, 49, 97, 118], ["HCOOCH₃", "C₂H₅CHO", "C₃H₇OH", "CH₃COOH"], 120, "s f1", 16),
      T(85, 174, "ester", "t sm g"), T(178, 174, "aldehyde", "t sm g"), T(272, 174, "alcohol", "t sm g"), T(365, 174, "acid", "t sm g"),
      cap="Carboxylic acid có nhiệt độ sôi cao nhất nhờ liên kết hydrogen bền"),
  [(r"Bài toán trung hoà carboxylic acid", r"Acid đơn chức: $n_{acid} = n_{\mathrm{NaOH}}$; muối có khối lượng $m_{\text{muối}} = m_{acid} + 22 \cdot n_{\mathrm{NaOH}}$ (thay H bằng Na).",
    [(r"Trung hoà 25 mL dung dịch $\mathrm{CH_3COOH}$ cần vừa đủ 20 mL dung dịch NaOH 0,5 M. Tính nồng độ mol của dung dịch acid.", [
      r"$n_{\mathrm{NaOH}} = 0{,}02 \cdot 0{,}5 = 0{,}01$ mol; $\mathrm{CH_3COOH + NaOH \rightarrow CH_3COONa + H_2O}$.",
      r"$n_{\mathrm{CH_3COOH}} = 0{,}01$ mol → $C_M = \dfrac{0{,}01}{0{,}025} = 0{,}4$ M.",
      r"Vậy dung dịch acetic acid có nồng độ 0,4 M."]),
     (r"Trung hoà 3,7 g một carboxylic acid no, đơn chức, mạch hở X cần 50 mL dung dịch NaOH 1 M. Tìm công thức và gọi tên X.", [
      r"$n_X = n_{\mathrm{NaOH}} = 0{,}05$ mol → $M_X = \dfrac{3{,}7}{0{,}05} = 74$.",
      r"$\mathrm{C_nH_{2n+1}COOH}$: $14n + 46 = 74 \Rightarrow n = 2$.",
      r"Vậy X là $\mathrm{CH_3CH_2COOH}$ (propanoic acid)."])]),
   (r"Hiệu suất phản ứng ester hoá", r"Viết phương trình; xác định chất hết (so sánh số mol theo tỉ lệ 1 : 1); $H = \dfrac{m_{\text{ester thực tế}}}{m_{\text{ester lí thuyết}}} \cdot 100\%$.",
    [(r"Đun 6 g acetic acid với 9,2 g ethanol (xúc tác $\mathrm{H_2SO_4}$ đặc), thu được 5,28 g ethyl acetate. Tính hiệu suất phản ứng.", [
      r"$n_{\mathrm{CH_3COOH}} = 0{,}1$ mol; $n_{\mathrm{C_2H_5OH}} = 0{,}2$ mol → acid phản ứng hết nếu H = 100%.",
      r"Lí thuyết: $n_{ester} = 0{,}1$ mol → $m = 0{,}1 \cdot 88 = 8{,}8$ g.",
      r"$H = \dfrac{5{,}28}{8{,}8} \cdot 100\% = 60\%$.",
      r"Vậy hiệu suất phản ứng ester hoá là 60%."])]),
  ]),
 ]),
]
G = {"11": G11}
