# Nhật ký hiệu năng

Việc định kỳ mỗi Chủ nhật (9:47 giờ Việt Nam) đọc tệp này trước khi làm, đo lại, rồi thêm một mục mới ở cuối.
Cách đo chuẩn (từ 12/10/2026): `python3 tools/perf/serve.py 8770 &` (máy chủ cục bộ có nén gzip như GitHub Pages) rồi
`NODE_PATH=$(npm root -g) node tools/perf/measure.js http://localhost:8770/ 5` (lấy trung vị 5 lần). Playwright + CDP, tắt bộ nhớ đệm.
Không tính Google Fonts và Google Analytics (môi trường chạy không vào được hai dịch vụ này).
- Điện thoại: 390×844, DPR 3, CPU chậm 4 lần, mạng 1,6 Mbps / độ trễ 150 ms.
- Máy tính: 1440×900, không giới hạn.
- Chỉ số: LCP, CLS, TBT (tổng phần long task vượt 50 ms, đo tới 3 giây sau khi bảng có thẻ), thời gian tới khi bảng có thẻ tướng,
  thời gian mở bảng chi tiết tướng đầu tiên, dung lượng tải và số yêu cầu lần đầu.

## 2026-10-12 — số đo gốc đầu tiên (máy chủ không nén, 1 lần đo, chỉ để tham khảo)
| Thiết bị | LCP | CLS | TBT | Bảng có thẻ | Mở bảng chi tiết | Tải lần đầu | Yêu cầu |
|---|---|---|---|---|---|---|---|
| Điện thoại (giả lập chậm) | 856 ms | 0,002 | 919 ms | 3141 ms | 801 ms | 347 kB | 29 |
| Máy tính | 100 ms | 0,009 | 87 ms | 514 ms | 201 ms | 347 kB | 29 |

Kích thước thư mục: p/ 800 KB, s/ 3,5 MB (ảnh bìa, tải dần), b/ 380 KB, assets/ 136 KB.
Ý tưởng để lần sau: TBT trên điện thoại khá cao (919 ms), xem phần nào chạy lâu lúc mở trang (vẽ thiên hà WebGL, dựng bảng, fixTextZoom);
mở bảng chi tiết trên điện thoại mất ~0,8 giây.

## 2026-10-12 — lần tối ưu đầu tiên (làm tay cùng chủ web, đo bằng tools/perf, trung vị 3–5 lần)
| Điện thoại (giả lập chậm) | Trước | Sau |
|---|---|---|
| Bảng tier có thẻ tướng | 1879 ms | 1146 ms |
| Tải tới lúc bảng hiện | 150 kB / 17 yêu cầu | 55 kB / 5 yêu cầu |
| TBT | 352 ms | 256 ms |
| LCP / CLS | 500 ms / 0 | 484 ms / 0 |
Máy tính không đổi đáng kể (bảng hiện ~0,5 giây, LCP ~0,1 giây).
- assets/builds.js (dữ liệu build) chuyển xuống sau app.js và tải async: bảng tier không phải chờ nó.
  Mở bảng chi tiết trước khi build tải xong thì hiện "Đang tải build…" rồi tự hiện build (`waitBuilds` trong app.js).
- Ảnh nền sân khấu (kể cả slide đầu) và ảnh tướng hạng 2–3 không tải lúc mở trang nữa; tải khi người xem bắt đầu cuộn,
  khi sân khấu cách màn hình 150px, hoặc 2,5 giây sau khi trang tải xong.
- Thêm tools/perf/serve.py và tools/perf/measure.js để các tuần sau đo cùng một cách.
Ý tưởng để lần sau: TBT trên điện thoại phần lớn là vẽ thiên hà WebGL (trong môi trường đo không có GPU nên bị phóng đại);
mở bảng chi tiết ~0,5–0,7 giây trên điện thoại chậm (dựng HTML + ảnh bìa 960px), xem có giảm được không.

## 2026-10-12 — sau khi thêm hộp thông tin trang bị
- builds.js lớn thêm (thêm giá, chỉ số, nội tại từng món: 46 → 67 kB chưa nén). Nạp async ngay từ HTML làm bảng tier chậm lại ~350 ms
  trên điện thoại chậm (1333 → 1684 ms), nên đổi sang để app.js tự tải builds.js 1,2 giây sau khi trang tải xong (hoặc khi mở bảng chi tiết).
- Điện thoại (giả lập chậm, trung vị 5 lần): bảng có thẻ 1260 ms, tải tới lúc bảng hiện 50 kB / 4 yêu cầu, TBT 342 ms, LCP 504 ms.
- Máy tính: bảng có thẻ 551 ms, LCP 108 ms.

## 2026-10-18 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (trung vị 5 lần, chạy 2 lượt xen kẽ bản cũ/bản mới trên cùng máy). Không tính Google Fonts và Google Analytics.
Máy đo tuần này chậm hơn tuần trước: bản 12/10 (61c0ff6) đo lại cho bảng có thẻ 1584 ms (tuần trước ghi 1260 ms), nên chỉ so trước/sau trong cùng lần chạy.

| Điện thoại (giả lập chậm) | Trước (432b91a) | Sau |
|---|---|---|
| LCP (= lần vẽ đầu, chữ ở đầu trang) | 552–616 ms | 428 ms |
| Bảng tier có thẻ tướng | 1908–1998 ms | 1301–1347 ms |
| TBT | 715–829 ms | 591–789 ms |
| CLS | 0,000 | 0,001 (nhiễu, cùng nguồn: hiệu ứng chữ tiêu đề) |
| Mở bảng chi tiết (tới khi hiện ảnh đồ) | 905–929 ms | 841–922 ms |
| Tải lần đầu | 52 kB / 4 yêu cầu tới lúc bảng hiện; 163 kB / 17 yêu cầu sau 3 giây | không đổi |
Máy tính: không đổi (LCP 120–148 ms, bảng có thẻ 505–600 ms, TBT 143–210 ms, mở bảng chi tiết 278–389 ms — trong mức dao động).
Lần mở sau (đã có service worker, máy chủ thử trễ 150 ms mỗi yêu cầu): boot/data/app.js lấy từ bộ nhớ đệm ~15 ms thay vì ~200 ms mỗi tệp;
bảng có thẻ 766–826 → 635–668 ms.

Đã làm:
- `boot.js`, `data.js`, `app.js` nạp bằng `defer`. Trước đây `boot.js` là script chặn trong `<head>`: trang phải chờ thêm một lượt tải
  (~150 ms trên mạng yếu) mới vẽ được chữ đầu tiên. Thứ tự chạy giữ nguyên (boot → data → app, trước DOMContentLoaded), GA vẫn nhận sự kiện,
  chống nhúng iframe vẫn ẩn trang (thử bằng iframe khác cổng). Riêng trong iframe, trang có thể hiện thoáng chốc trước khi bị ẩn.
- `fmt` (số "Lượt chọn"/"Lượt cấm") không dùng `toLocaleString("vi-VN")` nữa: lần gọi đầu nạp dữ liệu ngôn ngữ Intl mất ~50–130 ms
  (CPU chậm 4 lần) ngay trên đường dựng bảng. Kết quả giống hệt ("2.140", "1.710").
