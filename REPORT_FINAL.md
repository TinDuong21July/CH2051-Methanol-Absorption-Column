# BÁO CÁO THIẾT KẾ THÁP HẤP THU METHANOL BẰNG NƯỚC

*(Ghi chú trình bày: Trang bìa và Mục lục được dựng theo quy cách chi tiết trong `FORMAT_SPEC.md`, môn học **CH2051 – Truyền khối**, Nhóm 9.)*

---

## I. LỜI NÓI ĐẦU

Trong dây chuyền sản xuất formaldehyde từ methanol (MeOH), dòng khí thải từ các thiết bị công nghệ thường còn lẫn hơi MeOH. Thu hồi lượng MeOH này giúp giảm phát thải hợp chất hữu cơ dễ bay hơi (VOC) ra môi trường và tận dụng lại nguyên liệu cho công đoạn sản xuất.

Vì MeOH tan hoàn toàn trong nước, phương pháp hấp thu bằng nước trong tháp đệm chảy ngược dòng là lựa chọn phù hợp và dễ vận hành. Báo cáo trình bày phần tính toán cân bằng vật chất, xác định số đơn vị truyền khối (NTU), chiều cao lớp đệm, đường kính tháp, lựa chọn vật liệu đệm, thiết kế bộ phân phối lỏng, bộ tách giọt và kiểm tra thủy lực cho hệ thống công suất $18.000\text{ Nm}^3/\text{h}$.

---

## II. ĐỀ BÀI VÀ THÔNG SỐ ĐẦU VÀO

### 2.1. Thông số đề bài (Nhóm 9)

Dòng khí chứa hơi MeOH phát sinh từ công đoạn sản xuất formaldehyde được đưa vào tháp đệm hấp thu chảy ngược dòng dùng nước làm dung môi. Các thông số thiết kế được tóm tắt trong **Bảng 1**.

*Bảng 1. Thông số đầu vào của đề bài thiết kế tháp hấp thu MeOH.*

| Thông số | Ký hiệu | Giá trị |
|---|---|---|
| Lưu lượng khí vào (điều kiện chuẩn $0\ ^\circ\text{C},\ 1\text{ atm}$) | $V_0$ | $18.000\text{ Nm}^3/\text{h}$ |
| Áp suất làm việc | $P$ | $1{,}2\text{ bar}\ (120\text{ kPa})$ |
| Nhiệt độ làm việc | $T\ (t)$ | $30\ ^\circ\text{C}\ (303{,}15\text{ K})$ |
| Nồng độ MeOH trong khí vào | $y_1$ | $2{,}5\ \%\text{ mol}$ |
| Nồng độ MeOH trong khí ra | $y_2$ | $0{,}1\ \%\text{ mol}$ |
| Dung môi hấp thu | — | Nước sạch ($x_2 = 0,\ X_2 = 0$) |
| Hằng số Henry | $H$ | Tra sổ tay (mục 3.1) |
| Chiều cao một đơn vị truyền khối theo pha khí | $H_{OG}$ | $1{,}0\text{ m}$ |
| Vận tốc khí thiết kế | $w_{\text{tk}}$ | $1{,}2\text{ m/s}$ |

**Mười yêu cầu thiết kế:** (1) Lượng MeOH cần hấp thu; (2) Lượng nước tối thiểu; (3) Lưu lượng nước vận hành; (4) Đường cân bằng và đường làm việc; (5) NTU và chiều cao lớp đệm; (6) Đường kính tháp; (7) Đánh giá hiệu quả thu hồi và phương án tái sinh dung môi; (8) Đánh giá, lựa chọn vật liệu đệm (so sánh Raschig, Pall Ring, đệm cấu trúc; xác định $d_p,\ \varepsilon,\ a$); (9) Thiết kế bộ phân phối lỏng và bộ tách giọt; (10) Kiểm tra tổn thất áp suất và nguy cơ ngập lụt.

### 2.2. Các giả thiết thiết kế

1. Thể tích mol khí ở điều kiện chuẩn ($0\ ^\circ\text{C},\ 101{,}325\text{ kPa}$) là $V_m = 22{,}414\text{ Nm}^3/\text{kmol}$.
2. Khí trơ mang có khối lượng mol trung bình xấp xỉ không khí, $M_{tr} = 29{,}0\text{ kg/kmol}$; giả thiết khí vào đã bão hòa hơi nước nên bỏ qua sự bay hơi nước trong tháp.
3. Nước cấp tinh khiết ($x_2 = 0$) và quá trình trong tháp chính được tính **đẳng nhiệt ở $30\ ^\circ\text{C}$** theo đề bài; ảnh hưởng của nhiệt hấp thu được đánh giá riêng ở mục 3.7.
4. Hệ MeOH–nước ở vùng nồng độ loãng tuân theo định luật Henry: $y_i^* = m\,x_i$ với $m = H/P$.
5. $H_{OG} = 1{,}0\text{ m}$ là chiều cao một đơn vị truyền khối tổng quát theo pha khí, coi không đổi dọc chiều cao tháp.

---

## III. NỘI DUNG THIẾT KẾ VÀ TÍNH TOÁN

Danh mục ký hiệu và chữ viết tắt sử dụng trong báo cáo được tổng hợp ở **Phụ lục A**.

### 3.1. Cơ sở cân bằng pha và lượng MeOH cần hấp thu (Yêu cầu 1)

#### a) Tra cứu hằng số Henry $H$ và hệ số phân bố $m$ ở $30\ ^\circ\text{C}$

Từ **Bảng 2-120** của *Perry's* [1, tr. 2-218], áp suất hơi bão hòa của MeOH tinh khiết ở $300{,}00\text{ K}$ là $18{,}682\text{ kPa}$ và ở $315{,}00\text{ K}$ là $38{,}692\text{ kPa}$. Nội suy theo phương trình Clausius–Clapeyron đến $T = 303{,}15\text{ K}\ (30\ ^\circ\text{C})$:

$$
P_s(30\ ^\circ\text{C}) = 21{,}90\text{ kPa}\ (= 164{,}3\text{ mmHg})
$$

Theo **Bảng 2-23** của *Perry's* [1, tr. 2-90], hằng số Henry của MeOH trong nước ở $25\ ^\circ\text{C}$ xác định từ hệ số hoạt độ vô cùng loãng là $H(25\ ^\circ\text{C}) = \gamma_\infty P_s(25\ ^\circ\text{C}) = 0{,}263\text{ atm} = 26{,}65\text{ kPa}$. Kết hợp với $P_s(25\ ^\circ\text{C}) \approx 16{,}97\text{ kPa}$ (từ Bảng 2-120), ta thu được $\gamma_\infty \approx 1{,}575$. Do $\gamma_\infty$ thay đổi ít trong khoảng $25\text{–}30\ ^\circ\text{C}$, hằng số Henry và độ dốc đường cân bằng ở $30\ ^\circ\text{C},\ P = 120\text{ kPa}$ là:

$$
H = \gamma_\infty \cdot P_s(30\ ^\circ\text{C}) = 1{,}575 \times 21{,}90 = 34{,}49\text{ kPa}
$$

$$
m = \frac{H}{P} = \frac{34{,}49}{120} = 0{,}2874 \quad \Longrightarrow \quad y^* = 0{,}2874\,x
$$

