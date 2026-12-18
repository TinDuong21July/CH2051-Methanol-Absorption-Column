## I. LỜI NÓI ĐẦU

Trong dây chuyền sản xuất formaldehyde từ methanol (MeOH), dòng khí thải phát sinh từ các thiết bị công nghệ thường còn mang theo một lượng đáng kể hơi MeOH. Việc thu hồi cấu tử này không chỉ giúp giảm phát thải hợp chất hữu cơ dễ bay hơi (VOC) ra môi trường, mà còn tận dụng lại nguồn nguyên liệu có giá trị kinh tế cho công đoạn sản xuất.

Do MeOH hòa tan hoàn toàn trong nước ở điều kiện thường, phương pháp hấp thu bằng nước trong tháp đệm chảy ngược dòng là giải pháp công nghệ phù hợp, có cấu tạo đơn giản và thuận tiện khi vận hành. Báo cáo này trình bày quy trình tính toán và thiết kế sơ bộ hệ thống tháp hấp thu MeOH công suất $18.000\ \text{Nm}^3/\text{h}$ cho Nhóm 9, bao gồm:

- Cân bằng pha, cân bằng vật chất và lựa chọn lưu lượng dung môi vận hành.
- Xây dựng đường cân bằng, đường làm việc, tính số đơn vị truyền khối ($N_{OG}$) và chiều cao lớp đệm.
- Xác định đường kính tháp, đánh giá hiệu quả thu hồi, hiệu ứng nhiệt hấp thu và phương án tái sinh dung môi.
- So sánh, lựa chọn vật liệu đệm, thiết kế thiết bị nội bộ (bộ phân phối lỏng, bộ tách giọt) và kiểm tra thủy lực (tổn thất áp suất, giới hạn ngập lụt).

## II. ĐỀ BÀI VÀ THÔNG SỐ ĐẦU VÀO

### 2.1. Thông số thiết kế (Nhóm 9)

Dòng khí chứa hơi MeOH từ công đoạn sản xuất formaldehyde được đưa vào đáy tháp đệm hấp thu chảy ngược dòng, sử dụng nước sạch làm dung môi. Các thông số đầu vào của đề bài được tổng hợp trong Bảng 1.

**Bảng 1.** *Thông số đầu vào của đề bài thiết kế tháp hấp thu MeOH.*

| Thông số | Ký hiệu | Giá trị |
|---|---|---|
| Lưu lượng khí vào (điều kiện chuẩn $0\ ^\circ\text{C},\ 1\ \text{atm}$) | $V_0$ | $18.000\ \text{Nm}^3/\text{h}$ |
| Áp suất làm việc | $P$ | $1{,}2\ \text{bar}\ (120\ \text{kPa})$ |
| Nhiệt độ làm việc | $T\ (t)$ | $30\ ^\circ\text{C}\ (303{,}15\ \text{K})$ |
| Nồng độ MeOH trong khí vào | $y_1$ | $2{,}5\ \%\text{ mol}$ |
| Nồng độ MeOH trong khí ra | $y_2$ | $0{,}1\ \%\text{ mol}$ |
| Dung môi hấp thu | — | Nước sạch ($x_2 = 0,\ X_2 = 0$) |
| Hằng số Henry | $H$ | Tra sổ tay (Mục 3.1) |
| Chiều cao một đơn vị truyền khối theo pha khí | $H_{OG}$ | $1{,}0\ \text{m}$ |
| Vận tốc khí thiết kế | $w_{\text{tk}}$ | $1{,}2\ \text{m/s}$ |

Các yêu cầu thiết kế cần thực hiện gồm 10 nội dung chính:

1. Xác định lượng MeOH cần hấp thu.
2. Xác định lưu lượng nước tối thiểu.
3. Lựa chọn và tính lưu lượng nước vận hành.
4. Xây dựng đường cân bằng và đường làm việc.
5. Tính số đơn vị truyền khối (NTU) và chiều cao lớp đệm.
6. Tính đường kính tháp.
7. Đánh giá hiệu quả thu hồi và đề xuất phương án tái sinh dung môi.
8. Đánh giá, lựa chọn vật liệu đệm (so sánh vòng Raschig, Pall Ring và đệm cấu trúc; xác định $d_p$, $\varepsilon$, $a$).
9. Thiết kế bộ phân phối lỏng và bộ tách giọt đỉnh tháp.
10. Kiểm tra tổn thất áp suất và nguy cơ ngập lụt.

### 2.2. Các giả thiết tính toán

Để thực hiện tính toán thiết kế sơ bộ, báo cáo áp dụng các giả thiết sau:

- **Thể tích mol chuẩn:** Ở điều kiện chuẩn ($0\ ^\circ\text{C}$, $101{,}325\ \text{kPa}$), khí được xem là khí lý tưởng với $V_m = 22{,}414\ \text{Nm}^3/\text{kmol}$.
- **Tính chất khí trơ:** Khí trơ mang có khối lượng mol trung bình xấp xỉ không khí, $M_{tr} = 29{,}0\ \text{kg/kmol}$. Giả thiết dòng khí vào đã bão hòa hơi nước nên bỏ qua sự bay hơi của nước trong tháp.
- **Điều kiện dung môi và nhiệt độ:** Nước cấp ở đỉnh tháp tinh khiết ($x_2 = 0$). Quá trình hấp thu chính được tính đẳng nhiệt tại $30\ ^\circ\text{C}$ theo đề bài; ảnh hưởng của nhiệt hấp thu được đánh giá riêng tại Mục 3.7b.
- **Cân bằng pha:** Trong vùng nồng độ loãng, hệ MeOH–nước tuân theo định luật Henry với dạng $y^* = m\,x$, trong đó $m = H/P$.
- **Chiều cao đơn vị truyền khối:** Giá trị $H_{OG} = 1{,}0\ \text{m}$ là chiều cao một đơn vị truyền khối tổng quát theo pha khí và được giả thiết không đổi dọc theo chiều cao tháp.

## III. NỘI DUNG THIẾT KẾ VÀ TÍNH TOÁN

Danh mục các ký hiệu và chữ viết tắt sử dụng trong toàn bộ báo cáo được tổng hợp chi tiết tại Phụ lục A.

### 3.1. Cơ sở cân bằng pha và lượng MeOH cần hấp thu (Yêu cầu 1)

#### a) Xác định hằng số Henry và hệ số phân bố ở $30\ ^\circ\text{C}$

Theo Sổ tay Kỹ sư Hóa học Perry [1, Bảng 2-120, tr. 2-218], áp suất hơi bão hòa của MeOH tinh khiết ở $300{,}00\ \text{K}$ là $18{,}682\ \text{kPa}$ và ở $315{,}00\ \text{K}$ là $38{,}692\ \text{kPa}$.

Tiến hành nội suy theo phương trình Clausius–Clapeyron đến nhiệt độ làm việc $T = 303{,}15\ \text{K}$ ($30\ ^\circ\text{C}$):

$$
\ln P_s(T) = \ln(18{,}682) + \frac{\ln(38{,}692) - \ln(18{,}682)}{\dfrac{1}{315{,}00} - \dfrac{1}{300{,}00}} \left(\frac{1}{303{,}15} - \frac{1}{300{,}00}\right)
$$

$$
P_s(30\ ^\circ\text{C}) = 21{,}90\ \text{kPa} \quad (= 164{,}3\ \text{mmHg})
$$

Theo tài liệu [1, Bảng 2-23, tr. 2-90], hằng số Henry của MeOH trong nước ở $25\ ^\circ\text{C}$ là $H(25\ ^\circ\text{C}) = 0{,}263\ \text{atm} = 26{,}65\ \text{kPa}$. Đối chiếu với áp suất hơi bão hòa của MeOH ở $25\ ^\circ\text{C}$ ($P_s \approx 16{,}97\ \text{kPa}$) [1, Bảng 2-120, tr. 2-218], ta chọn hệ số hoạt độ vô cùng loãng $\gamma_\infty = 1{,}575$.

Do $\gamma_\infty$ thay đổi không đáng kể trong khoảng nhiệt độ $25\text{–}30\ ^\circ\text{C}$, hằng số Henry và hệ số phân bố cân bằng tại $30\ ^\circ\text{C}$, $P = 120\ \text{kPa}$ lần lượt là:

$$
H = \gamma_\infty \cdot P_s(30\ ^\circ\text{C}) = 1{,}575 \times 21{,}90 = 34{,}49\ \text{kPa}
$$

$$
m = \frac{H}{P} = \frac{34{,}49}{120} = 0{,}2874
$$

Phương trình đường cân bằng theo phần mol là $y^* = 0{,}2874\,x$. Khi chuyển sang hệ tọa độ tỉ số mol với $Y = \dfrac{y}{1 - y}$ và $X = \dfrac{x}{1 - x}$, phương trình đường cân bằng có dạng:

$$
Y^* = \frac{m\,\dfrac{X}{1 + X}}{1 - m\,\dfrac{X}{1 + X}}
$$

#### b) Tính lượng MeOH cần hấp thu

Suất lượng mol khí vào tổng ($G_1$) và suất lượng mol khí trơ ($G_{tr}$):

$$
G_1 = \frac{V_0}{V_m} = \frac{18.000}{22{,}414} = 803{,}07\ \text{kmol/h}
$$

$$
G_{tr} = G_1(1 - y_1) = 803{,}07 \times (1 - 0{,}025) = 782{,}99\ \text{kmol/h}
$$

Quy đổi nồng độ MeOH trong pha khí từ phần mol sang tỉ số mol tại đáy tháp ($Y_1$) và đỉnh tháp ($Y_2$):

$$
Y_1 = \frac{y_1}{1 - y_1} = \frac{0{,}025}{1 - 0{,}025} = 0{,}02564\ \frac{\text{kmol MeOH}}{\text{kmol khí trơ}}
$$

$$
Y_2 = \frac{y_2}{1 - y_2} = \frac{0{,}001}{1 - 0{,}001} = 0{,}001001\ \frac{\text{kmol MeOH}}{\text{kmol khí trơ}}
$$

Từ đó, xác định các dòng cấu tử khí chính như sau:

- **Lượng MeOH trong khí vào:** $G_1 y_1 = 803{,}07 \times 0{,}025 = 20{,}077\ \text{kmol/h}$.
- **Lượng MeOH còn lại trong khí ra:** $G_{tr} Y_2 = 782{,}99 \times 0{,}001001 = 0{,}784\ \text{kmol/h}$ (tương ứng $25{,}11\ \text{kg/h}$).
- **Suất lượng mol khí ra đỉnh:** $G_2 = G_{tr} + G_{tr} Y_2 = 783{,}78\ \text{kmol/h}$.

Lượng MeOH cần hấp thu trong tháp (với $M_{\text{MeOH}} = 32{,}04\ \text{kg/kmol}$):

$$
G_{\text{hấp thu}} = G_{tr}(Y_1 - Y_2) = 782{,}99 \times (0{,}02564 - 0{,}001001) = 19{,}29\ \text{kmol/h}
$$

$$
G_{\text{hấp thu, kl}} = G_{\text{hấp thu}} \cdot M_{\text{MeOH}} = 19{,}293 \times 32{,}04 = 618{,}15\ \text{kg/h}
$$

Quy đổi theo thời gian vận hành, lượng MeOH thu hồi đạt khoảng $14{,}84\ \text{tấn/ngày}$ (tương đương khoảng $4.945\ \text{tấn/năm}$ nếu nhà máy hoạt động $8.000\ \text{h/năm}$).

### 3.2. Lượng nước tối thiểu (Yêu cầu 2)

Ở chế độ lượng dung môi tối thiểu ($L_{tr,\min}$), dung dịch rời đáy tháp đạt trạng thái cân bằng với dòng khí đi vào đáy tháp ($y_1^* = y_1$). Nồng độ phần mol cực đại và tỉ số mol cực đại của MeOH trong pha lỏng ở đáy tháp lần lượt là:

$$
x_{1,\max} = \frac{y_1}{m} = \frac{0{,}025}{0{,}2874} = 0{,}08698
$$

$$
X_{1,\max} = \frac{x_{1,\max}}{1 - x_{1,\max}} = \frac{0{,}08698}{1 - 0{,}08698} = 0{,}09527\ \frac{\text{kmol MeOH}}{\text{kmol nước}}
$$

Áp dụng phương trình cân bằng vật chất toàn tháp tại điểm kẹp đáy tháp với $X_2 = 0$ và $M_{\text{H}_2\text{O}} = 18{,}015\ \text{kg/kmol}$:

$$
L_{tr,\min} = \frac{G_{tr}(Y_1 - Y_2)}{X_{1,\max} - X_2} = \frac{19{,}293}{0{,}09527 - 0} = 202{,}52\ \text{kmol/h} = 3.648{,}3\ \text{kg/h}
$$

Tỉ số lưu lượng lỏng–khí tối thiểu:

$$
\left(\frac{L_{tr}}{G_{tr}}\right)_{\min} = \frac{L_{tr,\min}}{G_{tr}} = \frac{202{,}52}{782{,}99} = 0{,}2586
$$

### 3.3. Lưu lượng nước vận hành (Yêu cầu 3)

Trong thực tế thiết kế tháp hấp thu, hệ số dư dung môi $f = L_{tr}/L_{tr,\min}$ thường được chọn trong khoảng $1{,}2\text{–}2{,}0$ nhằm cân bằng giữa chi phí đầu tư (chiều cao tháp) và chi phí vận hành (tái sinh dung môi). Bảng 2 trình bày kết quả khảo sát độ nhạy của các thông số chính ứng với ba giá trị $f = 1{,}2$, $1{,}3$ và $1{,}5$.

**Bảng 2.** *So sánh ảnh hưởng của hệ số dư dung môi $f$ đến thông số thiết kế.*

| Hệ số $f$ | $L_{tr}$ (kmol/h) | $L_{tr}$ (kg/h) | $A = \dfrac{L_{tr}}{m\,G_{tr}}$ | $N_{OG}$ | $Z_{\text{tt}}$ (m) | Nồng độ đáy (% kl) | Tải tưới đỉnh ($\text{m}^3/(\text{m}^2\cdot\text{h})$) |
|---|---|---|---|---|---|---|---|
| $1{,}2$ | $243{,}02$ | $4.378{,}0$ | $1{,}080$ | $12{,}42$ | $12{,}42$ | $12{,}37$ | $1{,}06$ |
| $1{,}3$ | $263{,}27$ | $4.742{,}8$ | $1{,}170$ | $9{,}79$ | $9{,}79$ | $11{,}53$ | $1{,}15$ |
| $1{,}5$ (chọn) | $303{,}77$ | $5.472{,}5$ | $1{,}350$ | $7{,}47$ | $7{,}47$ | $10{,}15$ | $1{,}32$ |

Cơ sở lựa chọn hệ số dư dung môi $f = 1{,}5$:

- **Loại phương án $f = 1{,}2$:** Hệ số hấp thu $A = 1{,}080$ nằm sát ngưỡng $A = 1$, khiến $N_{OG}$ tăng cao lên $12{,}42$ (chiều cao đệm sau khi nhân hệ số an toàn vượt quá $14\ \text{m}$). Đồng thời, tải tưới đỉnh chỉ vừa chạm ngưỡng tối thiểu $1{,}0\ \text{m}^3/(\text{m}^2\cdot\text{h})$ nên dễ xảy ra thiếu ướt đệm.
- **Loại phương án $f = 1{,}3$:** Dù giảm được chiều cao đệm xuống $9{,}79\ \text{m}$, hệ số hấp thu $A = 1{,}170$ vẫn thấp hơn vùng vận hành khuyến nghị ($A \approx 1{,}2\text{–}1{,}5$), ít dự phòng khi nhiệt độ tháp dao động.
- **Chọn phương án $f = 1{,}5$:** Hệ số hấp thu đạt $A = 1{,}350$ nằm trong vùng ổn định, giảm chiều cao tính toán xuống còn $7{,}47\ \text{m}$ và nâng tải tưới đỉnh lên $1{,}32\ \text{m}^3/(\text{m}^2\cdot\text{h})$, cải thiện khả năng phân bố màng lỏng trên bề mặt đệm.