- `sw.js`: tệp `assets/*.js?v=…` dùng ngay bản đã lưu, lấy bản mới ở nền (tên có `?v=` đổi mỗi lần sửa nên không bị cũ);
  ảnh đồ/ngọc/phép trong `b/` lưu lâu như ảnh tướng (trước đây mỗi lần mở bảng chi tiết lại hỏi mạng). Không đổi `V` (không thay ảnh).

Kiểm tra: 1440/390, sáng/tối: 5 slide, bảng có thẻ, không tràn ngang, 147/147 bảng chi tiết mở được (build + Bộ chiêu thức đủ),
link `#tuong-…` mở bảng chi tiết, tải ảnh tier list ra tệp (cùng kích thước với bản cũ), không lỗi JS, không vi phạm CSP, không ảnh 404,
mất mạng vẫn mở được trang. Ảnh chụp trước/sau giống từng điểm ảnh, trừ thiên hà (hạt sinh ngẫu nhiên mỗi lần tải).

Đã xem rồi bỏ:
- Hoãn dựng thiên hà WebGL (~100 ms CPU chậm) tới sau lần vẽ đầu: thiên hà sẽ hiện trễ một nhịp, nhìn thấy được.
- Dừng thiên hà khi mở bảng chi tiết: lớp phủ chỉ tối 72%, thiên hà vẫn nhìn thấy sau lớp phủ.
- `measure()` và `fitOne` ép tính bố cục (~70–200 ms / ~90 ms CPU chậm) nhưng đó là lần bố cục đầu, bỏ đi thì trình duyệt vẫn phải làm.
Ý tưởng để lần sau:
- TBT trên điện thoại phần lớn là từng khung hình thiên hà (~60 ms mỗi khung khi không có GPU); trên máy thật nhẹ hơn nhiều. Cân nhắc giảm số hạt
  khi `deviceMemory`/`hardwareConcurrency` thấp hơn nữa, hoặc vẽ 30 khung/giây trên điện thoại (cần so mắt độ mượt).
- `data.js` dòng sắp xếp `HEROES` (`localeCompare(…, "vi")`) tốn ~70 ms CPU chậm lần đầu; không sửa vì thuộc dữ liệu/cách xếp.
- Lần bố cục đầu trang (~120 ms CPU chậm cho 144 phần tử) phần lớn do dò font hệ thống trong môi trường đo, có thể không đúng trên điện thoại.

## 2026-10-25 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (trung vị 5 lần, 2 lượt xen kẽ bản cũ 062552d / bản mới trên cùng máy). Không tính Google Fonts và Google Analytics.
Thêm phép đo độ mượt khi cuộn qua sân khấu "Mạnh nhất mỗi đường" (điện thoại 390px, CPU chậm 4 lần, cuộn 20px mỗi khung, trace Chromium, trung vị 5 lần).

| Điện thoại (giả lập chậm) | Trước | Sau |
|---|---|---|
| Tính lại kiểu (style) mỗi khung khi cuộn qua sân khấu | 11,3–11,7 ms | 1,8–2,4 ms |
| Tổng việc luồng chính mỗi khung (style + layout + paint + JS) | 17,4–17,5 ms | 6,9–8,1 ms |
| Khung hình trung bình / số khung > 34 ms (≈ 80 khung) | 36,7–37,2 ms / 27 | 28,6–30,0 ms / 13–17 |
| LCP / CLS | 400–436 ms / 0 | 396–404 ms / 0 |
| Bảng tier có thẻ tướng | 1151–1273 ms | 1157–1193 ms |
| TBT | 247–289 ms | 273–288 ms (trong mức dao động, đoạn mã sửa không chạy lúc mở trang) |
| Mở bảng chi tiết | 556–689 ms | 519–684 ms |
| Tải lần đầu | 58 kB / 4 yêu cầu tới lúc bảng hiện; 108 kB / 14 yêu cầu sau 3 giây | không đổi |
Máy tính: LCP 120–140 ms, bảng có thẻ 544–581 ms, mở bảng chi tiết 373–400 ms — như cũ. TBT máy tính 245–330 ms dao động mạnh vì phần lớn là
từng khung thiên hà WebGL vẽ bằng CPU (máy đo không có GPU).
Cuộn hết trang trên điện thoại tải tổng 574 kB / 53 yêu cầu (2 ảnh sân khấu s3/ 307 kB, 46 ảnh chân dung 194 kB); máy tính 936 kB / 137 yêu cầu.

Đã làm:
- Hiệu ứng thị sai sân khấu khi cuộn (`scrollFx` trong app.js): trước đây mỗi khung đặt 3 biến CSS (`--s`, `--ty`, `--tc`) trên `#stage`; biến CSS được kế thừa
  nên trình duyệt phải tính lại kiểu cho mọi phần tử trong 5 slide mỗi khung. Nay ghi thẳng `transform` (cùng công thức, cùng chuỗi số) lên 5 ảnh nền
  và 5 khối chữ, chỉ ghi khi giá trị đổi. Đã so `getComputedStyle(...).transform` ở 3 vị trí cuộn: giống hệt; ảnh chụp 390px sáng/tối giống từng điểm ảnh,
  1440px chỉ khác vài điểm ảnh khử răng cưa ở chữ (nhiễu hiệu ứng chữ hiện dần).

Kiểm tra: 1440/390, sáng/tối: 5 slide, bảng có thẻ, không tràn ngang, 146/146 bảng chi tiết mở được (build + Bộ chiêu thức), link `#tuong-zata-mid`
mở bảng chi tiết, tải ảnh tier list ra tệp (1,73 MB, như cũ), không lỗi JS, không vi phạm CSP, không ảnh 404.

Đã thử rồi bỏ:
- Vệt chạy của nút "Khám phá" ở đầu trang (máy tính) đang hoạt ảnh thuộc tính `top` → mỗi khung phải bố cục + vẽ lại (60 lần layout, 116 lần paint / 3 giây khi
  đứng yên ở đầu trang). Đổi sang `transform:translateY(350%)` (cùng quãng đường) thì hết layout/paint, nhưng TBT máy tính trong môi trường đo xấu đi rõ
  (trung vị 242–331 → 413–428 ms, đo 2 lượt × 7 lần), có lẽ do lớp hợp thành thêm tranh CPU với thiên hà vẽ bằng phần mềm. Không đạt điều kiện "không chỉ số nào xấu đi"
  nên bỏ; có thể thử lại nếu có cách đo trên máy có GPU.
Ý tưởng để lần sau:
- Đầu trang (thiên hà) vẫn là chỗ khung hình nặng nhất khi cuộn (mọi khung > 50 ms đều ở 900px đầu), nhưng phần lớn do máy đo không có GPU.
- Điện thoại 390px DPR 3 chọn ảnh sân khấu s3/ (2772px, 114–193 kB/ảnh) vì `sizes` là 1040px; s2/ (1386px) đã đủ ~1170px điểm ảnh cần cho màn 390px.
  Không đổi vì chủ web muốn sân khấu nét nhất (mục "Đã chốt" uiux-log) — chỉ hỏi chủ web nếu cần tiết kiệm dữ liệu di động.