Phương trình đường cân bằng biểu diễn theo tỉ số mol ($Y = \frac{y}{1-y},\ X = \frac{x}{1-x}$):

$$
Y^* = \frac{m\frac{X}{1+X}}{1 - m\frac{X}{1+X}}
$$

#### b) Lượng MeOH cần hấp thu (Yêu cầu 1)

Suất lượng mol khí vào tổng $G_1$ và suất lượng mol khí trơ $G_{tr}$:

$$
G_1 = \frac{V_0}{V_m} = \frac{18.000}{22{,}414} = 803{,}07\text{ kmol/h}
$$

$$
G_{tr} = G_1(1 - y_1) = 803{,}07 \times (1 - 0{,}025) = 782{,}99\text{ kmol/h}
$$

Đổi nồng độ từ phần mol sang tỉ số mol:

$$
Y_1 = \frac{y_1}{1 - y_1} = \frac{0{,}025}{0{,}975} = 0{,}02564\ \frac{\text{kmol MeOH}}{\text{kmol khí trơ}}, \qquad Y_2 = \frac{y_2}{1 - y_2} = \frac{0{,}001}{0{,}999} = 0{,}001001\ \frac{\text{kmol MeOH}}{\text{kmol khí trơ}}
$$

Lượng MeOH có trong dòng khí vào là $G_1 y_1 = 20{,}08\text{ kmol/h}$; lượng MeOH còn lại trong khí ra là $G_{tr} Y_2 = 0{,}784\text{ kmol/h}$ ($\approx 25{,}11\text{ kg/h}$). Do đó suất lượng khí ra đỉnh là $G_2 = G_{tr} + G_{tr} Y_2 = 783{,}78\text{ kmol/h}$.

Lượng MeOH cần hấp thu trong tháp ($M_{\text{MeOH}} = 32{,}04\text{ kg/kmol}$):

$$
G_{\text{hấp thu}} = G_{tr}(Y_1 - Y_2) = 782{,}99 \times (0{,}02564 - 0{,}001001) = 19{,}29\text{ kmol/h}
$$

$$
G_{\text{hấp thu, kl}} = 19{,}29 \times 32{,}04 = 618{,}15\text{ kg/h} \quad (\approx 14{,}84\text{ tấn/ngày};\ \approx 4.945\text{ tấn/năm với } 8.000\text{ h/năm})
$$

---

### 3.2. Lượng nước tối thiểu (Yêu cầu 2)

Tại chế độ dung môi tối thiểu $L_{tr,\min}$, dung dịch ra khỏi đáy tháp đạt cân bằng với dòng khí đi vào ($y_1^* = y_1$):

$$
x_{1,\max} = \frac{y_1}{m} = \frac{0{,}025}{0{,}2874} = 0{,}08698 \quad \Longrightarrow \quad X_{1,\max} = \frac{x_{1,\max}}{1 - x_{1,\max}} = \frac{0{,}08698}{1 - 0{,}08698} = 0{,}09527
$$

Áp dụng phương trình cân bằng vật chất tại điểm kẹp đáy tháp ($X_2 = 0$, $M_{\text{H}_2\text{O}} = 18{,}015\text{ kg/kmol}$):

$$
L_{tr,\min} = \frac{G_{tr}(Y_1 - Y_2)}{X_{1,\max} - X_2} = \frac{19{,}29}{0{,}09527 - 0} = 202{,}52\text{ kmol/h} = 3.648{,}3\text{ kg/h}
$$

$$
\left(\frac{L_{tr}}{G_{tr}}\right)_{\min} = \frac{202{,}52}{782{,}99} = 0{,}2586
$$

---

### 3.3. Lưu lượng nước vận hành (Yêu cầu 3)

Trong thiết kế tháp hấp thu, hệ số dư dung môi $f = L_{tr}/L_{tr,\min}$ thường chọn trong khoảng $1{,}2\text{–}2{,}0$. **Bảng 2** so sánh ảnh hưởng của $f$ đến các thông số chính của tháp ở các mức $1{,}2$, $1{,}3$ và $1{,}5$:

*Bảng 2. So sánh lựa chọn hệ số dư dung môi $f$.*

| Hệ số $f$ | $L_{tr}$ (kmol/h) | $L_{tr}$ (kg/h) | $A = \frac{L_{tr}}{m G_{tr}}$ | $N_{OG}$ | $Z_{\text{tt}}$ (m) | Nồng độ đáy (% kl) | Tải tưới đỉnh ($\text{m}^3/\text{m}^2\cdot\text{h}$) |
|---|---|---|---|---|---|---|---|
| $1{,}2$ | $243{,}02$ | $4.378{,}0$ | $1{,}080$ | $12{,}42$ | $12{,}42$ | $12{,}37$ | $1{,}06$ |
| $1{,}3$ | $263{,}27$ | $4.742{,}8$ | $1{,}170$ | $9{,}79$ | $9{,}79$ | $11{,}53$ | $1{,}15$ |
| **$1{,}5$ (chọn)** | **$303{,}77$** | **$5.472{,}5$** | **$1{,}350$** | **$7{,}47$** | **$7{,}47$** | **$10{,}15$** | **$1{,}32$** |

**Lý do chọn $f = 1{,}5$:**
1. Với $f = 1{,}2$, hệ số hấp thu $A = 1{,}080$ gần ngưỡng $A = 1$ nên $N_{OG}$ tăng lên $12{,}42$ (chiều cao đệm sau hệ số an toàn vượt quá $14\text{ m}$) và tải tưới đỉnh chỉ vừa chạm ngưỡng tối thiểu $1{,}0\text{ m}^3/(\text{m}^2\cdot\text{h})$.
2. Chọn **$f = 1{,}5$** đưa $A = 1{,}350$ vào vùng làm việc ổn định ($A \approx 1{,}2\text{–}1{,}5$), giảm chiều cao tính toán xuống $7{,}47\text{ m}$, có độ dự phòng khi nhiệt độ thay đổi và tăng tải tưới đỉnh lên $1{,}32\text{ m}^3/(\text{m}^2\cdot\text{h})$ để làm ướt đệm tốt hơn.