Với $f = 1{,}5$, sử dụng khối lượng riêng của nước ở $30\ ^\circ\text{C}$ là $\rho_{\text{H}_2\text{O}} = 995{,}7\ \text{kg/m}^3$ và dung dịch MeOH khoảng $10\ \%\text{ kl}$ ở $30\ ^\circ\text{C}$ là $\rho_{L,1} \approx 980{,}0\ \text{kg/m}^3$ [1, Bảng 2-57, tr. 2-107], ta tính được các thông số pha lỏng:

$$
L_{tr} = 1{,}5 \times L_{tr,\min} = 1{,}5 \times 202{,}52 = 303{,}77\ \text{kmol/h} = 5.472{,}5\ \text{kg/h}
$$

$$
Q_{L,2} = \frac{5.472{,}5}{995{,}7} = 5{,}50\ \text{m}^3/\text{h}
$$

$$
\frac{L_{tr}}{G_{tr}} = \frac{303{,}77}{782{,}99} = 0{,}3880
$$

Nồng độ MeOH trong dung dịch ra khỏi đáy tháp:

$$
X_1 = X_2 + \frac{G_{tr}}{L_{tr}}(Y_1 - Y_2) = 0 + \frac{19{,}293}{303{,}77} = 0{,}06351\ \frac{\text{kmol MeOH}}{\text{kmol nước}}
$$

$$
x_1 = \frac{X_1}{1 + X_1} = \frac{0{,}06351}{1 + 0{,}06351} = 0{,}05972 \quad (5{,}97\ \%\text{ mol})
$$

Tổng lưu lượng dung dịch rời đáy tháp là $L_1 = 5.472{,}5 + 618{,}15 = 6.090{,}6\ \text{kg/h}$ ($Q_{L,1} = 6{,}21\ \text{m}^3/\text{h}$), tương ứng nồng độ $10{,}15\ \%$ khối lượng MeOH. Toàn bộ cân bằng vật chất của tháp được tóm tắt trong Bảng 3.

**Bảng 3.** *Tổng hợp cân bằng vật chất toàn tháp hấp thu T-101.*

| Dòng | Suất lượng mol (kmol/h) | Suất lượng khối lượng (kg/h) | Nồng độ MeOH | Lượng MeOH (kmol/h) |
|---|---|---|---|---|
| Khí vào đáy ($G_1$) | $803{,}07$ | $23.350{,}0$ | $y_1 = 2{,}50\ \%\text{ mol}$ | $20{,}077$ |
| Khí ra đỉnh ($G_2$) | $783{,}78$ | $22.731{,}9$ | $y_2 = 0{,}10\ \%\text{ mol}$ | $0{,}784$ |
| Nước cấp đỉnh ($L_{tr}$) | $303{,}77$ | $5.472{,}5$ | $x_2 = 0$ | $0$ |
| Dung dịch đáy ($L_1$) | $323{,}07$ | $6.090{,}6$ | $x_1 = 5{,}97\ \%\text{ mol}$ ($10{,}15\ \%\text{ kl}$) | $19{,}293$ |

Kiểm tra cân bằng cấu tử MeOH: lượng MeOH tách khỏi pha khí là $20{,}077 - 0{,}784 = 19{,}293\ \text{kmol/h}$, khớp hoàn toàn với lượng MeOH thu được trong dung dịch đáy.

### 3.4. Xây dựng đường cân bằng và đường làm việc (Yêu cầu 4)

Trong hệ tọa độ tỉ số mol $(X, Y)$, các đường đặc trưng của quá trình hấp thu được xác định như sau:

- **Đường cân bằng:** $Y^* = f(X)$ tính theo $m = 0{,}2874$ (Mục 3.1a). Do nồng độ làm việc khá loãng ($x \le 0{,}06$), đường cân bằng gần như tuyến tính.
- **Đường làm việc vận hành ($f = 1{,}5$):** Là đường thẳng đi qua điểm đỉnh tháp $(X_2;\ Y_2) = (0;\ 0{,}001001)$ và điểm đáy tháp $(X_1;\ Y_1) = (0{,}06351;\ 0{,}02564)$:

$$
Y = Y_2 + \frac{L_{tr}}{G_{tr}}(X - X_2) = 0{,}001001 + 0{,}3880\,X
$$

- **Đường làm việc tối thiểu:** Là đường thẳng đi qua $(0;\ 0{,}001001)$ và điểm cân bằng cực đại $(0{,}09527;\ 0{,}02564)$ với hệ số góc $(L_{tr}/G_{tr})_{\min} = 0{,}2586$.

Bảng 4 liệt kê 7 điểm tính toán dọc theo chiều cao tháp và Hình 1 biểu diễn tương quan giữa các đường trên đồ thị $Y\text{–}X$.

**Bảng 4.** *Giá trị đường cân bằng và đường làm việc tại $f = 1{,}5$.*

| $X$ | $x$ | $Y_{\text{lv}}$ | $y_{\text{lv}}$ | $Y^*$ | $y^* = m\,x$ | $\Delta Y = Y_{\text{lv}} - Y^*$ |
|---|---|---|---|---|---|---|
| $0{,}0000$ | $0{,}0000$ | $0{,}00100$ | $0{,}00100$ | $0{,}00000$ | $0{,}00000$ | $0{,}00100$ |
| $0{,}0106$ | $0{,}0105$ | $0{,}00511$ | $0{,}00508$ | $0{,}00302$ | $0{,}00301$ | $0{,}00209$ |
| $0{,}0212$ | $0{,}0207$ | $0{,}00921$ | $0{,}00913$ | $0{,}00599$ | $0{,}00596$ | $0{,}00322$ |
| $0{,}0318$ | $0{,}0308$ | $0{,}01332$ | $0{,}01315$ | $0{,}00893$ | $0{,}00885$ | $0{,}00440$ |
| $0{,}0423$ | $0{,}0406$ | $0{,}01743$ | $0{,}01713$ | $0{,}01181$ | $0{,}01168$ | $0{,}00561$ |
| $0{,}0529$ | $0{,}0503$ | $0{,}02153$ | $0{,}02108$ | $0{,}01466$ | $0{,}01445$ | $0{,}00688$ |
| $0{,}0635$ | $0{,}0597$ | $0{,}02564$ | $0{,}02500$ | $0{,}01746$ | $0{,}01716$ | $0{,}00818$ |

Quan sát đồ thị cho thấy đường làm việc nằm hoàn toàn phía trên đường cân bằng, khẳng định chiều truyền khối diễn ra từ pha khí sang pha lỏng. Động lực truyền khối ở đỉnh tháp ($\Delta Y_2 = 0{,}00100$) nhỏ hơn nhiều so với đáy tháp ($\Delta Y_1 = 0{,}00818$), do đó vùng đỉnh tháp đóng góp phần lớn chiều cao lớp đệm.

![](figures/hinh_3_can_bang_lam_viec.png)

**Hình 1.** *Đường cân bằng, đường làm việc ($f = 1{,}5$) và đường làm việc tối thiểu của hệ MeOH–nước ở $30\ ^\circ\text{C}$, $1{,}2\ \text{bar}$.*

### 3.5. Tính số đơn vị truyền khối và chiều cao lớp đệm (Yêu cầu 5)

Áp dụng phương pháp đơn vị truyền khối tổng quát theo pha khí, tích phân số dọc theo đường làm việc có kể đến hệ số hiệu chỉnh màng khí trơ $(1 - y)_{LM}^*$:

$$
(1 - y)_{LM}^* = \frac{(1 - y^*) - (1 - y)}{\ln\dfrac{1 - y^*}{1 - y}}
$$

$$
N_{OG} = \int_{y_2}^{y_1} \frac{(1 - y)_{LM}^*\,dy}{(1 - y)(y - y^*)} = 7{,}47
$$

Để kiểm chứng, sử dụng công thức gần đúng Colburn (áp dụng cho hệ loãng có đường cân bằng và đường làm việc thẳng) với $A = 1{,}350$ và hệ số nhả hấp $S = 1/A = 0{,}741$:

$$
N_{OG,\text{Colburn}} = \frac{\ln\left[(1 - S)\dfrac{y_1}{y_2} + S\right]}{1 - S} = \frac{\ln\left[(1 - 0{,}741) \times 25 + 0{,}741\right]}{1 - 0{,}741} = 7{,}63
$$