## 2026-10-26 (làm tay theo yêu cầu chủ web: tối ưu điện thoại)
- Thiên hà trên điện thoại: ~30 hình/giây, dpr tối đa 1,25, dừng vòng vẽ khi khuất màn hình hoặc tab ẩn (trước vẫn chạy requestAnimationFrame rỗng).
- Điện thoại (giả lập chậm): TBT 595 → 434 ms; mở bảng chi tiết 939 → 613 ms; LCP 424 → 432 ms (dao động); bảng có thẻ 1399 → 1429 ms (dao động). Máy tính không đổi đáng kể.

## 2026-10-26 tối (làm tay: chủ web thấy máy tính hơi lag)
- Đo khi lăn chuột trên máy tính: gần như toàn bộ giật đến từ thiên hà WebGL lúc đầu trang còn trên màn (ẩn thiên hà thì hết khung hình >50 ms). Máy tắt tăng tốc phần cứng / card yếu vẽ bằng CPU (SwiftShader) nên rất nặng.
- Thêm tự hạ chất lượng thiên hà: Q0 đầy đủ → Q1 (55% hạt, 1×) → Q2 (30%, 0,75×, 30 hình/giây) → Q3 (20%, 0,6×, 24 hình/giây); vẽ bằng phần mềm vào thẳng Q2; mỗi giây đo khoảng cách khung hình, chậm thì hạ tiếp. Máy có GPU tốt giữ nguyên Q0. Chiều cao đầu trang lưu sẵn (không đọc offsetHeight mỗi khung).
- Bỏ kính mờ (backdrop-filter) ở hàng tab sân khấu: phải làm mờ lại mỗi khung khi ảnh trôi theo cuộn (p95 khung hình 33 → 17 ms khi cuộn qua sân khấu).
- Cùng lúc đo bản trước/sau: máy tính TBT 1954 → 67 ms, mở bảng chi tiết 689 → 298 ms; điện thoại TBT 786 → 696 ms, mở bảng chi tiết 1171 → 489 ms (môi trường đo hôm nay chậm hơn các tuần trước, chỉ so trong cùng lần đo).

## 2026-10-27 (làm tay: chủ web nhờ kiểm tra tổng thể)
- Đo (tools/perf/measure.js, 3 lần): điện thoại giả lập chậm LCP 520 ms · CLS 0 · TBT 753 ms · bảng có thẻ 1574 ms · mở bảng chi tiết 479 ms · 74 kB / 5 yêu cầu tới lúc bảng hiện;
  máy tính LCP 140 ms · CLS 0,017 · TBT 97 ms · bảng có thẻ 522 ms · mở bảng chi tiết 354 ms. Tải trước khi bảng hiện tăng 58 → 74 kB do data.js có thêm mốc tier (PREV_T) và app.js có chế độ Số liệu.
- CLS máy tính: dải "Bản 15/10" ở đầu trang hiện ra sau khi JS chạy làm khối dưới đầu trang dịch 54 px (0,0075). Giữ chỗ sẵn (`.hero-upd[hidden]` vẫn chiếm chỗ, `vertical-align:top`) → hết dịch.
  Phần CLS còn lại (≈0,001 mỗi lần) là vệt chạy của nút "Khám phá" (hoạt ảnh `top`), đã ghi ở mục trước là để nguyên.
- Kiểm tra: 8 máy/khổ màn (1440, 1280, iPhone 13, iPhone SE, Pixel 7, Galaxy S9+, xoay ngang 844, máy tính bảng 820), sáng/tối: không lỗi JS, không vi phạm CSP, không ảnh 404, không tràn ngang;
  147/147 bảng chi tiết mở được; link #tuong-, nút Quay lại, menu, 3 chế độ, tìm kiếm, tải ảnh (máy tính + điện thoại) đều chạy; axe-core không lỗi; mất mạng vẫn mở được trang, ảnh và build (service worker).

## 2026-10-30 (làm tay: chủ web thấy mới mở web hơi lag)
- Đo vết (trace) lúc mở trang trên điện thoại giả lập chậm: tác vụ chạy app.js dài 459 ms, trong đó 251 ms là bố cục bắt buộc — `measure()` (chiều cao thanh dính) gọi thẳng sau khi dựng bảng,
  `scrollFx` gọi `measureDoc();update()` và thiên hà đọc `offsetHeight`/`getBoundingClientRect` ngay lúc khởi tạo, nên trình duyệt phải bố cục cả trang nhiều lần giữa lúc chạy JS.
- Đã làm: bỏ lệnh `measure()` chạy ngay (ResizeObserver tự gọi sau lần bố cục đầu, trước khi vẽ); `measure` đọc hết rồi mới ghi, chỉ ghi khi đổi; `--barh`/`--gy` đặt sẵn trong CSS
  đúng giá trị thường gặp (điện thoại 112px / 43.5%, máy tính 61px / 68%) để khỏi phải tính lại kiểu cả trang; `scrollFx` đo lần đầu trong ResizeObserver; thiên hà khởi tạo sau khung hình đầu
  (`requestAnimationFrame` → `setTimeout`) và hiện dần 0,5 giây; tâm quầng nền (`--gy`) tách ra ResizeObserver riêng nên đứng đúng chỗ từ khung đầu.
- Kết quả (measure.js, 5 lần, cùng lần đo): điện thoại TBT 585 → 359 ms, tác vụ dài nhất 459 → ~240 ms, bảng có thẻ 1533 → 1410 ms, LCP 428 → 424 ms; máy tính TBT 37 → 8 ms, bảng có thẻ 478 → 457 ms.

## 2026-11-01 — việc định kỳ Chủ nhật (không đổi mã)
Đo bằng `tools/perf` (measure.js, trung vị 5 lần; so bản đang chạy 190f7a8 với bản 30/10 ef4bb61 và với bản thử, xen kẽ trên cùng máy). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 588–620 ms / 0 | 188 ms / 0,009 |
| TBT | 390–497 ms | 105 ms |
| Bảng tier có thẻ | 1676–1815 ms | 540 ms |
| Mở bảng chi tiết | 509–782 ms | 440 ms |
| Tải tới lúc bảng hiện | 82 kB / 5 yêu cầu | 82 kB / 5 yêu cầu |
| Tổng sau 3 giây | 137 kB / 16 yêu cầu | 444 kB / 18 yêu cầu (2 ảnh sân khấu s3/ 307 kB) |
Môi trường đo hôm nay chậm hơn tuần trước (LCP điện thoại 424 → ~600 ms ở cả bản 30/10), nên chỉ so trong cùng lần đo. Cùng lần đo, bản 30/10: bảng có thẻ 1591 ms,
tải trước khi bảng hiện 76 kB — tăng 6 kB do index.html (FAQ, menu Tra cứu, mục nguồn) và app.js (khắc chế, điểm mạnh/yếu, nút chia sẻ) lớn thêm; TBT và mở bảng chi tiết trong mức dao động.