Thông số dòng lỏng vận hành (với $\rho_{\text{H}_2\text{O}, 30\ ^\circ\text{C}} = 995{,}7\text{ kg/m}^3$ và $\rho_{L,1} \approx 980{,}0\text{ kg/m}^3$ theo *Perry's* Bảng 2-57 [1, tr. 2-107]):

$$
L_{tr} = 1{,}5 \times 202{,}52 = 303{,}77\text{ kmol/h} = 5.472{,}5\text{ kg/h} \quad (Q_{L,2} = 5{,}50\text{ m}^3/\text{h})
$$

$$
\frac{L_{tr}}{G_{tr}} = 0{,}3880, \qquad X_1 = X_2 + \frac{G_{tr}}{L_{tr}}(Y_1 - Y_2) = \frac{19{,}29}{303{,}77} = 0{,}06351 \quad \Longrightarrow \quad x_1 = \frac{X_1}{1 + X_1} = 0{,}05972\ (5{,}97\ \%\text{ mol})
$$

Dung dịch ra khỏi đáy tháp: $L_1 = 5.472{,}5 + 618{,}15 = 6.090{,}6\text{ kg/h}$ ($Q_{L,1} = 6{,}21\text{ m}^3/\text{h}$), nồng độ **$10{,}15\ \%\text{ khối lượng MeOH}$**.

*Bảng 3. Tổng hợp cân bằng vật chất toàn tháp hấp thu.*

| Dòng | Suất lượng mol (kmol/h) | Suất lượng khối lượng (kg/h) | Nồng độ MeOH | Lượng MeOH (kmol/h) |
|---|---|---|---|---|
| Khí vào đáy ($G_1$) | $803{,}07$ | $23.350{,}0$ | $y_1 = 2{,}50\ \%\text{ mol}$ | $20{,}077$ |
| Khí ra đỉnh ($G_2$) | $783{,}78$ | $22.731{,}9$ | $y_2 = 0{,}10\ \%\text{ mol}$ | $0{,}784$ |
| Nước cấp đỉnh ($L_{tr}$) | $303{,}77$ | $5.472{,}5$ | $x_2 = 0$ | $0$ |
| Dung dịch đáy ($L_1$) | $323{,}07$ | $6.090{,}6$ | $x_1 = 5{,}97\ \%\text{ mol}\ (10{,}15\ \%\text{ kl})$ | $19{,}293$ |

Kiểm tra cân bằng MeOH: $20{,}077 - 0{,}784 = 19{,}293\text{ kmol/h}$.

---

### 3.4. Xây dựng đường cân bằng và đường làm việc (Yêu cầu 4)

- **Đường cân bằng:** $Y^* = f(X)$ tính theo $m = 0{,}2874$ (mục 3.1a), gần tuyến tính do vùng làm việc loãng ($x \le 0{,}06$).
- **Đường làm việc vận hành ($f = 1{,}5$):** đi qua điểm đỉnh tháp $(X_2;\ Y_2) = (0;\ 0{,}001001)$ và điểm đáy tháp $(X_1;\ Y_1) = (0{,}06351;\ 0{,}02564)$:

$$
Y = Y_2 + \frac{L_{tr}}{G_{tr}}(X - X_2) = 0{,}001001 + 0{,}3880\,X
$$

- **Đường làm việc tối thiểu:** đi qua $(0;\ 0{,}001001)$ và $(0{,}09527;\ 0{,}02564)$ với hệ số góc $(L_{tr}/G_{tr})_{\min} = 0{,}2586$.

*Bảng 4. Bảng giá trị đường cân bằng và đường làm việc ($f = 1{,}5$).*

| $X$ | $x$ | $Y_{\text{lv}}$ | $y_{\text{lv}}$ | $Y^*$ | $y^* = m\,x$ | Động lực $\Delta Y = Y_{\text{lv}} - Y^*$ |
|---|---|---|---|---|---|---|
| $0{,}0000$ | $0{,}0000$ | $0{,}00100$ | $0{,}00100$ | $0{,}00000$ | $0{,}00000$ | $0{,}00100$ |
| $0{,}0106$ | $0{,}0105$ | $0{,}00511$ | $0{,}00508$ | $0{,}00302$ | $0{,}00301$ | $0{,}00209$ |
| $0{,}0212$ | $0{,}0207$ | $0{,}00921$ | $0{,}00913$ | $0{,}00599$ | $0{,}00596$ | $0{,}00322$ |
| $0{,}0318$ | $0{,}0308$ | $0{,}01332$ | $0{,}01315$ | $0{,}00893$ | $0{,}00885$ | $0{,}00440$ |
| $0{,}0423$ | $0{,}0406$ | $0{,}01743$ | $0{,}01713$ | $0{,}01181$ | $0{,}01168$ | $0{,}00561$ |
| $0{,}0529$ | $0{,}0503$ | $0{,}02153$ | $0{,}02108$ | $0{,}01466$ | $0{,}01445$ | $0{,}00688$ |
| $0{,}0635$ | $0{,}0597$ | $0{,}02564$ | $0{,}02500$ | $0{,}01746$ | $0{,}01716$ | $0{,}00818$ |

Đường làm việc nằm hoàn toàn phía trên đường cân bằng, cho thấy quá trình hấp thu thực hiện được. Động lực truyền khối ở đỉnh tháp ($\Delta Y_2 = 0{,}00100$) nhỏ hơn nhiều so với đáy tháp ($\Delta Y_1 = 0{,}00818$).

![Đồ thị đường cân bằng và đường làm việc](figures/hinh_3_can_bang_lam_viec.png)

*Hình 1. Đường cân bằng, đường làm việc ($f = 1{,}5$) và đường làm việc tối thiểu của hệ MeOH–nước ở $30\ ^\circ\text{C},\ 1{,}2\text{ bar}$.*

---

### 3.5. Tính số đơn vị truyền khối NTU và chiều cao lớp đệm (Yêu cầu 5)

Theo phương pháp đơn vị truyền khối tổng quát pha khí, tích phân số dọc đường làm việc có hiệu chỉnh hệ số màng trơ $(1 - y)_{LM}^*$ cho:

$$
N_{OG} = \int_{y_2}^{y_1} \frac{(1 - y)_{LM}^*\,dy}{(1 - y)(y - y^*)} = 7{,}47
$$

Kiểm tra lại bằng công thức gần đúng Colburn (hệ loãng, đường cân bằng và đường làm việc thẳng) với $A = \frac{L_{tr}}{m G_{tr}} = 1{,}350$ và $S = \frac{1}{A} = 0{,}741$:

$$
N_{OG,\text{Colburn}} = \frac{\ln\left[(1 - S)\frac{y_1}{y_2} + S\right]}{1 - S} = \frac{\ln\left[(1 - 0{,}741)\times 25 + 0{,}741\right]}{1 - 0{,}741} = 7{,}63
$$

Hai kết quả lệch nhau khoảng $2{,}1\%$. Lấy giá trị tích phân chính xác **$N_{OG} = 7{,}47$**. Với $H_{OG} = 1{,}0\text{ m}$:

$$
Z_{\text{tt}} = N_{OG} \times H_{OG} = 7{,}47 \times 1{,}0 = 7{,}47\text{ m}
$$

Thêm hệ số dự phòng an toàn $20\%$ (bù sai số phân phối lỏng, cặn bẩn và độ bất định của $H$):

$$
Z_{\text{tk}} = 1{,}2 \times 7{,}47 = 8{,}96\text{ m} \quad \Longrightarrow \quad \text{Chọn } Z_{\text{tk}} = \mathbf{9{,}0\text{ m}} \text{ (chia thành 2 lớp đệm } \times\ 4{,}5\text{ m)}
$$

Tỉ lệ $Z_{\text{tk}}/D = 9{,}0/2{,}3 = 3{,}91$ phù hợp cho tháp hấp thu. Chia thành 2 lớp đệm $4{,}5\text{ m}$ để bố trí khay thu và tái phân phối lỏng ở giữa tháp, hạn chế chảy lệch thành và thuận tiện lắp bộ giải nhiệt trung gian nếu cần.

---

### 3.6. Tính đường kính tháp (Yêu cầu 6)

Tính tại đáy tháp nơi lưu lượng khí ẩm lớn nhất ($P = 120\text{ kPa},\ T = 303{,}15\text{ K}$):

$$
Q_{G,1} = V_0 \times \frac{T}{T_0} \times \frac{P_0}{P} = 18.000 \times \frac{303{,}15}{273{,}15} \times \frac{101{,}325}{120} = 16.868\text{ m}^3/\text{h} = 4{,}686\text{ m}^3/\text{s}
$$

Khối lượng mol trung bình và khối lượng riêng khí vào đáy tháp:

$$
M_{G,1} = y_1 M_{\text{MeOH}} + (1 - y_1)M_{tr} = 0{,}025 \times 32{,}04 + 0{,}975 \times 29{,}0 = 29{,}08\text{ kg/kmol}
$$

$$
\rho_{G,1} = \frac{P\,M_{G,1}}{R\,T} = \frac{120 \times 29{,}08}{8{,}3145 \times 303{,}15} = 1{,}384\text{ kg/m}^3
$$

Với vận tốc khí thiết kế $w_{\text{tk}} = 1{,}2\text{ m/s}$:

$$
A_{\text{tt}} = \frac{Q_{G,1}}{w_{\text{tk}}} = \frac{4{,}686}{1{,}2} = 3{,}905\text{ m}^2 \quad \Longrightarrow \quad D_{\text{tt}} = \sqrt{\frac{4 A_{\text{tt}}}{\pi}} = 2{,}230\text{ m}
$$

Chọn đường kính trong tháp **$D = 2{,}3\text{ m}$**:

$$
A_{\text{thực}} = \frac{\pi \times 2{,}3^2}{4} = 4{,}155\text{ m}^2, \qquad w_{\text{thực}} = \frac{4{,}686}{4{,}155} = 1{,}128\text{ m/s}\ (< 1{,}2\text{ m/s}), \qquad F = w_{\text{thực}}\sqrt{\rho_{G,1}} = 1{,}33\text{ Pa}^{0{,}5}
$$

Ở đỉnh tháp ($Q_{G,2} = 4{,}573\text{ m}^3/\text{s},\ \rho_{G,2} = 1{,}381\text{ kg/m}^3$), vận tốc khí ra là $w_2 = 1{,}101\text{ m/s}$. Chiều cao tổng ước tính của vỏ tháp $H_{\text{tổng}} \approx 15{,}0\text{ m}$ (gồm $9{,}0\text{ m}$ đệm + $2{,}0\text{ m}$ đỉnh + $1{,}5\text{ m}$ khoang tái phân phối giữa tháp + $2{,}5\text{ m}$ đáy chứa lỏng và phân phối khí).

![Mặt cắt sơ đồ cấu tạo tháp hấp thu T-101](figures/hinh_2_cau_tao_thap.png)

*Hình 2. Sơ đồ mặt cắt cấu tạo tháp hấp thu đệm 2 lớp T-101 ($D = 2{,}3\text{ m},\ Z_{\text{tk}} = 9{,}0\text{ m}$).*

---

### 3.7. Đánh giá hiệu quả thu hồi, ảnh hưởng nhiệt và tái sinh dung môi (Yêu cầu 7)

#### a) Hiệu quả thu hồi MeOH

- **Hiệu suất hấp thu theo tỉ số mol:** $\eta_Y = \frac{Y_1 - Y_2}{Y_1} \times 100\% = \mathbf{96{,}10\%}$ (theo phần mol là $96{,}00\%$).
- **Lượng MeOH thu hồi:** $618{,}15\text{ kg/h}$ ($\approx 4.945\text{ tấn/năm}$), đủ lớn để đưa về lại dây chuyền sản xuất formaldehyde.
- **Nồng độ phát thải khí ra:** $0{,}1\%\text{ mol} = 1.000\text{ ppmv}$, tương ứng nồng độ khối lượng theo lưu lượng khí ra chuẩn ($G_2 V_m = 17.568\text{ Nm}^3/\text{h}$) là **$1.429\text{ mg/Nm}^3$** ($25{,}11\text{ kg/h}$). Trước khi xả ra môi trường, cần đối chiếu giá trị này với quy chuẩn khí thải công nghiệp hiện hành; nếu vượt ngưỡng, cần bổ sung công đoạn xử lý sau tháp (hấp phụ than hoạt tính hoặc oxy hóa nhiệt xúc tác) hoặc tăng $L_{tr}/G_{tr}$.

#### b) Đánh giá ảnh hưởng của nhiệt hấp thu

Theo *Perry's* Bảng 2-120 [1, tr. 2-218], nhiệt hóa hơi của MeOH ở $30\ ^\circ\text{C}$ là $37{,}20\text{ kJ/mol}$; cộng thêm nhiệt hòa trộn loãng vào nước ($\approx 7{,}3\text{ kJ/mol}$) cho nhiệt hấp thu tổng $q_{\text{mol}} \approx 44{,}50\text{ kJ/mol}$. Tổng nhiệt lượng tỏa ra là $Q_{\text{hấp thu}} = 19{,}29 \times 44{,}50 / 3{,}6 = \mathbf{238{,}5\text{ kW}}$. Với nhiệt dung riêng pha lỏng $C_{p,L} \approx 3{,}98\text{ kJ/(kg}\cdot\text{K)}$ (*Perry's* Bảng 2-82 [1, tr. 2-157]):