Hai kết quả chỉ sai lệch khoảng $2{,}1\%$. Báo cáo chọn giá trị tính bằng tích phân số là $N_{OG} = 7{,}47$. Với $H_{OG} = 1{,}0\ \text{m}$, chiều cao lớp đệm tính toán là:

$$
Z_{\text{tt}} = N_{OG} \cdot H_{OG} = 7{,}47 \times 1{,}0 = 7{,}47\ \text{m}
$$

Nhân thêm hệ số dự phòng an toàn $20\%$ (nhằm bù sai số phân phối lỏng, hiện tượng bám bẩn và độ bất định của hằng số Henry):

$$
Z_{\text{tk}} = 1{,}2 \times Z_{\text{tt}} = 1{,}2 \times 7{,}47 = 8{,}96\ \text{m}
$$

Làm tròn theo tiêu chuẩn chế tạo, chọn chiều cao lớp đệm thiết kế $Z_{\text{tk}} = 9{,}0\ \text{m}$, chia thành 2 lớp đệm bằng nhau (mỗi lớp cao $4{,}5\ \text{m}$). Việc chia 2 lớp cho phép bố trí khay thu và tái phân phối lỏng ở giữa tháp để hạn chế dòng chảy lệch thành, đồng thời thuận tiện lắp thêm thiết bị giải nhiệt trung gian khi cần thiết. Tỉ lệ $Z_{\text{tk}}/D = 9{,}0/2{,}3 = 3{,}91$ nằm trong phạm vi hợp lý đối với tháp hấp thu công nghiệp.

### 3.6. Tính đường kính tháp (Yêu cầu 6)

Đường kính tháp được tính tại tiết diện đáy tháp, nơi lưu lượng thể tích khí ẩm đạt giá trị lớn nhất ($P = 120\ \text{kPa}$, $T = 303{,}15\ \text{K}$):

$$
Q_{G,1} = V_0 \cdot \frac{T}{T_0} \cdot \frac{P_0}{P} = 18.000 \times \frac{303{,}15}{273{,}15} \times \frac{101{,}325}{120} = 16.868\ \text{m}^3/\text{h} = 4{,}686\ \text{m}^3/\text{s}
$$

Khối lượng mol trung bình và khối lượng riêng của hỗn hợp khí vào đáy tháp:

$$
M_{G,1} = y_1 M_{\text{MeOH}} + (1 - y_1) M_{tr} = 0{,}025 \times 32{,}04 + 0{,}975 \times 29{,}0 = 29{,}08\ \text{kg/kmol}
$$

$$
\rho_{G,1} = \frac{P\,M_{G,1}}{R\,T} = \frac{120 \times 29{,}08}{8{,}3145 \times 303{,}15} = 1{,}384\ \text{kg/m}^3
$$

Với vận tốc khí thiết kế $w_{\text{tk}} = 1{,}2\ \text{m/s}$, tiết diện và đường kính trong tính toán của tháp là:

$$
A_{\text{tt}} = \frac{Q_{G,1}}{w_{\text{tk}}} = \frac{4{,}686}{1{,}2} = 3{,}905\ \text{m}^2
$$

$$
D_{\text{tt}} = \sqrt{\frac{4\,A_{\text{tt}}}{\pi}} = \sqrt{\frac{4 \times 3{,}905}{\pi}} = 2{,}230\ \text{m}
$$

Quy chuẩn đường kính trong của tháp là $D = 2{,}3\ \text{m}$. Kiểm tra lại tiết diện thực tế, vận tốc khí thực tế và hệ số tải khí động học $F$ tại đáy tháp:

$$
A_{\text{thực}} = \frac{\pi\,D^2}{4} = \frac{\pi \times 2{,}3^2}{4} = 4{,}155\ \text{m}^2
$$

$$
w_{\text{thực}} = \frac{Q_{G,1}}{A_{\text{thực}}} = \frac{4{,}686}{4{,}155} = 1{,}128\ \text{m/s} \quad (< 1{,}2\ \text{m/s})
$$

$$
F = w_{\text{thực}}\sqrt{\rho_{G,1}} = 1{,}128 \times \sqrt{1{,}384} = 1{,}33\ \text{Pa}^{0{,}5}
$$

Tại đỉnh tháp ($Q_{G,2} = 4{,}573\ \text{m}^3/\text{s}$, $\rho_{G,2} = 1{,}381\ \text{kg/m}^3$), vận tốc khí ra đạt $w_2 = 1{,}101\ \text{m/s}$. Chiều cao tổng ước tính của vỏ tháp khoảng $H_{\text{tổng}} \approx 15{,}0\ \text{m}$, bao gồm:

- **Hai lớp đệm:** $9{,}0\ \text{m}$ ($2 \times 4{,}5\ \text{m}$).
- **Khoang đỉnh tháp:** $2{,}0\ \text{m}$ (bố trí bộ phân phối lỏng và bộ tách giọt).
- **Khoang giữa tháp:** $1{,}5\ \text{m}$ (lắp đặt khay thu và tái phân phối lỏng).
- **Khoang đáy tháp:** $2{,}5\ \text{m}$ (bộ phân phối khí vào và thể tích lưu lỏng đáy).

Cấu tạo tổng thể của tháp T-101 được minh họa trên Hình 2.

![](figures/hinh_2_cau_tao_thap.png)

**Hình 2.** *Sơ đồ mặt cắt cấu tạo tháp hấp thu đệm 2 lớp T-101 ($D = 2{,}3\ \text{m}$, $Z_{\text{tk}} = 9{,}0\ \text{m}$).*

### 3.7. Đánh giá hiệu quả thu hồi, hiệu ứng nhiệt và tái sinh dung môi (Yêu cầu 7)

#### a) Hiệu quả thu hồi MeOH và phát thải khí ra

- **Hiệu suất hấp thu:** Tính theo tỉ số mol đạt $\eta_Y = \dfrac{Y_1 - Y_2}{Y_1} \times 100\% = 96{,}10\%$ (tính theo phần mol đạt $96{,}00\%$).
- **Giá trị thu hồi nguyên liệu:** Lượng MeOH tách được đạt $618{,}15\ \text{kg/h}$ (khoảng $4.945\ \text{tấn/năm}$), đủ lớn để hoàn lưu về dây chuyền sản xuất formaldehyde nhằm giảm chi phí nguyên liệu.
- **Nồng độ phát thải khí ra:** Nồng độ $0{,}1\ \%\text{ mol}$ ($1.000\ \text{ppmv}$) tương ứng với nồng độ khối lượng theo lưu lượng khí ra chuẩn ($G_2 V_m = 17.568\ \text{Nm}^3/\text{h}$) là $1.429\ \text{mg/Nm}^3$ (tương đương $25{,}11\ \text{kg/h}$). Trước khi xả thải ra môi trường, cần đối chiếu giá trị này với quy chuẩn khí thải công nghiệp hiện hành; nếu vượt ngưỡng cho phép, cần bổ sung công đoạn xử lý bậc hai (hấp phụ bằng than hoạt tính hoặc oxy hóa nhiệt xúc tác) hoặc tăng tỉ số $L_{tr}/G_{tr}$.

#### b) Đánh giá ảnh hưởng của nhiệt hấp thu

Theo tài liệu [1, Bảng 2-120, tr. 2-218], ẩn nhiệt hóa hơi của MeOH ở $30\ ^\circ\text{C}$ là $37{,}20\ \text{kJ/mol}$. Cộng thêm nhiệt hòa trộn loãng của MeOH vào nước (khoảng $7{,}30\ \text{kJ/mol}$), nhiệt hấp thu mol tổng cộng đạt $q_{\text{mol}} \approx 44{,}50\ \text{kJ/mol}$.

Tổng nhiệt lượng tỏa ra trong quá trình hấp thu:

$$
Q_{\text{hấp thu}} = \frac{G_{\text{hấp thu}} \cdot q_{\text{mol}}}{3{,}6} = \frac{19{,}293 \times 44{,}50}{3{,}6} = 238{,}5\ \text{kW}
$$