Đã thử rồi bỏ:
- Trace lúc mở trang (điện thoại) thấy 3 chỗ đọc làm trình duyệt bố cục giữa lúc chạy app.js: `innerWidth` (dòng `let lw=innerWidth`), `innerHeight`/`scrollY` khi khởi tạo `scrollFx`,
  và `document.fonts.ready` (gọi ngay ở cuối app.js: tính kiểu + bố cục ~130 ms CPU chậm). Dời cả ba vào sau khung hình đầu thì tác vụ app.js ngắn đi 337 → 245 ms,
  nhưng lượng bố cục chỉ chuyển sang khung hình kế tiếp (205 ms), tổng việc như cũ: đo 2 lượt × 5 lần không thấy TBT hay thời gian bảng hiện tốt lên (còn hơi xấu do dao động),
  nên không giữ. Khác với lần 30/10 (khi đó có bố cục bị làm hai lần); lần này là lần bố cục đầu, bỏ không được.
- Không đo độ mượt khi cuộn tuần này vì không đổi gì ở phần cuộn (số tuần 25/10 vẫn dùng được).
Ghi chú:
- Ảnh `icon-192.png` (3 kB) của hộp "Thêm vào màn hình chính" (đang ẩn) tải ngay lúc mở trang, cùng lúc với app.js. Thêm `loading="lazy"` sẽ bỏ được yêu cầu này
  nhưng icon có thể hiện trễ một nhịp khi hộp bật lên; lợi rất nhỏ nên để dành.
- content-visibility trên điện thoại đã cố ý tắt (lỗi ô đen/tím trên Chrome Android, uiux-log) — đừng bật lại để giảm lần bố cục đầu (~110–190 ms CPU chậm, phần lớn là mục "Cách xếp và nguồn" cao ~4.500 px).
Ý tưởng để lần sau:
- Thời gian mở bảng chi tiết trên điện thoại dao động mạnh (509–823 ms); trace cho thấy phần lớn là vẽ/hợp lớp (Paint, Layerize, Raster) khi thiên hà còn chạy phía sau lúc đang ở đầu trang. Thử đo khi đã cuộn xuống bảng (trường hợp thật hay gặp) trước khi kết luận.
- Khởi tạo thiên hà (`galaxy`, ~100–160 ms CPU chậm, chạy sau khung hình đầu) vẫn là tác vụ dài thứ hai; phần tạo hạt có thể chia nhỏ nhưng thiên hà sẽ hiện chậm hơn — cần so mắt.

## 2026-11-08 — việc định kỳ Chủ nhật (không đổi mã)
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản fcf4f50 — 180 ô tướng, có trang Phụ kiện). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 480 ms / 0 | 128 ms / 0,007 |
| TBT | 274 ms | 13 ms |
| Bảng tier có thẻ | 1461 ms | 376 ms |
| Mở bảng chi tiết (đầu trang) | 234 ms | 340 ms |
| Tải tới lúc bảng hiện | 85 kB / 5 yêu cầu | 85 kB / 5 yêu cầu |
| Tổng sau 3 giây | 137 kB / 15 yêu cầu | 502 kB / 18 yêu cầu (2 ảnh sân khấu s3/ 360 kB) |
So với 01/11 (môi trường đo hôm nay nhanh hơn, nên chỉ so tương đối): mọi chỉ số bằng hoặc tốt hơn; tải trước khi bảng hiện +3 kB (82 → 85 kB) do index.html lớn thêm (dải Phụ kiện, mục lục 180 trang tướng).
Độ mượt khi cuộn cả trang (lăn 400 px mỗi 60 ms, 3 lần): điện thoại CPU chậm 4× 178–185 khung, 1–5 khung > 34 ms, p95 33 ms, chậm nhất 50–83 ms;
máy tính 143–152 khung, 6–9 khung > 34 ms, p95 33–50 ms (phần lớn do thiên hà vẽ bằng CPU, máy đo không có GPU).

Trace lúc mở trang (điện thoại): bố cục HTML đầu 109 ms (trước khi chạy JS), data.js 49 ms, app.js 252 ms (trong đó 3 lần bố cục bắt buộc ở `innerWidth` dòng 661,
`scrollFx` dòng 688, `document.fonts.ready` dòng 929, cộng ~230 ms kể cả tính kiểu — đã thử dời ngày 01/11, chỉ chuyển việc sang khung kế tiếp nên không làm lại),
khởi tạo thiên hà 76 ms (sau khung đầu). Không thấy chỗ nào đổi được mà có số đo chứng minh, nên tuần này không sửa mã.

Đo thêm (ý tưởng tuần trước): mở bảng chi tiết khi đã cuộn xuống bảng tier, gọi `openModal` trực tiếp: 323–485 ms điện thoại, 138–158 ms máy tính.
Trace cho thấy phần thêm so với lúc ở đầu trang là chạy skills.js + counters.js (63 ms CPU chậm) vì gọi thẳng không qua chạm thẻ; người dùng thật chạm thẻ
(`pointerdown`) nên hai tệp này đã tải trước. Tác vụ của chính `openModal` ~100 ms (37 ms là bố cục bắt buộc trong `fitNames`, cần để đo tên tướng) — không cần sửa.
Ý tưởng để lần sau:
- `icon-192.png` (3 kB) vẫn tải ngay lúc mở trang cùng app.js; lợi quá nhỏ để đo được, để dành.
- Nếu index.html tiếp tục lớn thêm (mục lục, FAQ), cân nhắc rút gọn phần HTML tĩnh dài ở cuối trang (lần bố cục đầu 109 ms trên điện thoại chậm phần lớn là mục "Cách xếp và nguồn" + mục lục) — phải giữ cho Google đọc được.

## 2026-11-15 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản 9c9c1c9 — 181 ô tướng, có game rank và khối Phụ kiện trong bảng chi tiết). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 440 ms / 0 | 116 ms / 0,007 |
| TBT | 203 ms (dao động 108–217) | 0 ms |
| Bảng tier có thẻ | 1271 ms | 321 ms |
| Mở bảng chi tiết (đầu trang) | 221 ms | 206 ms |
| Tải tới lúc bảng hiện | 92 kB / 5 yêu cầu | 92 kB / 5 yêu cầu |
| Tổng sau 3 giây | 139 kB / 14 yêu cầu | 455 kB / 18 yêu cầu |
So với 08/11: tải trước khi bảng hiện +7 kB (85 → 92 kB; data.js có khối RANK, index.html có mẫu Phụ kiện `affTpl`); các chỉ số thời gian bằng hoặc tốt hơn (môi trường đo hôm nay hơi nhanh hơn).

Đã làm: dời `<script defer>` của data.js và app.js từ cuối `<body>` lên `<head>` (ngay sau boot.js).
- Vì sao: xem thứ tự yêu cầu trên điện thoại giả lập chậm, data.js/app.js chỉ bắt đầu tải ở ~466 ms (khi trình duyệt đọc tới cuối HTML 34 kB nén) và xong ở ~907 ms;
  để trong `<head>` thì bắt đầu ở ~200 ms cùng boot.js, xong ở ~750 ms. `defer` nên thứ tự chạy và thời điểm chạy (sau khi đọc xong HTML, trước DOMContentLoaded) y như cũ.