$$
\Delta t_{\text{lỏng đoạn nhiệt}} = \frac{q\,M_{\text{MeOH}}}{C_{p,L}\,M_{\text{H}_2\text{O}}}(X_1 - X_2) = 39{,}4\text{ K}
$$

Khi tính cả nhiệt dung của dòng khí mang ($C_{p,G} \approx 29{,}5\text{ kJ/(kmol}\cdot\text{K)}$), độ tăng nhiệt độ đoạn nhiệt khoảng **$17{,}9\text{ K}$**. Vì $H$ tăng nhanh theo nhiệt độ ($P_s$ gần gấp đôi mỗi $+15\text{ K}$), khi thiết kế chi tiết nên lắp thêm thiết bị giải nhiệt trung gian E-101 lấy lỏng từ khay giữa hai lớp đệm để giữ nhiệt độ tháp quanh $30\text{–}35\ ^\circ\text{C}$.

#### c) Phương án tái sinh dung môi

Dung dịch đáy có lưu lượng $6.090{,}6\text{ kg/h}$ chứa $10{,}15\%\text{ kl MeOH}$. So sánh ba hướng xử lý:
1. **Chưng cất liên tục ở áp suất khí quyển (Khuyến nghị):** Hỗn hợp MeOH–nước không có điểm đẳng phí và độ bay hơi tương đối lớn ($\alpha \approx 3{,}5\text{–}7$). Chưng cất cho sản phẩm đỉnh MeOH $\ge 99{,}5\%\text{ kl}$ ($618{,}1\text{ kg/h}$) quay lại sản xuất và nước đáy $\le 0{,}02\%\text{ kl MeOH}$ ($x_2 \approx 0{,}0001 \ll y_2/m$) tuần hoàn về đỉnh tháp T-101.
2. **Nhả hấp (stripping) bằng khí hoặc hơi nước:** chỉ thu được hơi MeOH loãng, vẫn phải cô đặc lại nên kém kinh tế.
3. **Thải bỏ hoặc xử lý sinh học:** mất gần $5.000\text{ tấn/năm}$ MeOH và tạo tải lượng COD lớn.