Với nhiệt dung riêng đẳng áp của pha lỏng $C_{p,L} \approx 3{,}98\ \text{kJ/(kg}\cdot\text{K)}$ [1, Bảng 2-82, tr. 2-157] và nhiệt hấp thu riêng $q = q_{\text{mol}} \cdot 1000 / M_{\text{MeOH}}$, độ tăng nhiệt độ đoạn nhiệt nếu toàn bộ nhiệt do dòng dung môi hấp thụ là:

$$
\Delta t_{\text{lỏng}} = \frac{q\,M_{\text{MeOH}}}{C_{p,L}\,M_{\text{H}_2\text{O}}}(X_1 - X_2) = 39{,}4\ \text{K}
$$

Khi xét thêm khả năng hấp thụ nhiệt của dòng khí mang ($C_{p,G} \approx 29{,}5\ \text{kJ/(kmol}\cdot\text{K)}$), độ tăng nhiệt độ đoạn nhiệt trung bình giảm xuống còn khoảng $17{,}9\ \text{K}$. Do hằng số Henry tăng nhanh theo nhiệt độ (áp suất hơi bão hòa $P_s$ tăng gần gấp đôi mỗi khi nhiệt độ tăng thêm $15\ \text{K}$), quá trình thực tế không thể duy trì hoàn toàn đẳng nhiệt ở $30\ ^\circ\text{C}$. Vì vậy, ở giai đoạn thiết kế kỹ thuật, nên bố trí thêm thiết bị trao đổi nhiệt giải nhiệt trung gian E-101 để trích và làm mát dòng lỏng tại khay giữa hai lớp đệm, giữ nhiệt độ làm việc quanh $30\text{–}35\ ^\circ\text{C}$.

#### c) Phương án tái sinh dung môi

Dung dịch rời đáy tháp có lưu lượng $6.090{,}6\ \text{kg/h}$ với nồng độ $10{,}15\ \%\text{ kl}$ MeOH. So sánh ba phương án xử lý:

1. **Chưng cất liên tục ở áp suất khí quyển (khuyến nghị):** Hệ MeOH–nước không tạo điểm đẳng phí và có độ bay hơi tương đối lớn ($\alpha \approx 3{,}5\text{–}7$). Chưng cất cho phép thu hồi sản phẩm đỉnh MeOH đạt độ tinh khiết $\ge 99{,}5\ \%\text{ kl}$ ($618{,}1\ \text{kg/h}$) đưa về sản xuất; dòng nước đáy có hàm lượng MeOH rất thấp ($\le 0{,}02\text{–}0{,}06\ \%\text{ kl}$ tùy hiệu suất thu hồi thiết kế, đảm bảo $x_2 \ll y_2/m$) được làm mát và tuần hoàn về đỉnh tháp T-101.
2. **Nhả hấp bằng khí hoặc hơi nước:** Chỉ thu được hỗn hợp hơi MeOH loãng, vẫn phải trải qua công đoạn cô đặc tiếp theo nên kém hiệu quả về kinh tế.
3. **Thải bỏ hoặc xử lý sinh học:** Gây thất thoát gần $5.000\ \text{tấn/năm}$ MeOH và làm phát sinh tải lượng COD rất lớn cho hệ thống xử lý nước thải.

Sơ đồ quy trình công nghệ (PFD) khép kín gồm tháp hấp thu T-101, tháp chưng cất tái sinh T-102, thiết bị trao đổi nhiệt hồi nhiệt E-102 và thiết bị làm mát tuần hoàn E-105 được trình bày trên Hình 3. Ước tính sơ bộ tháp chưng cất T-102 (khoảng $12\text{–}15$ bậc lý thuyết, tỉ số hồi lưu $R \approx 1{,}2$) yêu cầu công suất nồi đun E-104 khoảng $0{,}48\ \text{MW}$ và thiết bị ngưng tụ E-103 khoảng $0{,}41\ \text{MW}$. Các thông số này sẽ được kiểm chứng chi tiết bằng mô phỏng quy trình (mô hình nhiệt động NRTL) ở bước thiết kế tiếp theo.

![](figures/hinh_1_pfd.png)

**Hình 3.** *Sơ đồ quy trình công nghệ (PFD) hệ thống hấp thu MeOH (T-101) và chưng cất tái sinh dung môi (T-102).*

### 3.8. Đánh giá và lựa chọn vật liệu đệm (Yêu cầu 8)

Tốc độ khối lượng pha khí và pha lỏng tính trên tiết diện thực tế của tháp lần lượt là $G' = 1{,}561\ \text{kg/(m}^2\cdot\text{s)}$ và $L' = 0{,}407\ \text{kg/(m}^2\cdot\text{s)}$. Thông số dòng chảy $F_{LG}$:

$$
F_{LG} = \frac{L'}{G'}\sqrt{\frac{\rho_{G,1}}{\rho_{L,1} - \rho_{G,1}}} = \frac{0{,}407}{1{,}561}\sqrt{\frac{1{,}384}{980{,}0 - 1{,}384}} = 0{,}00981
$$

Tải tưới thể tích đạt $1{,}32\ \text{m}^3/(\text{m}^2\cdot\text{h})$ ở đỉnh tháp và $1{,}50\ \text{m}^3/(\text{m}^2\cdot\text{h})$ ở đáy tháp. Đây là chế độ tải tưới tương đối thấp so với đường kính tháp $D = 2{,}3\ \text{m}$. Bảng 5 so sánh ba loại vật liệu đệm phổ biến dựa trên dữ liệu của tài liệu [1, Bảng 14-13 và 14-14, tr. 14-58–14-60].

**Bảng 5.** *So sánh đặc tính kỹ thuật của ba loại vật liệu đệm [1, tr. 14-58–14-60].*

| Tiêu chí | Vòng Raschig sứ 50 mm | Pall Ring kim loại 50 mm | Đệm cấu trúc Mellapak 250Y (SS316L) |
|---|---|---|---|
| Dạng hình học và kích thước | Ống trụ rỗng $d_p = 50\ \text{mm}$ | Vòng trụ có cửa sổ, $d_p = 50\ \text{mm}$ | Tấm dập nếp góc $45^\circ$, lỗ $4\ \text{mm}$ |
| Diện tích bề mặt riêng $a$ ($\text{m}^2/\text{m}^3$) | $92$ | $105$ | $250$ |
| Độ rỗng $\varepsilon$ ($\%$) | $74$ | $96$ | $98$ |
| Hệ số đệm $F_p$ ($\text{m}^{-1}\ /\ \text{ft}^{-1}$) | $213\ /\ 64{,}9$ | $89\ /\ 27{,}1$ | $66\ /\ 20{,}1$ |
| Khối lượng riêng đổ đống ($\text{kg/m}^3$) | $660$ | $198$ | Nhẹ (tấm mỏng $0{,}1\text{–}0{,}2\ \text{mm}$) |
| Tỉ lệ $D/d_p$ | $46 \ge 10$ (đạt) | $46 \ge 10$ (đạt) | Lắp theo mô-đun |
| Khả năng làm ướt (hệ nước) | Kém (dễ chảy kênh) | Không đạt MWR ($\approx 6\text{–}8$) | Đạt ($\ge 1{,}0\ \text{m}^3/(\text{m}^2\cdot\text{h})$) |
| Tổn thất áp suất và chi phí | $\Delta P$ cao nhất, rẻ nhất | $\Delta P$ thấp, trung bình | $\Delta P$ thấp nhất, chi phí cao hơn |

Kiểm tra điều kiện tốc độ tưới tối thiểu (MWR) theo tài liệu [1, Bảng 14-15 và phương trình (14-167), tr. 14-76]:

- **Đối với đệm ngẫu nhiên:** Khi hiệu chỉnh cho nước có sức căng bề mặt lớn ($\sigma \approx 70\ \text{mN/m}$, nhân hệ số $2$) và hiệu chỉnh diện tích bề mặt riêng theo thừa số $(200/a)^{0{,}5}$, Pall Ring thép không gỉ yêu cầu MWR khoảng $6\text{–}8\ \text{m}^3/(\text{m}^2\cdot\text{h})$, cao gấp $4\text{–}6$ lần tải tưới thực tế ($1{,}32\text{–}1{,}50\ \text{m}^3/(\text{m}^2\cdot\text{h})$). Do đó, cả vòng Raschig và Pall Ring $50\ \text{mm}$ đều không đảm bảo độ ướt, dễ gây chảy kênh và làm tăng mạnh $H_{OG}$ thực tế.
- **Đối với đệm cấu trúc kim loại:** Bề mặt tấm gấp nếp có vân tạo nhám và lỗ $4\ \text{mm}$ giúp trải đều màng lỏng nhờ lực mao dẫn. Ngưỡng MWR khuyến nghị cho hệ nước là $1{,}0\ \text{m}^3/(\text{m}^2\cdot\text{h})$ [1, tr. 14-76]. Cả tải tưới tại đỉnh ($1{,}32$) và đáy ($1{,}50$) đều vượt ngưỡng này.

**Kết luận lựa chọn:** Chọn đệm cấu trúc kim loại Sulzer Mellapak 250Y chế tạo bằng thép không gỉ SS316L ($a = 250\ \text{m}^2/\text{m}^3$, $\varepsilon = 98\%$, $F_p = 66\ \text{m}^{-1}$). Vật liệu SS316L đồng thời đảm bảo khả năng chống ăn mòn trong trường hợp khí thải công đoạn formaldehyde có lẫn vết axit formic.

### 3.9. Thiết kế bộ phân phối lỏng và bộ tách giọt (Yêu cầu 9)

#### a) Bộ phân phối lỏng đỉnh tháp và khay tái phân phối

Theo tài liệu [1, tr. 14-71] và Strigle [3], tháp đệm cấu trúc vận hành ở tải lỏng thấp nên sử dụng bộ phân phối trọng lực dạng máng có lỗ (orifice trough distributor) để hạn chế rò rỉ. Các thông số khuyến nghị gồm: mật độ điểm tưới $60\text{–}100\ \text{điểm/m}^2$, hệ số lưu lượng lỗ $K_D = 0{,}707$ và chiều cao cột áp lỏng trong máng $h = 100\text{–}150\ \text{mm}$.

Thiết kế theo lưu lượng lỏng đỉnh tháp $Q_{L,2} = 5{,}50\ \text{m}^3/\text{h} = 1{,}527 \times 10^{-3}\ \text{m}^3/\text{s}$:

- **Cấu hình máng và số lỗ:** Bố trí 1 hộp phân phối chính cấp cho 9 máng nhánh, mỗi máng khoan $32$ lỗ, tổng cộng $n_D = 288\ \text{lỗ}$. Mật độ điểm tưới đạt $288 / 4{,}155 = 69{,}3\ \text{điểm/m}^2$ (nằm trong khoảng $60\text{–}100\ \text{điểm/m}^2$).
- **Đường kính lỗ:** Chọn $d_0 = 2{,}5\ \text{mm}$, tương ứng tiết diện một lỗ $A_0 = 4{,}909 \times 10^{-6}\ \text{m}^2$ và lưu lượng qua mỗi lỗ $q_0 = 5{,}30 \times 10^{-6}\ \text{m}^3/\text{s}$.

Vận tốc lỏng chảy qua lỗ và chiều cao cột áp lỏng tĩnh trong máng:

$$
v_0 = \frac{q_0}{K_D\,A_0} = \frac{5{,}30 \times 10^{-6}}{0{,}707 \times 4{,}909 \times 10^{-6}} = 1{,}527\ \text{m/s}
$$

$$
h = \frac{v_0^2}{2g} = \frac{1{,}527^2}{2 \times 9{,}81} = 0{,}1189\ \text{m} = 118{,}9\ \text{mm}
$$

Kiểm tra các yêu cầu vận hành và lắp đặt:

- **Chế độ giảm tải ($60\%$):** Cột áp lỏng trong máng đạt $h_{60\%} = 0{,}6^2 \times 118{,}9 = 42{,}8\ \text{mm}$ (lớn hơn ngưỡng tối thiểu $25\ \text{mm}$, vẫn đảm bảo phân phối đều).
- **Chống tắc nghẽn và độ phẳng:** Cần lắp lưới lọc kích thước lỗ $\le 1\ \text{mm}$ trên đường ống cấp nước; sai số độ phẳng lắp đặt máng $\le \pm 3\ \text{mm}$; diện tích khe hở tự do cho khí đi lên giữa các máng $\ge 50\text{–}60\%$ tiết diện tháp.
- **Khay thu và tái phân phối giữa tháp:** Sử dụng cùng cấu hình $288$ lỗ $\varnothing\,2{,}5\ \text{mm}$. Ở lưu lượng đáy $Q_{L,1} = 6{,}21\ \text{m}^3/\text{h}$, cột áp lỏng đạt $152{,}1\ \text{mm}$, nằm gọn trong chiều cao thành máng $200\ \text{mm}$.

#### b) Bộ tách giọt đỉnh tháp (Demister)

Chọn bộ tách giọt dạng lưới đan dây thép không gỉ SS316L dày $150\ \text{mm}$, tỉ trọng $144\ \text{kg/m}^3$, lắp đặt nằm ngang trên đỉnh tháp và cách bộ phân phối lỏng tối thiểu $0{,}5\ \text{m}$. Áp dụng phương trình Souders–Brown [1, phương trình (14-223), tr. 14-111] với hằng số $K = 0{,}1067\ \text{m/s}$:

$$
v_{\max} = K\sqrt{\frac{\rho_{L,2} - \rho_{G,2}}{\rho_{G,2}}} = 0{,}1067\sqrt{\frac{995{,}7 - 1{,}381}{1{,}381}} = 2{,}86\ \text{m/s}
$$

Vận tốc thiết kế cho phép là $0{,}75\,v_{\max} = 2{,}15\ \text{m/s}$. Thực tế, vận tốc khí ra qua toàn bộ tiết diện lưới là $w_2 = 1{,}10\ \text{m/s}$, bằng $38{,}4\%\,v_{\max}$. Giá trị này nằm trong vùng làm việc hiệu quả ($30\text{–}75\%\,v_{\max}$), cho tổn thất áp suất qua lưới khoảng $0{,}10\ \text{kPa}$ và hiệu suất tách giọt $\ge 99\%$ đối với các giọt lỏng có đường kính $\ge 5\text{–}10\ \mu\text{m}$.

### 3.10. Kiểm tra tổn thất áp suất và nguy cơ ngập lụt (Yêu cầu 10)

Sử dụng đồ thị tương quan tổn thất áp suất tổng quát (GPDC) của Eckert/Strigle cho đệm ngẫu nhiên [1, Hình 14-55, tr. 14-57] và Kister–Gill cho đệm cấu trúc [1, Hình 14-56, tr. 14-57; 2] với $F_{LG} = 0{,}00981$ và độ nhớt động học pha lỏng $\nu_L = 0{,}92\ \text{cSt}$ ($\nu_L^{0{,}05} = 0{,}996$).

Thông số khả năng $C_s$, tung độ đồ thị $CP$ và tổn thất áp suất tại điểm ngập lụt $\Delta P_{\text{ngập}}$:

$$
C_s = w_{\text{thực}}\sqrt{\frac{\rho_{G,1}}{\rho_{L,1} - \rho_{G,1}}} = 1{,}128\sqrt{\frac{1{,}384}{980{,}0 - 1{,}384}} = 0{,}0424\ \text{m/s} = 0{,}1392\ \text{ft/s}
$$

$$
CP = C_s\,F_p^{0{,}5}\,\nu_L^{0{,}05} \quad (\text{với } F_p \text{ tính bằng ft}^{-1})
$$

$$
\Delta P_{\text{ngập}} = 0{,}115\,F_p^{0{,}7} \quad (\text{in. H}_2\text{O/ft})
$$

Kết quả kiểm tra cho cả ba loại đệm với chiều cao $Z_{\text{tk}} = 9{,}0\ \text{m}$ được tổng hợp trong Bảng 6.

**Bảng 6.** *Kết quả kiểm tra ngập lụt và tổn thất áp suất theo GPDC ($Z_{\text{tk}} = 9{,}0\ \text{m}$).*