- Kết quả (ab.js xen kẽ từng lần, 3 lượt 12/12/16 cặp, trung vị): bảng có thẻ 1242/1326/1293 → 1122/1159/1088 ms (−120 đến −205 ms); DOMContentLoaded ~1075 → ~900 ms;
  LCP/FCP 456/460/456 → 448/456/460 ms (như cũ); TBT 133/182/138 → 183/188/119 ms (lượt đầu xấu hơn, hai lượt sau bằng/tốt hơn: trong mức dao động, tổng việc trên luồng chính không đổi). Máy tính không đổi.
- Kiểm tra: all.sh TẤT CẢ ĐẠT (181/181 bảng chi tiết ở 1440/390, 5 slide, không tràn ngang); ảnh chụp trước/sau 1440/390 sáng/tối gần như trùng (390px trùng hoàn toàn, 1440px khác ≤22 điểm ảnh do ảnh tải lệch nhịp);
  không lỗi JS/CSP; link `#tuong-zata-mid` mở bảng chi tiết; tải ảnh tier list ra tệp ở cả hai khổ. Không đổi tệp JS nào nên không đổi `?v=`.
Ý tưởng để lần sau:
- Sau khi script tải sớm, đường găng giờ là đọc xong HTML (domInteractive ~480 ms) + chạy data.js/app.js (~210 ms CPU chậm). HTML 138 kB (34 kB nén) — phần dài cuối trang (mục lục 181 trang tướng, FAQ, Cách xếp) vẫn là ứng viên rút gọn nếu còn lớn thêm, phải giữ cho Google đọc được.
- `icon-192.png` (3 kB) vẫn tải sớm; lợi quá nhỏ, để dành.
- Không đo độ mượt khi cuộn tuần này vì không đổi gì ở phần cuộn (số 08/11 vẫn dùng được).

## 2026-11-22 — việc định kỳ Chủ nhật (không đổi mã)
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, 2 lượt; bản 357c3d3 — có nhiều bộ build cho một ô, Aya 2 bộ). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 424–444 ms / 0 | 128 ms / 0,008 |
| TBT | 164–225 ms | 7 ms |
| Bảng tier có thẻ | 1208–1247 ms | 453 ms |
| Mở bảng chi tiết (measure.js) | 440–451 ms | 211 ms |
| Tải tới lúc bảng hiện | 94 kB / 5 yêu cầu | 94 kB / 5 yêu cầu |
| Tổng sau 3 giây | 146–151 kB / 15–16 yêu cầu | 458 kB / 18 yêu cầu |
So với 15/11: tải trước khi bảng hiện +2 kB (92 → 94 kB, data.js/app.js lớn thêm do nhiều bộ build, số thập phân dấu phẩy); bảng có thẻ, LCP, TBT trong mức dao động.

Soi "mở bảng chi tiết" (measure.js báo 440 ms, tuần trước 221 ms): đo thẳng trong trang thì `openModal` chạy đồng bộ 58–91 ms, khung hình vẽ xong ở 82–133 ms,
chỉ có một tác vụ dài (chính lần mở). Phần còn lại là độ trễ vòng hỏi của Playwright `waitForSelector` khi CPU bị hãm 4×, không phải người xem chờ — không cần sửa.
Lần sau so con số này nên dùng cách đo trong trang (performance.now quanh `openModal` + rAF), không dùng số của measure.js.

Tác vụ dài lúc mở trang (điện thoại): bố cục HTML đầu 50–106 ms, data.js + app.js 168–187 ms, thiên hà 56–79 ms — giống các tuần trước, các hướng đã thử (01/11, 08/11) không làm lại.
Thứ tự tải: HTML 34 kB nén (trong đó CSS nội tuyến 89 kB thô / 21,5 kB nén, mục lục 2,4 kB, FAQ + JSON-LD 3,6 kB), data.js 16,5 kB, app.js 38,6 kB cùng bắt đầu ở ~225 ms; `icon-192.png` 3 kB vẫn tải chung lúc (~15 ms băng thông 4G chậm, quá nhỏ để đo).
Không thấy tối ưu nào có số đo chứng minh, nên tuần này không sửa mã. Không đo độ mượt khi cuộn (phần cuộn không đổi; số 08/11 vẫn dùng được).
Ý tưởng để lần sau:
- CSS nội tuyến 21,5 kB nén là phần lớn nhất của HTML trên đường găng. Có thể dò quy tắc CSS không dùng (CDP `CSS.startRuleUsageTracking` qua mọi chế độ, bảng chi tiết, menu, trang tối) — chỉ bỏ khi chắc chắn, phải so ảnh mọi trạng thái.
- `icon-192.png` lazy: vẫn để dành.

## 2026-11-29 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản 80b3100 — có mục Đoán tướng ở trang chủ, bảng tier lên trước sân khấu, nút Menu thứ hai ở thanh dính). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

| | Điện thoại trước | Điện thoại sau | Máy tính trước | Máy tính sau |
|---|---|---|---|---|
| LCP / CLS | 448 ms / 0 | 444 ms / 0 | 108 ms / 0,009 | 116 ms / 0,009 |
| TBT (measure.js, dao động lớn) | 176 ms | 223 ms | 7 ms | 0 ms |
| Bảng tier có thẻ | 1212 ms | 1227 ms | 358 ms | 350 ms |
| Mở bảng chi tiết (measure.js) | 202 ms | 289 ms | 167 ms | 198 ms |
| Tải tới lúc bảng hiện | 99 kB / 5 | như cũ | 311 kB / 55 | như cũ |
| Tổng sau 3 giây | 194 kB / 25 | như cũ | 635 kB / 58 | như cũ |
TBT và "mở bảng chi tiết" của measure.js nhảy giữa các lần chạy (xem 22/11), nên quyết định dựa trên A/B xen kẽ bên dưới, không dựa trên bảng này.

So với 22/11: máy tính "tải tới lúc bảng hiện" 94 kB / 5 → 311 kB / 55 yêu cầu, điện thoại tổng sau 3 giây 146 → 194 kB. Không phải lỗi: từ 27/11 bảng tier nằm ngay dưới đầu trang (y ≈ 1.440 px)
nên ảnh chân dung `loading="lazy"` nằm trong ngưỡng tải trước của Chrome (~1.250–2.500 px) được tải ngay (máy tính ~50 ảnh p/, điện thoại ~52). Ảnh nhỏ (~4 kB), là ảnh người xem sẽ thấy ngay khi cuộn; không đổi.

Đã làm: `--barh` đặt sẵn trong CSS khớp chiều cao thật của thanh dính trên điện thoại (112 → 158 px, ≤374 px: 157 px).
- Vì sao: trace (invalidationTracking) cho thấy lúc mở trang trên điện thoại `measure()` (app.js) ghi `--barh` vào `style` của `<html>` vì giá trị đặt sẵn 112 px không còn đúng
  (thanh dính thành 2 hàng + hàng đường từ 27–28/11, cao 157–158 px). Đổi biến CSS ở gốc bắt tính lại kiểu cả 1.095 phần tử (47–62 ms ở CPU chậm 4×, hiện trong hồ sơ dưới tên `center` vì ResizeObserver của thiên hà đọc `offsetHeight` ngay sau đó).
  Máy tính (61 px) vốn đã khớp nên không bị.