Sơ đồ quy trình công nghệ khép kín gồm hấp thu T-101, chưng cất tái sinh T-102, trao đổi nhiệt hồi nhiệt E-102 và làm mát tuần hoàn E-105 được vẽ ở **Hình 3**. Ước tính sơ bộ tháp chưng cất T-102 ($\approx 12\text{–}15$ bậc lý thuyết, tỉ số hồi lưu $R \approx 1{,}2$) cho công suất nồi đun E-104 khoảng **$0{,}48\text{ MW}$** và ngưng tụ E-103 khoảng **$0{,}41\text{ MW}$** (sẽ kiểm tra lại bằng mô phỏng Aspen Plus/HYSYS dùng mô hình NRTL ở bước thiết kế kỹ thuật).

![Sơ đồ quy trình công nghệ hệ thống hấp thu và tái sinh dung môi](figures/hinh_1_pfd.png)

*Hình 3. Sơ đồ quy trình công nghệ (PFD) hệ thống hấp thu MeOH (T-101) và chưng cất tái sinh dung môi (T-102).*

---

### 3.8. Đánh giá và lựa chọn vật liệu đệm (Yêu cầu 8)

Thông số thủy lực của tháp: $G' = 1{,}561\text{ kg/(m}^2\cdot\text{s)}$, $L' = 0{,}407\text{ kg/(m}^2\cdot\text{s)}$, thông số dòng chảy $F_{LG} = \frac{L'}{G'}\sqrt{\frac{\rho_{G,1}}{\rho_{L,1} - \rho_{G,1}}} = \mathbf{0{,}00981}$. Tải tưới thể tích đạt $1{,}32\text{ m}^3/(\text{m}^2\cdot\text{h})$ ở đỉnh và $1{,}50\text{ m}^3/(\text{m}^2\cdot\text{h})$ ở đáy, thuộc vùng tải tưới thấp so với đường kính tháp $2{,}3\text{ m}$.

*Bảng 5. So sánh 3 loại vật liệu đệm theo số liệu Perry's [1, Bảng 14-13 & 14-14, tr. 14-58–14-60].*

| Tiêu chí | Vòng Raschig sứ 50 mm | Pall Ring kim loại 50 mm | Đệm cấu trúc Mellapak 250Y (SS316L) |
|---|---|---|---|
| Dạng hình học và kích thước | Ống trụ rỗng $d_p = 50\text{ mm}$ | Vòng trụ có cửa sổ, lưỡi uốn $d_p = 50\text{ mm}$ | Tấm thép dập nếp góc nghiêng $45^\circ$, có lỗ $4\text{ mm}$ |
| Diện tích bề mặt riêng $a$ ($\text{m}^2/\text{m}^3$) | $92$ | $105$ | **$250$** |
| Độ rỗng $\varepsilon$ ($\%$) | $74$ | $96$ | **$98$** |
| Hệ số đệm $F_p$ ($\text{m}^{-1}\ /\ \text{ft}^{-1}$) | $213\ /\ 64{,}9$ | $89\ /\ 27{,}1$ | **$66\ /\ 20{,}1$** |
| Khối lượng riêng đổ đống ($\text{kg/m}^3$) | $660$ | $198$ | Nhẹ (tấm mỏng $\sim 0{,}1\text{–}0{,}2\text{ mm}$) |
| Tỉ lệ $D/d_p$ | $46 \ge 10$ (đạt) | $46 \ge 10$ (đạt) | Không áp dụng (lắp theo mô-đun) |
| Khả năng làm ướt (hệ nước) | Kém (MWR cao, dễ chảy kênh) | Không đạt MWR ($6{,}0\text{ m}^3/\text{m}^2\cdot\text{h}$) | **Đạt ($\ge 1{,}0\text{ m}^3/\text{m}^2\cdot\text{h}$)** |
| Tổn thất áp suất và chi phí | $\Delta P$ cao nhất, rẻ nhất | $\Delta P$ thấp, trung bình | **$\Delta P$ thấp nhất**, chi phí đầu tư cao hơn |

**Kiểm tra tốc độ tưới tối thiểu (MWR) theo *Perry's* [1, tr. 14-76 & Bảng 14-15]:**
- Với đệm ngẫu nhiên (Bảng 14-15 nhân hệ số $2$ cho nước có sức căng bề mặt lớn $\sigma \approx 70\text{ mN/m}$ và nhân $(200/a)^{0{,}5}$ theo Eq. 14-167), Pall ring thép không gỉ yêu cầu MWR $\approx 6\text{–}8\text{ m}^3/(\text{m}^2\cdot\text{h})$, cao gấp $4\text{–}6$ lần tải thực tế ($1{,}32\text{–}1{,}50\text{ m}^3/\text{m}^2\cdot\text{h}$). Với tải tưới $1{,}32\text{–}1{,}50\text{ m}^3/(\text{m}^2\cdot\text{h})$, đệm Raschig và Pall ring 50 mm không đủ ướt, làm giảm diện tích tiếp xúc pha và tăng $H_{OG}$ thực tế.
- Với **đệm cấu trúc kim loại**, các tấm gấp nếp có vân nhám và lỗ $4\text{ mm}$ giúp trải đều màng lỏng; *Perry's* [1, tr. 14-76] khuyến nghị ngưỡng tối thiểu cho hệ nước là **$1{,}0\text{ m}^3/(\text{m}^2\cdot\text{h})$**. Tải tưới tại đỉnh ($1{,}32$) và đáy ($1{,}50$) đều vượt ngưỡng này.

**Kết luận chọn đệm:** Chọn **đệm cấu trúc kim loại Sulzer Mellapak 250Y, vật liệu thép không gỉ SS316L** ($a = 250\text{ m}^2/\text{m}^3$, $\varepsilon = 98\%$, $F_p = 66\text{ m}^{-1}$). Vật liệu SS316L cũng giúp chống ăn mòn nếu khí thải công đoạn formaldehyde có lẫn vết axit formic.

---

### 3.9. Thiết kế bộ phân phối lỏng và bộ tách giọt (Yêu cầu 9)

#### a) Bộ phân phối lỏng đỉnh tháp và khay tái phân phối

Theo *Perry's* [1, tr. 14-71] và Strigle [3], đệm cấu trúc dùng bộ phân phối trọng lực dạng **máng có lỗ (orifice trough distributor)** để tránh rò rỉ ở tải lỏng thấp, với mật độ điểm tưới khuyến nghị **$60\text{–}100\text{ điểm/m}^2$**, hệ số lưu lượng lỗ $K_D = 0{,}707$ và chiều cao cột áp lỏng trong máng $h = 100\text{–}150\text{ mm}$.

Tính theo lưu lượng lỏng **đỉnh tháp** $Q_{L,2} = 5{,}50\text{ m}^3/\text{h} = 1{,}527 \times 10^{-3}\text{ m}^3/\text{s}$:
- Bố trí **1 hộp phân phối chính + 9 máng nhánh**, mỗi máng $32$ lỗ $\implies$ tổng **$n_D = 288\text{ lỗ}$**, mật độ **$69{,}3\text{ điểm/m}^2$** (trong khoảng $60\text{–}100\text{ điểm/m}^2$).
- Chọn đường kính lỗ **$d_0 = 2{,}5\text{ mm}$** ($A_0 = 4{,}909 \times 10^{-6}\text{ m}^2$). Lưu lượng qua mỗi lỗ là $q_0 = 5{,}30 \times 10^{-6}\text{ m}^3/\text{s}$:

$$
v_0 = \frac{q_0}{K_D A_0} = \frac{5{,}30 \times 10^{-6}}{0{,}707 \times 4{,}909 \times 10^{-6}} = 1{,}527\text{ m/s} \quad \Longrightarrow \quad h = \frac{v_0^2}{2g} = \frac{1{,}527^2}{2 \times 9{,}81} = \mathbf{118{,}9\text{ mm}}
$$

- Kiểm tra ở $60\%$ tải: $h_{60\%} = 0{,}6^2 \times 118{,}9 = \mathbf{42{,}8\text{ mm}}$ ($\ge 25\text{ mm}$, vẫn phân phối đều).
- Lắp lưới lọc $\le 1\text{ mm}$ trên đường nước cấp để tránh tắc lỗ $\varnothing\,2{,}5\text{ mm}$; độ phẳng lắp đặt máng $\le \pm 3\text{ mm}$; diện tích khe hở cho khí đi lên giữa các máng $\ge 50\text{–}60\%$ tiết diện tháp.
- **Khay thu và tái phân phối lỏng giữa 2 lớp đệm:** dùng cùng cấu hình $288$ lỗ $\varnothing\,2{,}5\text{ mm}$ (ở lưu lượng đáy $Q_{L,1} = 6{,}21\text{ m}^3/\text{h}$, cột áp đạt $152{,}1\text{ mm}$, nằm trong chiều cao máng $200\text{ mm}$).

#### b) Bộ tách giọt đỉnh tháp (Demister)

Chọn bộ tách giọt dạng **lưới đan dây thép không gỉ SS316L** dày $150\text{ mm}$, tỉ trọng $144\text{ kg/m}^3$, đặt ngang trên đỉnh tháp (cách bộ phân phối lỏng $\ge 0{,}5\text{ m}$). Áp dụng phương trình Souders–Brown với $K = 0{,}1067\text{ m/s}$ theo *Perry's* Eq. (14-223) [1, tr. 14-111]:

$$
v_{\max} = K \sqrt{\frac{\rho_{L,2} - \rho_{G,2}}{\rho_{G,2}}} = 0{,}1067 \sqrt{\frac{995{,}7 - 1{,}381}{1{,}381}} = \mathbf{2{,}86\text{ m/s}}
$$

Vận tốc thiết kế cho phép là $0{,}75\,v_{\max} = 2{,}15\text{ m/s}$. Thực tế, vận tốc khí ra qua toàn tiết diện lưới là $w_2 = 1{,}10\text{ m/s} = \mathbf{38{,}4\%\,v_{\max}}$ (vùng làm việc hiệu quả $>30\%$ và an toàn dưới $75\%\,v_{\max}$), tổn thất áp suất qua lưới khoảng $0{,}10\text{ kPa}$, hiệu suất tách giọt $\ge 99\%$ cho giọt $\ge 5\text{–}10\ \mu\text{m}$.

---

### 3.10. Kiểm tra tổn thất áp suất và nguy cơ ngập lụt (Yêu cầu 10)

Sử dụng đồ thị tương quan tổn thất áp suất tổng quát (GPDC) của Eckert/Strigle cho đệm ngẫu nhiên (*Perry's* Hình 14-55) và Kister–Gill cho đệm cấu trúc (*Perry's* Hình 14-56) [1, tr. 14-57; 2] với $F_{LG} = 0{,}00981$, độ nhớt động học $\nu_L = 0{,}92\text{ cSt}$ ($\nu^{0{,}05} = 0{,}996$), và thông số khả năng $C_s$:

$$
C_s = w_{\text{thực}}\sqrt{\frac{\rho_{G,1}}{\rho_{L,1} - \rho_{G,1}}} = 1{,}128 \times \sqrt{\frac{1{,}384}{980{,}0 - 1{,}384}} = 0{,}0424\text{ m/s} = 0{,}1392\text{ ft/s}
$$

$$
CP = C_s\,F_p^{0{,}5}\,\nu_L^{0{,}05} \quad (F_p\text{ tính bằng ft}^{-1}), \qquad \Delta P_{\text{ngập}} = 0{,}115\,F_p^{0{,}7}\ (\text{in. H}_2\text{O/ft})
$$

*Bảng 6. Kết quả kiểm tra ngập lụt và tổn thất áp suất theo GPDC ($Z_{\text{tk}} = 9{,}0\text{ m}$).*

| Loại đệm | $F_p$ ($\text{ft}^{-1}$) | $CP$ | $\Delta P_{\text{ngập}}$ ($\text{in. H}_2\text{O/ft}$) | $CP_{\text{ngập}}$ | % ngập | $w_{\text{ngập}}$ (m/s) | $\Delta P$ (Pa/m) | $\Delta P_{\text{đệm}}$ (kPa) |
|---|---|---|---|---|---|---|---|---|
| Raschig sứ 50 mm | $64{,}9$ | $1{,}116$ | $2{,}13$ | $2{,}15$ | $51{,}9\%$ | $2{,}17$ | $197$ | $1{,}78$ |
| Pall ring kim loại 50 mm | $27{,}1$ | $0{,}722$ | $1{,}16$ | $2{,}01$ | $35{,}9\%$ | $3{,}14$ | $70$ | $0{,}63$ |
| **Mellapak 250Y (chọn)** | **$20{,}1$** | **$0{,}621$** | **$0{,}94$** | **$1{,}91$** | **$32{,}5\%$** | **$3{,}47$** | **$49$** | **$0{,}44$** |

Tổng tổn thất áp suất toàn tháp khi dùng đệm cấu trúc Mellapak 250Y:

$$
\Delta P_{\text{tổng}} = \Delta P_{\text{đệm}} + \Delta P_{\text{phân phối + lưới đỡ}} + \Delta P_{\text{tách giọt}} + \Delta P_{\text{cửa khí}} = 0{,}44 + 0{,}15 + 0{,}10 + 0{,}15 = \mathbf{0{,}84\text{ kPa}}
$$

**Nhận xét thủy lực:**
1. Tháp làm việc ở **$32{,}5\%$ giới hạn ngập** ($w_{\text{thực}} = 1{,}13\text{ m/s} \ll w_{\text{ngập}} = 3{,}47\text{ m/s}$) nên không bị ngập lụt.
2. Tổng trở lực toàn tháp khoảng $0{,}84\text{ kPa}$ ($0{,}7\%$ áp suất làm việc $120\text{ kPa}$), thuận lợi cho việc chọn quạt thổi khí.
3. Với vận tốc thiết kế $1{,}2\text{ m/s}$ theo đề bài, đường kính $D = 2{,}3\text{ m}$ khá rộng về mặt khí động học; nếu thu nhỏ $D$ xuống $1{,}8\text{–}2{,}0\text{ m}$ ở bước tối ưu chi phí, vận tốc khí tăng lên $1{,}5\text{–}1{,}8\text{ m/s}$ ($\sim 50\%$ ngập) đồng thời tăng mật độ tưới lỏng $L_V/A$ nên việc làm ướt đệm còn thuận lợi hơn (chỉ tăng nhẹ $\Delta P$). Báo cáo giữ nguyên $D = 2{,}3\text{ m}$ theo yêu cầu đề bài.

---

## IV. TỔNG KẾT VÀ KIẾN NGHỊ

### 4.1. Tổng hợp thông số thiết kế

*Bảng 7. Bảng tổng hợp thông số thiết kế tháp hấp thu MeOH T-101.*