| Loại đệm | $F_p$ ($\text{ft}^{-1}$) | $CP$ | $\Delta P_{\text{ngập}}$ ($\text{in. H}_2\text{O/ft}$) | $CP_{\text{ngập}}$ | % ngập | $w_{\text{ngập}}$ (m/s) | $\Delta P$ (Pa/m) | $\Delta P_{\text{đệm}}$ (kPa) |
|---|---|---|---|---|---|---|---|---|
| Raschig sứ 50 mm | $64{,}9$ | $1{,}116$ | $2{,}13$ | $2{,}15$ | $51{,}9\%$ | $2{,}17$ | $197$ | $1{,}78$ |
| Pall Ring kim loại 50 mm | $27{,}1$ | $0{,}722$ | $1{,}16$ | $2{,}01$ | $35{,}9\%$ | $3{,}14$ | $70$ | $0{,}63$ |
| Mellapak 250Y (chọn) | $20{,}1$ | $0{,}621$ | $0{,}94$ | $1{,}91$ | $32{,}5\%$ | $3{,}47$ | $49$ | $0{,}44$ |

Tổng tổn thất áp suất toàn tháp khi sử dụng đệm cấu trúc Mellapak 250Y:

$$
\Delta P_{\text{tổng}} = \Delta P_{\text{đệm}} + \Delta P_{\text{phân phối + lưới đỡ}} + \Delta P_{\text{tách giọt}} + \Delta P_{\text{cửa khí}} = 0{,}44 + 0{,}15 + 0{,}10 + 0{,}15 = 0{,}84\ \text{kPa}
$$

Nhận xét về chế độ thủy lực:

- **An toàn ngập lụt:** Tháp vận hành ở mức $32{,}5\%$ giới hạn ngập ($w_{\text{thực}} = 1{,}13\ \text{m/s}$ nhỏ hơn rất nhiều so với $w_{\text{ngập}} = 3{,}47\ \text{m/s}$), hoàn toàn không xảy ra ngập lụt.
- **Trở lực thấp:** Tổng tổn thất áp suất chỉ khoảng $0{,}84\ \text{kPa}$ (tương đương $0{,}7\%$ áp suất làm việc $120\ \text{kPa}$), giúp giảm công suất tiêu thụ của quạt thổi khí.
- **Hướng tối ưu đường kính:** Do tuân theo vận tốc khí thiết kế $1{,}2\ \text{m/s}$ của đề bài, đường kính $D = 2{,}3\ \text{m}$ khá dư về mặt khí động học. Ở bước tối ưu hóa chi phí, có thể xem xét thu nhỏ $D$ xuống $1{,}8\text{–}2{,}0\ \text{m}$ để tăng vận tốc khí lên khoảng $1{,}5\text{–}1{,}8\ \text{m/s}$ (khoảng $50\%$ ngập) đồng thời nâng mật độ tưới lỏng, giúp làm ướt đệm tốt hơn mà chỉ làm tăng nhẹ $\Delta P$.

## IV. TỔNG KẾT VÀ KIẾN NGHỊ

### 4.1. Tổng hợp thông số thiết kế

Các thông số thiết kế chính của tháp hấp thu MeOH T-101 được tổng hợp trong Bảng 7.

**Bảng 7.** *Tổng hợp thông số thiết kế tháp hấp thu MeOH T-101.*

| Hạng mục | Thông số thiết kế |
|---|---|
| Lượng MeOH hấp thu ($G_{\text{hấp thu}}$) | $19{,}29\ \text{kmol/h}$ ($618{,}15\ \text{kg/h}$) |
| Lưu lượng nước tối thiểu ($L_{tr,\min}$) | $202{,}52\ \text{kmol/h}$ ($3.648{,}3\ \text{kg/h}$) |
| Hệ số dư và nước vận hành ($f$, $L_{tr}$) | $f = 1{,}5$; $L_{tr} = 303{,}77\ \text{kmol/h}$ ($5.472{,}5\ \text{kg/h}$; $5{,}50\ \text{m}^3/\text{h}$) |
| Dung dịch đáy tháp ($L_1$) | $6.090{,}6\ \text{kg/h}$ ($6{,}21\ \text{m}^3/\text{h}$); $x_1 = 5{,}97\ \%\text{ mol}$ ($10{,}15\ \%\text{ kl}$) |
| Hiệu suất hấp thu ($\eta_Y$) | $96{,}10\%$ (khí ra $1.429\ \text{mg/Nm}^3$) |
| Cân bằng pha ở $30\ ^\circ\text{C}$, $1{,}2\ \text{bar}$ | $H = 34{,}49\ \text{kPa}$ ($\gamma_\infty = 1{,}575$); $m = 0{,}2874$ |
| Số đơn vị truyền khối và chiều cao đệm | $N_{OG} = 7{,}47$; $H_{OG} = 1{,}0\ \text{m}$; $Z_{\text{tk}} = 9{,}0\ \text{m}$ ($2 \times 4{,}5\ \text{m}$) |
| Đường kính và chiều cao tổng vỏ tháp | $D = 2{,}3\ \text{m}$ ($w_1 = 1{,}13\ \text{m/s}$); $H_{\text{tổng}} \approx 15{,}0\ \text{m}$ |
| Vật liệu đệm lựa chọn | Đệm cấu trúc Sulzer Mellapak 250Y, SS316L ($a = 250\ \text{m}^2/\text{m}^3$, $\varepsilon = 98\%$) |
| Bộ phân phối lỏng | Máng lỗ SS316L: $288$ lỗ $\varnothing\,2{,}5\ \text{mm}$ ($69{,}3\ \text{điểm/m}^2$), $h = 118{,}9\ \text{mm}$ |
| Bộ tách giọt đỉnh | Lưới đan SS316L dày $150\ \text{mm}$, $w_2/v_{\max} = 38{,}4\%$ |
| Tổn thất áp suất và chế độ ngập | $\Delta P_{\text{tổng}} \approx 0{,}84\ \text{kPa}$; $32{,}5\%$ giới hạn ngập |
| Tái sinh dung môi | Chưng cất T-102 (thu MeOH $\ge 99{,}5\ \%\text{ kl}$, nồi đun $\approx 0{,}48\ \text{MW}$) |

### 4.2. Kiến nghị cho bước thiết kế chi tiết

- **Giải nhiệt trung gian:** Bổ sung thiết bị trao đổi nhiệt E-101 giữa hai lớp đệm để duy trì nhiệt độ pha lỏng ổn định trong khoảng $30\text{–}35\ ^\circ\text{C}$, tránh suy giảm động lực truyền khối do nhiệt hấp thu tỏa ra.
- **Kiểm tra quy chuẩn phát thải:** Đối chiếu nồng độ MeOH trong khí ra ($1.429\ \text{mg/Nm}^3$) với quy chuẩn khí thải công nghiệp hiện hành và lắp đặt bổ sung thiết bị xử lý sau tháp nếu cần thiết.
- **Kiểm soát chất lượng nước tuần hoàn:** Giữ hàm lượng MeOH dư trong dòng nước đáy tháp T-102 ở mức $\le 0{,}02\text{–}0{,}06\ \%\text{ kl}$ để đảm bảo hiệu suất hấp thu tại đỉnh tháp T-101.
- **Mô phỏng nhiệt động chi tiết:** Sử dụng phần mềm mô phỏng quy trình (Aspen Plus hoặc Aspen HYSYS) với mô hình nhiệt động NRTL để hiệu chỉnh lại cân bằng pha không đẳng nhiệt và tối ưu hóa nhiệt tải cho tháp chưng cất T-102.

## TÀI LIỆU THAM KHẢO

[1] Green, D. W., & Southard, M. Z. (Eds.). (2019). *Perry's Chemical Engineers' Handbook* (9th ed.). New York: McGraw-Hill Education.

[2] Kister, H. Z. (1992). *Distillation Design*. New York: McGraw-Hill.

[3] Strigle, R. F. (1994). *Packed Tower Design and Applications* (2nd ed.). Houston: Gulf Publishing Company.

## PHỤ LỤC A. DANH MỤC KÝ HIỆU VÀ CHỮ VIẾT TẮT

**Bảng A.1.** *Danh mục các ký hiệu sử dụng trong báo cáo.*