- app.js: giá trị so sánh lần đầu đọc từ CSS (`getComputedStyle(...).getPropertyValue("--barh")` trong lần đo đầu, lúc kiểu đã tính xong) thay cho hằng số 112/61 viết tay, để chỉ phải sửa một chỗ.
- smoke.js: báo lỗi nếu sau khi tải `<html>` có `--barh` ghi bằng mã (tức số trong CSS lệch chiều cao thanh dính) ở 1440 và 390 px — sửa thanh dính thì nhớ sửa số trong CSS.
- Kết quả A/B xen kẽ (điện thoại 390 px, CPU 4×, 4G chậm; cũ → mới): tổng tính lại kiểu lúc mở trang 190 → 132 ms và 202 → 139 ms (2 lượt × 8 cặp), số phần tử tính lại 2.750 → 1.704;
  TBT 205 → 192 ms (12 cặp) và 254 → 165 ms (16 cặp); bảng có thẻ 1238 → 1203 và 1310 → 1237 ms; LCP như cũ (456/476 → 476/460, trong mức dao động). Máy tính không đổi.
- Kiểm tra: all.sh TẤT CẢ ĐẠT (181/181 bảng chi tiết ở 1440/390, 5 slide, Đoán tướng 3 chế độ); không còn ghi `--barh` ở 320–1920 px; ảnh chụp trước/sau 1440/390/360 sáng/tối:
  phần bảng tier trùng từng điểm ảnh ở 390/360 (1440 khác ≤19 điểm ảnh do ảnh tải lệch nhịp), đầu trang chỉ khác hạt thiên hà ngẫu nhiên; vị trí hàng tên đường dính như cũ;
  không lỗi JS/CSP; `#tuong-zata-mid` mở bảng chi tiết; tải ảnh tier list ra tệp ở 1440 và 390.
Lưu ý: trên máy thật font dự phòng (Roboto, SF) có thể làm hàng đường cao lệch 1 px so với máy đo; khi đó mã vẫn ghi lại như trước (không xấu hơn), chỉ mất phần lợi.
Ý tưởng để lần sau:
- Lần bố cục bắt buộc ở `document.fonts.ready.then(fitNames)` (~60–100 ms CPU chậm, dòng cuối phần khởi tạo app.js) vẫn là phần lớn nhất; đã thử dời 01/11 và 08/11 (chỉ chuyển việc), đừng làm lại nếu không có cách mới.
- `--r1h` vẫn ghi mỗi lần mở trang (chỉ trên `#bar`, vài chục phần tử, rẻ) — để nguyên.
- CSS nội tuyến không dùng (ý tưởng 22/11) và `icon-192.png` lazy: vẫn để dành.

## 2026-12-06 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản 71b78f3). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

Trang chủ (không đổi mã tuần này, chỉ đổi `?v=`):
| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 424 ms / 0 | 72 ms / 0,009 |
| TBT | 83 ms | 0 ms |
| Bảng tier có thẻ | 1090 ms | 301 ms |
| Mở bảng chi tiết (measure.js) | 212 ms | 130 ms |
| Tải tới lúc bảng hiện | 99 kB / 5 | 311 kB / 55 |
| Tổng sau 3 giây | 194 kB / 25 | 635 kB / 58 |
Như 29/11 (trong mức dao động). Thay đổi tuần qua (nút lên đầu trang tự ẩn) chỉ thêm một `setTimeout` trong vòng cuộn đã gộp theo rAF — không đáng kể.

Đo lần đầu 3 trang Đoán tướng (`/doan-tuong/`, `/ky-nang/`, `/hinh-anh/`) và tìm ra lỗi nhảy trang lớn:
- Lưu ý cách đo: Playwright giả lập điện thoại (`isMobile` + `hasTouch`) đánh dấu mọi layout shift là `hadRecentInput: true`, nên measure.js và mọi số CLS điện thoại trước đây luôn ra 0 dù trang có nhảy.
  Muốn biết CLS điện thoại thật phải cộng cả shift có `hadRecentInput` (không có thao tác nào trong lúc đo). Trang chủ đếm theo cách này vẫn ≈0,01 (chỉ tiêu đề) — không bị.
- Lỗi: HTML chỉ có dòng "Đang tải trò chơi…" (26 px) ở `#dt`; game.js vẽ khung, rồi mới xin `skills.js` (36,5 kB nén), tải xong mới vẽ đủ (`start()`). Trình duyệt vẽ trang trước đó, nên đoạn giới thiệu / Cách chơi bên dưới bị đẩy xuống ~600 px, hai lần.
  CLS: điện thoại 0,54 / 0,42 / 0,41 (Cổ điển / Kỹ năng / Hình ảnh), máy tính 0,165 / 0,11 / 0,164 — mức "kém" của Google là > 0,25, "cần cải thiện" > 0,1.

Đã làm:
1. `skills.js` tải song song ngay từ HTML (`<script defer>` trước game.js, do `build.js` sinh) thay vì game.js tự xin sau khi chạy. game.js vẫn giữ đường tải dự phòng cũ (nếu SKILLS chưa có).
   Trò chơi hiện đủ (có hàng 3 chế độ) trên điện thoại chậm: 1131 → 931 ms (trung vị 6 cặp xen kẽ, cả 3 trang như nhau); máy tính như cũ. FCP/LCP như cũ (676–704 ms), TBT 0.
2. Giữ sẵn chỗ: `#dt` có lớp `dt-wait` (build.js), `game.css` đặt `min-height` theo cách chơi và bề rộng (bằng chiều cao trò chơi lúc chưa đoán, lấy thấp hơn chút), game.js bỏ lớp khi vẽ.
   Đã dò từng bề rộng 320–1440: vị trí phần tử ngay dưới trò chơi lúc chưa có JS so với lúc đã vẽ lệch 0 px ở ≥720 px, 1–24 px ở điện thoại (trước: 15–135 px chỉ riêng khung, chưa tính lúc chỉ có dòng "Đang tải").
   CLS (đếm cả shift như trên, 6 cặp xen kẽ): điện thoại 0,54 → 0 / 0,42 → 0,045 / 0,41 → 0; máy tính 0,165 → 0 / 0,11 → 0,008 / 0,164 → 0.
   Phần còn lại ở Kỹ năng là ảnh chiêu Garena không tải được trong môi trường đo (hiện chữ thay ảnh) — trên máy thật ảnh có kích thước cố định.
   Hình ảnh điện thoại còn được LCP 1804 → 1580 ms (ảnh hiện sớm hơn nhờ 1).