| Hạng mục | Thông số thiết kế |
|---|---|
| Lượng MeOH hấp thu ($G_{\text{hấp thu}}$) | $19{,}29\text{ kmol/h}\ (618{,}15\text{ kg/h})$ |
| Lưu lượng nước tối thiểu ($L_{tr,\min}$) | $202{,}52\text{ kmol/h}\ (3.648{,}3\text{ kg/h})$ |
| Hệ số dư dung môi ($f$) và nước vận hành ($L_{tr}$) | $f = 1{,}5 \implies 303{,}77\text{ kmol/h}\ (5.472{,}5\text{ kg/h};\ 5{,}50\text{ m}^3/\text{h})$ |
| Dung dịch đáy tháp ($L_1$) | $6.090{,}6\text{ kg/h}\ (6{,}21\text{ m}^3/\text{h});\ x_1 = 5{,}97\%\text{ mol}\ (10{,}15\%\text{ kl})$ |
| Hiệu suất hấp thu ($\eta_Y$) | $96{,}10\%$ (khí ra $1.429\text{ mg/Nm}^3$) |
| Cân bằng pha ở $30\ ^\circ\text{C},\ 1{,}2\text{ bar}$ | $H = 34{,}49\text{ kPa}\ (\gamma_\infty = 1{,}575);\ m = 0{,}2874$ |
| Số đơn vị truyền khối ($N_{OG}$) và chiều cao ($Z_{\text{tk}}$) | $N_{OG} = 7{,}47;\ H_{OG} = 1{,}0\text{ m} \implies Z_{\text{tk}} = 9{,}0\text{ m}$ ($2 \times 4{,}5\text{ m}$) |
| Đường kính tháp ($D$) và chiều cao tổng ($H_{\text{tổng}}$) | $D = 2{,}3\text{ m}\ (w_1 = 1{,}13\text{ m/s});\ H_{\text{tổng}} \approx 15{,}0\text{ m}$ |
| Vật liệu đệm lựa chọn | Đệm cấu trúc Sulzer Mellapak 250Y, SS316L ($a = 250\text{ m}^2/\text{m}^3,\ \varepsilon = 98\%$) |
| Bộ phân phối lỏng | Máng lỗ SS316L: $288$ lỗ $\varnothing\,2{,}5\text{ mm}$ ($69{,}3\text{ điểm/m}^2$),\ $h = 118{,}9\text{ mm}$ |
| Bộ tách giọt đỉnh | Lưới đan SS316L dày $150\text{ mm}$, $w_2/v_{\max} = 38{,}4\%$ |
| Tổn thất áp suất và % ngập | $\Delta P_{\text{tổng}} \approx 0{,}84\text{ kPa}$;\ $32{,}5\%$ ngập |
| Tái sinh dung môi | Chưng cất T-102 (thu MeOH $\ge 99{,}5\%\text{ kl}$, nồi đun $\approx 0{,}48\text{ MW}$) |

### 4.2. Kiến nghị thiết kế chi tiết

1. **Giải nhiệt trung gian:** Bổ sung bộ trao đổi nhiệt E-101 giữa hai lớp đệm để giữ nhiệt độ lỏng ổn định quanh $30\text{–}35\ ^\circ\text{C}$, tránh suy giảm động lực truyền khối.
2. **Kiểm tra phát thải:** Đối chiếu nồng độ $1.429\text{ mg/Nm}^3$ với quy chuẩn khí thải hiện hành và bổ sung công đoạn xử lý sau tháp nếu cần.
3. **Chất lượng nước tuần hoàn:** Giữ hàm lượng MeOH trong nước đáy T-102 ở mức $\le 0{,}02\%\text{ kl}$ để đảm bảo hiệu suất hấp thu ở đỉnh tháp.

---

## TÀI LIỆU THAM KHẢO

[1] Green, D. W., & Southard, M. Z. (Eds.). (2019). *Perry's Chemical Engineers' Handbook* (9th ed.). McGraw-Hill Education. (Bảng 2-23 tr. 2-90; Bảng 2-57 tr. 2-107; Bảng 2-82 tr. 2-157; Bảng 2-120 tr. 2-218; Hình 14-55 & 14-56 tr. 14-57; Bảng 14-13 & 14-14 tr. 14-58–14-60; Phân phối lỏng tr. 14-71; MWR & Bảng 14-15 tr. 14-76; Tách giọt Eq. 14-223 tr. 14-111).

[2] Kister, H. Z. (1992). *Distillation Design*. McGraw-Hill.

[3] Strigle, R. F. (1994). *Packed Tower Design and Applications* (2nd ed.). Gulf Publishing Company.

---

## PHỤ LỤC A. DANH MỤC KÝ HIỆU VÀ CHỮ VIẾT TẮT

*(Trình bày gọn trong 1 trang A4 riêng biệt khi dàn trang `.docx`.)*

*Bảng A.1. Danh mục các ký hiệu sử dụng trong báo cáo.*