| Ký hiệu | Ý nghĩa | Đơn vị | Mục / Nguồn |
|---|---|---|---|
| $A$ | Hệ số hấp thu ($A = L_{tr}/(m\,G_{tr})$) | — | 3.3, 3.5 |
| $A_{\text{tt}},\ A_{\text{thực}},\ A_0$ | Tiết diện tính toán, thực tế của tháp và tiết diện 1 lỗ phân phối | $\text{m}^2$ | 3.6, 3.9 |
| $a$ | Diện tích bề mặt riêng của vật liệu đệm | $\text{m}^2/\text{m}^3$ | 3.8 [1] |
| $C_{p,L},\ C_{p,G}$ | Nhiệt dung riêng đẳng áp pha lỏng và pha khí | $\text{kJ/(kg}\cdot\text{K)}$, $\text{kJ/(kmol}\cdot\text{K)}$ | 3.7 [1] |
| $C_s,\ CP$ | Thông số khả năng và tung độ đồ thị GPDC | $\text{m/s}$ (hoặc $\text{ft/s}$), — | 3.10 [1] |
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
| $H_{OG}$ | Chiều cao một đơn vị truyền khối tổng quát theo pha khí | $\text{m}$ | 2.1, 3.5 |
| $H_{\text{tổng}},\ h$ | Chiều cao tổng của tháp; cột áp lỏng trong máng phân phối | $\text{m}$, $\text{mm}$ | 3.6, 3.9 |
| $K,\ K_D$ | Hằng số Souders–Brown; hệ số lưu lượng lỗ phân phối | $\text{m/s}$, — | 3.9 [1] |
| $L_{tr},\ L_{tr,\min},\ L_1$ | Suất lượng dung môi vận hành, tối thiểu và dung dịch đáy | $\text{kmol/h}$, $\text{kg/h}$ | 3.2, 3.3 |
| $M_i$ | Khối lượng mol của cấu tử hoặc dòng $i$ | $\text{kg/kmol}$ | 3.1, 3.6 |
| $m$ | Hệ số phân bố cân bằng pha ($m = H/P$) | — | 3.1 |
| $N_{OG}$ | Số đơn vị truyền khối tổng quát theo pha khí | — | 3.5 |
| $n_D$ | Tổng số lỗ (điểm tưới) của bộ phân phối lỏng | lỗ | 3.9 |
| $P,\ P_s$ | Áp suất làm việc của tháp; áp suất hơi bão hòa MeOH | $\text{kPa}$ (hoặc $\text{bar}$) | 2.1, 3.1 |
| $Q_G,\ Q_L,\ Q_{\text{hấp thu}}$ | Lưu lượng thể tích pha khí, pha lỏng; nhiệt lượng hấp thu | $\text{m}^3/\text{h}$ ($\text{m}^3/\text{s}$), $\text{kW}$ | 3.6, 3.7 |
| $q,\ R$ | Nhiệt hấp thu riêng; tỉ số hồi lưu tháp chưng cất | $\text{kJ/kg}$, — | 3.7 |
| $S$ | Hệ số nhả hấp ($S = 1/A = m\,G_{tr}/L_{tr}$) | — | 3.5 |
| $T,\ t$ | Nhiệt độ tuyệt đối và nhiệt độ bách phân | $\text{K}$, $^\circ\text{C}$ | 2.1, 3.7 |
| $V_0,\ V_m$ | Lưu lượng khí ở điều kiện chuẩn; thể tích mol chuẩn | $\text{Nm}^3/\text{h}$, $\text{Nm}^3/\text{kmol}$ | 2.1, 3.1 |
| $v_0,\ v_{\max}$ | Vận tốc lỏng qua lỗ phân phối; vận tốc tối đa qua lưới tách giọt | $\text{m/s}$ | 3.9 [1] |
| $w_{\text{tk}},\ w_{\text{thực}},\ w_{\text{ngập}}$ | Vận tốc khí thiết kế, thực tế và vận tốc ngập lụt | $\text{m/s}$ | 3.6, 3.10 |
| $x,\ X;\ y,\ Y$ | Phần mol và tỉ số mol MeOH trong pha lỏng và pha khí | — | 3.1–3.4 |
| $y^*,\ Y^*,\ X_{1,\max}$ | Nồng độ cân bằng và tỉ số mol lỏng cực đại ở đáy tháp | — | 3.1, 3.2 |
| $Z_{\text{tt}},\ Z_{\text{tk}}$ | Chiều cao lớp đệm tính toán và thiết kế | $\text{m}$ | 3.5 |
| $\gamma_\infty,\ \varepsilon,\ \eta_Y$ | Hệ số hoạt độ vô cùng loãng; độ rỗng đệm; hiệu suất hấp thu | —, $\%$, $\%$ | 3.1, 3.7, 3.8 |
| $\Delta P,\ \Delta Y,\ \nu_L,\ \rho$ | Tổn thất áp suất; động lực truyền khối; độ nhớt động học; khối lượng riêng | $\text{kPa}$ ($\text{Pa/m}$), —, $\text{cSt}$, $\text{kg/m}^3$ | 3.4, 3.6, 3.10 |

**Bảng A.2.** *Danh mục chữ viết tắt.*

| Viết tắt | Ý nghĩa đầy đủ |
|---|---|
| COD | Chemical Oxygen Demand (Nhu cầu oxy hóa học) |
| GPDC | Generalized Pressure Drop Correlation (Đồ thị tương quan tổn thất áp suất tổng quát) |
| HTU / NTU | Height / Number of Transfer Units (Chiều cao / Số đơn vị truyền khối) |
| kl | Khối lượng |
| MeOH | Methanol ($\text{CH}_3\text{OH}$) |
| MWR | Minimum Wetting Rate (Tốc độ tưới tối thiểu để làm ướt đệm) |
| PFD | Process Flow Diagram (Lưu đồ quy trình công nghệ) |
| SS316L | Thép không gỉ Austenitic 316L (chống ăn mòn axit hữu cơ) |
| TĐN | Thiết bị trao đổi nhiệt |
| VOC | Volatile Organic Compounds (Hợp chất hữu cơ dễ bay hơi) |

## PHỤ LỤC B. TÓM TẮT CÁC CÔNG THỨC CHÍNH

$$
G_1 = \frac{V_0}{V_m}, \qquad G_{tr} = G_1(1 - y_1)
$$

$$
Y = \frac{y}{1 - y}, \qquad X = \frac{x}{1 - x}
$$

$$
m = \frac{H}{P} = \frac{\gamma_\infty P_s}{P}, \qquad Y^* = \frac{m\,\dfrac{X}{1 + X}}{1 - m\,\dfrac{X}{1 + X}}
$$

$$
G_{\text{hấp thu}} = G_{tr}(Y_1 - Y_2), \qquad L_{tr,\min} = \frac{G_{tr}(Y_1 - Y_2)}{X_{1,\max} - X_2}, \qquad L_{tr} = f \cdot L_{tr,\min}
$$

$$
Y = Y_2 + \frac{L_{tr}}{G_{tr}}(X - X_2)
$$

$$
N_{OG} = \int_{y_2}^{y_1} \frac{(1 - y)_{LM}^*\,dy}{(1 - y)(y - y^*)}, \qquad N_{OG,\text{Colburn}} = \frac{\ln\left[(1 - S)\dfrac{y_1}{y_2} + S\right]}{1 - S}
$$

$$
Z_{\text{tt}} = H_{OG} \cdot N_{OG}, \qquad D_{\text{tt}} = \sqrt{\frac{4\,Q_{G,1}}{\pi\,w_{\text{tk}}}}
$$

$$
v_0 = \frac{q_0}{K_D\,A_0}, \qquad h = \frac{v_0^2}{2g}, \qquad v_{\max} = K\sqrt{\frac{\rho_{L,2} - \rho_{G,2}}{\rho_{G,2}}}
$$

$$
F_{LG} = \frac{L'}{G'}\sqrt{\frac{\rho_{G,1}}{\rho_{L,1} - \rho_{G,1}}}, \qquad CP = C_s\,F_p^{0{,}5}\,\nu_L^{0{,}05}, \qquad \Delta P_{\text{ngập}} = 0{,}115\,F_p^{0{,}7}
$$