- Kiểm tra: all.sh TẤT CẢ ĐẠT (181/181 bảng chi tiết, Đoán tướng 3 chế độ, Chơi liên tục); smoke.js thêm điều kiện: sau khi vẽ không còn `dt-wait` và có `SKILLS`.
  Ảnh chụp trạng thái cuối trước/sau 1440/390 sáng/tối, trang chủ + 3 trang Đoán tướng: trùng từng điểm ảnh. Không lỗi JS/CSP. Đổi `?v=` 202612051500 → 202612061000.
- Bảo trì: đổi bố cục trò chơi (thêm hàng, đổi cỡ khung) thì đo lại chiều cao `#dt` lúc chưa đoán ở 320/360/390/430/480/720/1440 px và sửa số `.dt-wait` trong game.css (lệch vài chục px chỉ làm trang nhảy nhẹ, không hỏng gì).
Ý tưởng để lần sau:
- Thêm vào measure.js một số CLS "đếm cả hadRecentInput" cho điện thoại, và đo cả `/doan-tuong/` mỗi tuần.
- Trang con (trang tướng, trang đường) chưa đo CLS điện thoại theo cách mới — kiểm một lượt.
- CSS nội tuyến không dùng ở trang chủ và `icon-192.png` lazy: vẫn để dành.

## 2026-12-13 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản 42d2b63). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

Trang chủ (không đổi tuần này):
| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 440 ms / 0 | 96 ms / 0,009 |
| TBT | 106 ms | 0 ms |
| Bảng tier có thẻ | 1132 ms | 319 ms |
| Mở bảng chi tiết (measure.js) | 193 ms | 158 ms |
| Tải tới lúc bảng hiện | 99 kB / 5 | 311 kB / 55 |
| Tổng sau 3 giây | 195 kB / 25 | 635 kB / 58 |
Như 06/12 (trong mức dao động).

Rà trang con (ý tưởng 06/12), CLS đếm cả shift có `hadRecentInput` (trung vị 3 lần, điện thoại chậm / máy tính):
trang chủ, `/tuong/zata-mid/`, `/duong/rung/`, `/phuong-phap/`, `/ban-cap-nhat/`, `/trang-bi/`, `/bai-viet/can-bang-30-10-2026/`, `/doan-tuong/` đều CLS 0 (trang chủ máy tính 0,009 như cũ).
LCP điện thoại các trang con 580–716 ms, riêng trang tướng 904 ms: phần tử LCP là ảnh bìa `.ban`, luôn là `s2/` 1386px (~75 kB) ở mọi màn hình dù khung rộng tối đa 760px.

Đã làm: ảnh bìa trang tướng (181 trang, do `build.js` sinh) có `srcset="/s/<key>.webp 960w, /s2/<key>.webp 1386w" sizes="(max-width:760px) 100vw, 760px"` — đúng mẫu của ảnh bìa trong bảng chi tiết (`app.js`).
`src` vẫn là `s2/`. Tamyn (s2 trùng s) không có srcset. Trình duyệt chọn: máy tính 1×, điện thoại 2× → `s/`; điện thoại ≥2,5× (đa số máy Android/iPhone mới) → `s2/` như cũ.
- A/B xen kẽ (3 trang tướng × 4 lượt, máy chủ gzip, cũ → mới): điện thoại 3× LCP 948 → 952 ms, 86 → 86 kB (không đổi, vẫn s2);
  điện thoại 2× LCP 956 → 688 ms, 86 → 34 kB; máy tính 1× LCP 72 → 60 ms, 86 → 34 kB.
- Đã thử thêm `fetchpriority="high"` cho ảnh bìa: không đổi LCP ở điện thoại 3× (ảnh vốn đã được phát hiện sớm, môi trường đo không có gtag.js tranh băng thông) → bỏ, không giữ thay đổi chưa đo được lợi.
- Ảnh chụp trước/sau 2 trang tướng ở 1440/1×, 390/2×, 390/3×, sáng/tối: 3× trùng từng điểm ảnh; 1×/2× khác 72–126 điểm ảnh (> 24 mức) trên ~1,3 triệu, nhìn không ra.
- Kiểm tra: all.sh TẤT CẢ ĐẠT (181/181 bảng chi tiết ở 1440/390, 5 slide, Đoán tướng 3 chế độ). Không sửa JS chạy trên web nên không đổi `?v=`; không thay ảnh nên không tăng `V` của sw.js.
Ý tưởng để lần sau:
- Trang tướng điện thoại 3× LCP ~950 ms chủ yếu là tải 75 kB `s2/`. Có thể cân nhắc bản trung gian ~1170px chất lượng cao hơn s/ (cần chủ web đồng ý vì là ảnh mới; phải so ảnh kỹ) — chưa làm.
- Đo trang tướng mỗi tuần cùng với trang chủ và `/doan-tuong/`.
- CSS nội tuyến không dùng ở trang chủ và `icon-192.png` lazy: vẫn để dành.

## 2026-12-20 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản 95b3e9c). Không tính Google Fonts và Google Analytics (môi trường đo không vào được).

Trang chủ (không đổi tuần này):
| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 460 ms / 0 | 120 ms / 0,009 |
| TBT | 211 ms | 14 ms |
| Bảng tier có thẻ | 1358 ms | 395 ms |
| Mở bảng chi tiết (measure.js) | 266 ms | 208 ms |
| Tải tới lúc bảng hiện | 112 kB / 8 | 314 kB / 55 |
| Tổng sau 3 giây | 197 kB / 25 | 638 kB / 58 |
Mọi số thời gian (cả máy tính) cao hơn 13/12 khoảng 5–100% dù mã trang chủ gần như không đổi (chỉ dữ liệu bản 10/12, game rank, icon): nhiều khả năng máy đo hôm nay chậm hơn, chưa kiểm bằng A/B với bản cũ.
Tải +2–3 kB do `icon-192.png` mới (3 → 5 kB). 112 kB / 8 là do vài ảnh chân dung kịp xong trước mốc đo.

Đã làm: `boot.js` ở mọi trang con (208 trang do `build.js` sinh) và `404.html` nạp bằng `defer`, như trang chủ.
- Vì sao: xem thứ tự yêu cầu trên điện thoại giả lập, `page.css` chỉ bắt đầu tải ở ~395–420 ms, ngay sau khi `boot.js` xong (~385–404 ms), dù HTML đã về đủ ở ~170 ms.
  `boot.js` là script chặn, và có thẻ CSP trong HTML nên trình duyệt không dò trước các tệp phía sau; CSS phải chờ thêm một vòng mạng.
- Kết quả (A/B xen kẽ 8 cặp, cũ → mới, điện thoại chậm):
  | Trang | FCP | LCP |
  |---|---|---|
  | `/tuong/zata-mid/` | 676 → 536 ms | 940 → 792 ms |
  | `/tuong/airi-top/` | 656 → 508 ms | 996 → 828 ms |
  | `/duong/rung/` | 644 → 484 ms | 644 → 484 ms |
  | `/phuong-phap/` | 648 → 488 ms | 648 → 488 ms |
  | `/trang-bi/` | 672 → 500 ms | 672 → 500 ms |
  | `/doan-tuong/` | 800 → 604 ms | 800 → 604 ms |
  | `/doan-tuong/hinh-anh/` | 756 → 592 ms | 2100 → 1924 ms |
  Máy tính bằng hoặc sớm hơn tới ~25 ms. CLS 0, dung lượng như cũ. TBT dao động hai chiều; lượt 16 cặp: `/trang-bi/` 49 → 50 ms, `/duong/rung/` 16 → 36 ms (vẫn rất thấp).