| Ký hiệu | Ý nghĩa | Đơn vị | Mục / Nguồn |
|---|---|---|---|
| $A$ | Hệ số hấp thu ($A = L_{tr}/(m\,G_{tr})$) | — | 3.3, 3.5 |
| $A_{\text{tt}},\ A_{\text{thực}},\ A_0$ | Tiết diện tính toán, thực tế của tháp và tiết diện 1 lỗ phân phối | $\text{m}^2$ | 3.6, 3.9 |
| $a$ | Diện tích bề mặt riêng của vật liệu đệm | $\text{m}^2/\text{m}^3$ | 3.8 [1] |
| $C_p$ | Nhiệt dung riêng đẳng áp (pha lỏng $C_{p,L}$, pha khí $C_{p,G}$) | $\text{kJ/(kg}\cdot\text{K)}$, $\text{kJ/(kmol}\cdot\text{K)}$ | 3.7 [1] |
| $C_s,\ CP$ | Thông số khả năng và tung độ đồ thị GPDC ($CP = C_s F_p^{0{,}5}\nu_L^{0{,}05}$) | $\text{m/s}$ (hoặc $\text{ft/s}$), — | 3.10 [1] |
| $D,\ D_{\text{tt}}$ | Đường kính trong thiết kế và tính toán của tháp | $\text{m}$ | 3.6 |
| $d_0,\ d_p$ | Đường kính lỗ phân phối lỏng; kích thước danh nghĩa của đệm | $\text{mm}$ | 3.8, 3.9 |
| $F$ | Hệ số tải khí động học ($F = w_{\text{thực}}\sqrt{\rho_{G,1}}$) | $\text{Pa}^{0{,}5}$ | 3.6 |
| $F_{LG}$ | Thông số dòng chảy trên hoành độ GPDC | — | 3.8, 3.10 [1] |
| $F_p$ | Hệ số đệm (packing factor) | $\text{m}^{-1}$ (hoặc $\text{ft}^{-1}$) | 3.8, 3.10 [1] |
| $f$ | Hệ số dư dung môi ($f = L_{tr}/L_{tr,\min}$) | — | 3.3 |
| $G_1,\ G_2,\ G_{tr}$ | Suất lượng mol khí tổng vào đáy, ra đỉnh và khí trơ | $\text{kmol/h}$ | 3.1 |
| $G_{\text{hấp thu}}$ | Lượng MeOH được hấp thu trong tháp | $\text{kmol/h}$, $\text{kg/h}$ | 3.1 |
| $G',\ L'$ | Tốc độ khối lượng pha khí và pha lỏng theo tiết diện tháp | $\text{kg/(m}^2\cdot\text{s)}$ | 3.8, 3.10 |
| $H$ | Hằng số định luật Henry ($p_i = H\,x_i$) | $\text{kPa}$ (hoặc $\text{atm}$) | 3.1 [1] |
| $H_{OG}$ | Chiều cao một đơn vị truyền khối tổng quát theo pha khí (HTU) | $\text{m}$ | 2.1, 3.5 |
| $H_{\text{tổng}},\ h$ | Chiều cao tổng của tháp; cột áp lỏng trong máng phân phối | $\text{m}$, $\text{mm}$ | 3.6, 3.9 |
| $K,\ K_D$ | Hằng số Souders–Brown (tách giọt); hệ số lưu lượng lỗ phân phối | $\text{m/s}$, — | 3.9 [1] |
| $L_{tr},\ L_{tr,\min},\ L_1$ | Suất lượng dung môi vận hành, tối thiểu và dung dịch đáy | $\text{kmol/h}$, $\text{kg/h}$ | 3.2, 3.3 |
| $M_i$ | Khối lượng mol của cấu tử hoặc dòng $i$ | $\text{kg/kmol}$ | 3.1, 3.6 |
| $m$ | Hệ số phân bố cân bằng pha ($m = H/P$) | — | 3.1 |
| $N_{OG}$ | Số đơn vị truyền khối tổng quát theo pha khí (NTU) | — | 3.5 |
| $n_D$ | Tổng số lỗ (điểm tưới) của bộ phân phối lỏng | lỗ | 3.9 |
| $P,\ P_s$ | Áp suất làm việc của tháp; áp suất hơi bão hòa MeOH | $\text{kPa}$ (hoặc $\text{bar}$) | 2.1, 3.1 |
| $Q_G,\ Q_L,\ Q_{\text{hấp thu}}$ | Lưu lượng thể tích pha khí, pha lỏng; nhiệt lượng hấp thu | $\text{m}^3/\text{h}$ ($\text{m}^3/\text{s}$), $\text{kW}$ | 3.6, 3.7 |
| $q,\ R$ | Nhiệt hấp thu riêng; tỉ số hồi lưu cột chưng cất | $\text{kJ/kg}$, — | 3.7 |
| $S$ | Hệ số nhả hấp ($S = 1/A = m G_{tr}/L_{tr}$) | — | 3.5 |
| $T,\ t$ | Nhiệt độ tuyệt đối và nhiệt độ bách phân | $\text{K}$, $^\circ\text{C}$ | 2.1, 3.7 |
| $V_0,\ V_m$ | Lưu lượng khí ở điều kiện chuẩn; thể tích mol chuẩn | $\text{Nm}^3/\text{h}$, $\text{Nm}^3/\text{kmol}$ | 2.1, 3.1 |
| $v_0,\ v_{\max}$ | Vận tốc lỏng qua lỗ phân phối; vận tốc tối đa qua lưới tách giọt | $\text{m/s}$ | 3.9 [1] |
| $w_{\text{tk}},\ w_{\text{thực}},\ w_{\text{ngập}}$ | Vận tốc khí thiết kế, thực tế và vận tốc ngập lụt | $\text{m/s}$ | 3.6, 3.10 |
| $x,\ X;\ y,\ Y$ | Phần mol và tỉ số mol MeOH trong pha lỏng ($x, X$) và pha khí ($y, Y$) | — | 3.1–3.4 |
| $y^*,\ Y^*,\ X_{1,\max}$ | Nồng độ cân bằng và tỉ số mol lỏng cực đại ở đáy tháp | — | 3.1, 3.2 |
| $Z_{\text{tt}},\ Z_{\text{tk}}$ | Chiều cao lớp đệm tính toán và thiết kế | $\text{m}$ | 3.5 |
| $\gamma_\infty,\ \varepsilon,\ \eta_Y$ | Hệ số hoạt độ vô cùng loãng; độ rỗng đệm; hiệu suất hấp thu | —, $\%$, $\%$ | 3.1, 3.7, 3.8 |
| $\Delta P,\ \Delta Y,\ \nu_L,\ \rho$ | Tổn thất áp suất; động lực truyền khối; độ nhớt động học; khối lượng riêng | $\text{kPa}$ ($\text{Pa/m}$), —, $\text{cSt}$, $\text{kg/m}^3$ | 3.4, 3.6, 3.10 |

*Bảng A.2. Danh mục chữ viết tắt.*

| Viết tắt | Ý nghĩa đầy đủ |
|---|---|
| GPDC | Generalized Pressure Drop Correlation (Đồ thị tương quan tổn thất áp suất tổng quát) |
| HTU / NTU | Height of a Transfer Unit / Number of Transfer Units (Chiều cao / Số đơn vị truyền khối) |
| MeOH | Methanol ($\text{CH}_3\text{OH}$) |
| MWR | Minimum Wetting Rate (Tốc độ tưới tối thiểu để làm ướt đệm) |
| PFD | Process Flow Diagram (Lưu đồ công nghệ hệ thống) |
| SS316L | Thép không gỉ Austenitic 316L (chống ăn mòn axit hữu cơ) |
| TĐN | Thiết bị trao đổi nhiệt |

---

## PHỤ LỤC B. TÓM TẮT CÁC CÔNG THỨC CHÍNH

$$
\begin{aligned}
G_1 &= \frac{V_0}{V_m}, \qquad G_{tr} = G_1(1 - y_1), \qquad Y = \frac{y}{1 - y}, \qquad X = \frac{x}{1 - x} \\[4pt]
m &= \frac{H}{P} = \frac{\gamma_\infty P_s}{P}, \qquad Y^* = \frac{mX/(1+X)}{1 - mX/(1+X)} \\[4pt]
G_{\text{hấp thu}} &= G_{tr}(Y_1 - Y_2), \qquad L_{tr,\min} = \frac{G_{tr}(Y_1 - Y_2)}{X_{1,\max} - X_2}, \qquad L_{tr} = f \cdot L_{tr,\min} \\[4pt]
\text{Đường làm việc: } Y &= Y_2 + \frac{L_{tr}}{G_{tr}}(X - X_2) \\[4pt]
N_{OG} &= \int_{y_2}^{y_1} \frac{(1 - y)_{LM}^*\,dy}{(1 - y)(y - y^*)}, \qquad N_{OG,\text{Colburn}} = \frac{\ln\left[(1 - S)\frac{y_1}{y_2} + S\right]}{1 - S}, \qquad Z = H_{OG}\cdot N_{OG} \\[4pt]
D &= \sqrt{\frac{4 Q_{G,1}}{\pi w_{\text{tk}}}}, \qquad v_0 = \frac{q_0}{K_D A_0}, \qquad h = \frac{v_0^2}{2g}, \qquad v_{\max} = K\sqrt{\frac{\rho_{L,2} - \rho_{G,2}}{\rho_{G,2}}} \\[4pt]
F_{LG} &= \frac{L'}{G'}\sqrt{\frac{\rho_{G,1}}{\rho_{L,1} - \rho_{G,1}}}, \qquad CP = C_s F_p^{0{,}5}\nu_L^{0{,}05}, \qquad \Delta P_{\text{ngập}} = 0{,}115\,F_p^{0{,}7}
\end{aligned}
$$