- `links.js` thêm điều kiện: mọi `<script src>` phải có `defer` hoặc `async` (thử trên bản cũ báo đúng 208 trang con và 404).
- Kiểm tra: all.sh TẤT CẢ ĐẠT. Ảnh chụp trước/sau 9 trang ở 1440/390, sáng/tối: trang tướng, đường, phương pháp, trang bị, bài viết, 404 trùng từng điểm ảnh;
  Đoán tướng có ảnh nền chọn ngẫu nhiên mỗi lượt, so các lượt cùng ảnh nền thì trùng hoàn toàn. Không lỗi JS/CSP, không 404; chống nhúng iframe vẫn ẩn trang và hiện link mở;
  sự kiện `bam_phu_kien` vẫn ghi; `#tuong-zata-mid` mở bảng chi tiết; tải ảnh tier list ra tệp ở 1440 và 390. Không sửa tệp JS nào trong `assets/` nên không đổi `?v=`.
Đã thử rồi bỏ (A/B 12 cặp):
- `fetchPriority="low"` cho ảnh nền `/doan-tuong/hinh-anh/` để nhường băng thông cho ảnh đề: LCP 1924 → 1924 ms, không được gì.
- `loading="lazy"` cho `icon-192.png` trang chủ: bớt 5 kB / 1 yêu cầu nhưng LCP và TBT chỉ nằm trong mức dao động, đổi lại icon có thể hiện trễ khi hộp cài đặt bật lên. Coi như đã đo xong, không cần để dành nữa.
Ý tưởng để lần sau:
- `/doan-tuong/hinh-anh/` điện thoại LCP ~1,9 giây khi gặp ảnh nặng (`s2/flowborn-*` 166 kB, `s2/veera` 160 kB). Khung phóng to nên cần ảnh nét; muốn nhẹ hơn phải nén lại ảnh, cần chủ web đồng ý.
- Lần so ảnh trang Đoán tướng sau: ép cùng ảnh nền (hoặc ẩn `.dt-bg`) trước khi so.
- CSS nội tuyến không dùng ở trang chủ: vẫn để dành.

## 2026-12-27 — việc định kỳ Chủ nhật
Đo bằng `tools/perf` (measure.js, trung vị 5 lần, bản d97a6de). Không tính Google Fonts, Google Analytics và ảnh chiêu Garena (môi trường đo không vào được).

Trang chủ (không đổi tuần này):
| | Điện thoại (390px, CPU chậm 4×, 4G chậm) | Máy tính (1440px) |
|---|---|---|
| LCP / CLS | 412 ms / 0 | 92 ms / 0,009 |
| TBT | 109 ms | 0 ms |
| Bảng tier có thẻ | 1137 ms | 305 ms |
| Mở bảng chi tiết (measure.js) | 184 ms | 161 ms |
| Tải tới lúc bảng hiện | 102 kB / 5 | 314 kB / 55 |
| Tổng sau 3 giây | 197 kB / 25 | 638 kB / 58 |
Về lại mức 13/12 (số cao hơn của 20/12 đúng là do máy đo hôm đó chậm).
Độ mượt khi cuộn (mới đo, cuộn đều hết trang trong 6 giây sau khi trang tải xong, đếm khung > 25 ms, 4 lượt): điện thoại 0 khung rớt / ~361, không long task;
máy tính 4–7 khung 33 ms / ~356 (ở đầu trang ~650–800 px và ~7.300 px), không khung > 50 ms trừ 1 lượt 67 ms. Môi trường đo vẽ bằng CPU (không GPU) nên số máy tính là cận trên.
Trang con (trung vị 3 lần, điện thoại chậm): `/tuong/zata-mid/` LCP 784 ms, `/duong/rung/` 448, `/phuong-phap/` 448, `/trang-bi/` 504, `/doan-tuong/` 576, `/doan-tuong/hinh-anh/` 1556; CLS 0 tất cả.

Đã làm: trang Đoán tướng (`assets/game.js`, hàm `start`) đặt ảnh nền lần đầu SAU sự kiện `load` của trang (dự phòng tối đa 3 giây nếu ảnh ngoài treo), thay vì cùng lúc vẽ trò chơi.
- Vì sao: ở `/doan-tuong/hinh-anh/` ảnh đề (`s2/`, 79 kB hôm nay) và ảnh nền (`s/`, ~25 kB) được xin cùng một lúc (~1,0 s) nên chia nhau băng thông 4G chậm. Ảnh nền vốn hiện mờ dần 1,6 giây ở độ trong 0,42 nên đến trễ hơn không ai thấy.
  (20/12 thử `fetchPriority="low"` cho ảnh nền không được gì vì các tệp đi trên kết nối riêng; chờ hẳn mới có tác dụng.)
- A/B xen kẽ 4 vòng × 3 lần (cũ cổng 8771 → mới 8770), điện thoại chậm: `/doan-tuong/hinh-anh/` LCP 1556–1596 → 1408–1412 ms (−150 ms);
  `/doan-tuong/` (Cổ điển) 580–600 → 576–592 ms (không đổi, phần tử LCP là chữ); máy tính như cũ. FCP, CLS 0, TBT, dung lượng như cũ.
- Ảnh chụp trước/sau 3 trang Đoán tướng ở 1440/390, sáng/tối, chờ 5 giây: ẩn `.dt-bg` thì trùng từng điểm ảnh; ảnh nền vẫn hiện đủ (độ trong 0,42, ảnh 960px) ở cả 12 trường hợp.
  (Ảnh nền khác nhau giữa các lần mở là bình thường: danh sách loại trừ có đáp án Chơi liên tục, mà đề Chơi liên tục ngẫu nhiên theo từng trình duyệt.) Không lỗi JS/CSP, không 404.
- Kiểm tra: all.sh TẤT CẢ ĐẠT (181/181 bảng chi tiết ở 1440/390, 5 slide, Đoán tướng 3 chế độ + Chơi liên tục, smoke.js vẫn kiểm nền khác đáp án). Đổi `?v=` 202612260600 → 202612271000 (game.js dùng chung số với app.js), chạy lại build.js.
Ý tưởng để lần sau:
- Trang chủ: lần bố cục đầu trên điện thoại ~66 ms (CPU chậm), phần lớn là mục dưới màn hình; content-visibility trên điện thoại đã cố ý tắt (uiux-log) — không bật lại.
- Thêm đo độ mượt khi cuộn vào measure.js để so tuần sau (script tạm tuần này: rAF + scrollTo đều 6 giây).
- `/doan-tuong/hinh-anh/` vẫn ~1,4 s vì ảnh đề `s2/` 80–166 kB; nhẹ hơn nữa phải nén lại ảnh (cần chủ web đồng ý).
