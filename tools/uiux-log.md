# Nhật ký cải thiện giao diện (UI/UX)

Việc định kỳ mỗi Thứ Bảy (7:45 giờ Việt Nam) đọc tệp này trước khi làm, rồi thêm một mục mới ở cuối.
Mỗi mục: ngày, đã sửa gì và vì sao, đã kiểm tra gì, ý tưởng để lần sau.

## Đã chốt, không làm ngược lại
- Khối tràn mép (`.hero`, `.stage`, `.bar`, `.band`, `.hero-fade`) dùng `width:100vw`. Trên Chrome máy tính có thanh cuộn 15px, `documentElement.scrollWidth` lớn hơn `clientWidth` khoảng 7px (đo 31/10/2026: 1432 so với 1425). Đây không phải lỗi người xem thấy: `overflow-x:clip` ở `body` truyền lên khung nhìn thành `hidden`, cuộn chuột ngang không dịch trang (đã thử, `scrollX` vẫn 0), chỉ `scrollTo()` bằng mã mới dịch được. Playwright không thấy vì thanh cuộn của nó không chiếm chỗ. Đừng coi là tràn ngang cần sửa; khi kiểm, đọc `scrollX` sau khi cuộn chuột thay vì so `scrollWidth`.
- Sân khấu "Mạnh nhất mỗi đường" luôn tràn kín mép, không có viền ở bất kỳ bước cuộn nào: không thu nhỏ khung, không mở ảnh từ khung hẹp (viền kem hay viền đen hai bên đều bị chủ web chê, 18/10/2026). Chuyển động chỉ ở bên trong: ảnh thu dần + trôi dọc, tỉ lệ phóng luôn đủ phủ phần trôi.
- Đầu trang đen tan dần vào nền trang (`.hero-fade`), không để mép cứng đen → kem ở nền sáng (chủ web yêu cầu 18/10/2026).
- Phong cách theo Bugatti 2026 (chủ web chọn 18/10/2026): nền đen tuyền, chữ tiêu đề in hoa giãn rộng, chữ phụ/nút kiểu đánh máy (JetBrains Mono), nút viên thuốc, khung ảnh/hộp bo góc nhẹ (8–12px), logo giữa thanh trên, hiện từ mờ sang nét khi cuộn, đường kẻ mảnh, chuyển động chậm. Sân khấu và đầu trang vẫn tràn mép, không bo.
- Tên tướng không xuống dòng trên thẻ (chủ web yêu cầu). Tên dài trên điện thoại thu chữ nhẹ (lớp `.card.ln`).
- (Đã bỏ phần lên/xuống bậc từ 11/11/2026, chủ web chỉ giữ dấu tăng/giảm sức mạnh.) Dấu trên ảnh tướng kiểu Prydwen (chủ web yêu cầu 26/10/2026): cột ô vuông nhỏ ở góc phải trên. Ô đặc xanh chữ V lên / đỏ chữ V xuống (hai chữ V khi đổi từ 2 bậc) = lên/xuống bậc so với lần cập nhật trước (`PREV_T`); ô tối có dấu + / − / ± = tăng / giảm / điều chỉnh sức mạnh ở bản Garena; ô vàng MỚI = tướng mới. Ô nổi cách mép 3px, bo 5px. Không đổi lại thành nhãn chữ "↑ Tăng".
- Icon dùng một bộ nét mảnh (lưới 24, nét 1,6, đầu nét tròn, lớp `svg.i`); biểu tượng lớp tướng cũng nét mảnh (khiên, kiếm chéo, dao găm, sao bốn cánh, tâm ngắm, trái tim). Trợ thủ không dùng dấu + để khỏi lẫn với dấu tăng sức mạnh. Vẽ lại 19/11/2026 (chủ web: "làm lại và tối ưu các icon cho chuẩn web chuyên nghiệp"): lớp tướng theo dáng bộ Lucide (ISC) cùng lưới 24 nét tròn, dao găm vẽ riêng cùng quy cách; dấu sức mạnh dùng mũi tên kiểu Lucide trên lưới 24; bỏ quầng sáng neon của dấu; MỚI dùng chữ đậm font thường (font đánh máy ép dấu tiếng Việt). Không thêm lại quầng sáng.
- Hover chỉ đặt trong `@media (hover:hover)` (tránh nút "dính" màu sau khi chạm trên điện thoại).
- Thanh dính (tìm kiếm, chọn đường) và hàng tên đường dùng nền đặc `var(--bg)`, không để trong suốt.
- Thẻ tướng hiện ngay khi cuộn tới; không dùng lại hiệu ứng bật lên lần lượt (từng làm bảng mờ hơn 1 giây).
- Mỗi bảng chi tiết có build riêng theo đường từ nguồn server Việt; đi rừng luôn có đồ rừng + Trừng Trị.
- Danh sách chỉnh tay và đường phụ trong mục Cách xếp tự sinh từ dữ liệu, không viết tay.
- Món đồ và phép bổ trợ trong build dùng con trỏ bàn tay (`cursor:pointer`), không dùng `cursor:help` (dấu ?): chủ web thấy không tự nhiên.

## 2026-10-12 (làm tay cùng chủ web)
- Sửa nút dính màu sau khi chạm trên điện thoại; thanh dính nền đặc; thẻ tướng hiện ngay.
- Điện thoại: ảnh tướng 70px → tối đa 88px, 3 thẻ lấp đủ hàng.
- Bảng lọc điện thoại: nút "Xem N tướng". Máy tính: nút "Xem bảng tier" ở đầu trang. Ô tìm kiếm: mũi tên xuống nhảy tới thẻ đầu tiên.
- Thêm vùng `<main>`, tăng tương phản chữ phụ/vàng/xanh; axe-core sạch ở 1440/390, sáng/tối.
- Ý tưởng để lần sau:
  - Bảng chi tiết trên máy tính: chữ tên đồ trong phần build khá nhỏ (12.5px), cân nhắc tăng nhẹ.
  - Cột Tà Thần (42 tướng) dài hơn hẳn các cột khác trên máy tính, xem có cách đỡ trống ở cột ngắn.

## 2026-10-12 (lần 2, làm tay theo yêu cầu chủ web)
- Điện thoại: danh sách "Thay đổi theo bản" chỉ hiện 6 dòng đầu, nút "Xem thêm N thay đổi" / "Thu gọn" (bớt ~850px cuộn). Máy tính hiện đủ.
- Sửa lỗi gạch chân tên tướng trong danh sách thay đổi trên điện thoại bị lệch xuống dòng dưới (do vùng chạm nới rộng lần trước): dùng text-decoration thay border.
- Nhãn đầu trang "Tướng · 11/10" → "Tướng được xếp".
- Kiểm tra: 148 bảng chi tiết ở 1440/390, CSP không vi phạm, axe-core sạch.
- Ý tưởng để lần sau:
  - Bảng chi tiết trên máy tính: chữ tên đồ trong phần build khá nhỏ (12.5px), cân nhắc tăng nhẹ.
  - Cột Tà Thần (42 tướng) dài hơn hẳn các cột khác trên máy tính, xem có cách đỡ trống ở cột ngắn.

## 2026-10-12 (lần 3, theo yêu cầu chủ web)
- Trỏ chuột (máy tính) hoặc chạm (điện thoại) vào món đồ / phép bổ trợ trong phần build hiện hộp thông tin như trang Học viện · Trang bị
  của Garena: giá, chỉ số, nội tại. Bấm để ghim, Esc hoặc chạm ra ngoài để đóng; bàn phím Tab tới món đồ cũng hiện.
- Dữ liệu từ avix-data bản Việt (khớp trang Garena); Giáp Thống Khổ sửa theo ghi chú bản 29/09 vì nguồn chưa cập nhật chỉ số.

## 2026-10-17 (việc định kỳ Thứ Bảy)
- Sửa: trên điện thoại, mở tướng của đường khác đường đang xem (link `#tuong-…`, slide "Mạnh nhất mỗi đường", danh sách thay đổi)
  thì nút ‹ › và vuốt ngang trong bảng chi tiết bị khoá. Nay ‹ › đi theo thứ tự tier của đường tướng đó (cũng áp dụng khi bộ lọc đang ẩn tướng).
  Đo lại: ở 390px trước chỉ 39/146 bảng chi tiết có ‹ › dùng được, nay 146/146.
- Trình đọc màn hình: tên thẻ tướng thêm thay đổi ở bản mới ("…, tier S, bị giảm sức mạnh ở bản mới"); khối ảnh chân dung (huy hiệu PHỤ/MỚI, chữ cái đầu)
  ẩn khỏi trình đọc vì đã có trong tên thẻ. Nút hạng 2–3 trên sân khấu đọc tên tướng trước ("Edras, hạng 2, tier S").
- Không đổi gì nhìn thấy được (so ảnh trước/sau giống nhau, chỉ khác hiệu ứng chuyển động).
- Kiểm tra: 1440/390/360, sáng/tối; 146 bảng chi tiết mở không lỗi (phần build và Bộ chiêu thức tải đủ), 5 slide, không tràn ngang, không ảnh 404, không vi phạm CSP.
- axe-core 4.14: còn `label-content-name-mismatch` (20 nút ở 1440, 8 ở 390, có từ trước, không tăng). Luật này tính cả chữ chỉ để trang trí
  (số "02", huy hiệu "PHỤ"/"MỚI") nên báo dù tên tướng đã nằm trong tên nút; không sửa. Màn sáng báo tương phản tên tướng trên ảnh bìa
  trong bảng chi tiết là báo nhầm (axe lấy nền ảnh đen, thực tế chữ đen trên nền sáng).
- Ý tưởng để lần sau:
  - Bảng chi tiết trên máy tính: chữ tên đồ trong phần build khá nhỏ (12.5px), cân nhắc tăng nhẹ.
  - Cột Tà Thần dài hơn hẳn các cột khác trên máy tính, xem có cách đỡ trống ở cột ngắn.
  - Link "trang Học viện của Garena" cuối Bộ chiêu thức chỉ cao 15px trên điện thoại, cân nhắc nới vùng chạm.

## 2026-10-18 (làm tay theo yêu cầu chủ web: nền sáng đầu trang liền mạch hơn)
- Thiên hà WebGL: thêm lớp sương mờ (hạt to, rất nhạt; 360 hạt máy tính / 150 điện thoại, máy yếu ×0,6) lấp khoảng tối giữa các vòng và tạo quầng sáng quanh lõi; hạt lõi nhạt bớt để không thành cục trắng.
- Canvas chuyển sang `premultipliedAlpha:true`: trước đây màu bị nhân alpha hai lần nên chỗ ít hạt tối gắt, chỗ nhiều hạt chói đột ngột; giờ ánh sáng cộng đều. Sao thường giảm alpha bù lại độ sáng.
- Quầng nền CSS của `.hero` dùng `var(--gy)` do JS đặt đúng tâm thiên hà (trước cố định 62%, trên điện thoại lệch xuống dưới tâm ~15%).
- Nghiêng/phóng theo cuộn được làm mượt (nội suy theo thời gian), không giật khi cuộn bằng bánh xe.
- Kích thước điểm giới hạn theo `ALIASED_POINT_SIZE_RANGE` của máy.
- Kiểm tra: 1440/390 không lỗi JS, 5 slide, không tràn ngang; so ảnh trước/sau (swiftshader).
- Nền sáng: chủ web thấy chỗ nối đầu trang đen → nền kem quá tách bạch. Thêm `.hero-fade` (dải chuyển dần kiểu scrim, cao 1,6× khoảng cách đầu mục, chồng lên phần đệm của mục sau nên bố cục chỉ dài thêm ~0,6×). Nền tối không thấy khác. Khi mở "Cách đọc bảng" dải không chồng lên hộp.
- Bỏ hiệu ứng thu nhỏ sân khấu khi cuộn (scale 0,94 → 1) vì ở nền sáng lộ hai viền kem hai bên ảnh; giữ chuyển động ảnh nền và chữ bên trong. Bỏ `will-change` của `.stage`.
- Tràn sát mép thì chủ web thấy thô → sân khấu thành khung thẳng lề nội dung (1320px, cách mép 20/16px như phần còn lại); ảnh trong khung trôi kèm thu nhẹ (1,2 → 1,12) khi cuộn qua để vẫn có chuyển động. Đã thử phương án ảnh tan vào nền kem ở mép trên: trông bạc màu, bỏ.
- Chủ web: khung thẳng lề làm mất cảm giác tràn ra kiểu Bugatti → sân khấu lại tràn mép (nền đen), máy tính: ảnh mở dần từ khung thẳng lề nội dung ra tràn mép khi cuộn tới (biến `--cx`, `--s`, `--ty`, `--tc` đặt trên `#stage`, `clip-path` bù theo tỉ lệ phóng ảnh); chữ và nút tạm dừng thẳng lề nội dung (`--gut`). Điện thoại tràn mép luôn. IntersectionObserver của hiệu ứng cuộn gọi cập nhật ngay khi khối hiện ra (trước đây nhảy thẳng tới bằng link thì chưa áp hiệu ứng tới lần cuộn sau).
- Chủ web chê viền đen hai bên khi ảnh đang mở → bỏ hẳn hiệu ứng mở khung. Ảnh thu từ 1,22 xuống ~1,08 khi cuộn qua (tỉ lệ tối thiểu tính theo độ trôi để không lộ mép ảnh). Quét cả trang khi cuộn (1440/2000/390, sáng/tối): ảnh sân khấu luôn phủ kín khung, sân khấu/đầu trang/dải chuyển/thanh dính/dải chữ chạy đều sát hai mép, chữ dải chạy không hở đầu đuôi. Kịch bản quét: dựng lại theo mô tả này nếu cần.
- Ảnh sân khấu mờ trên màn lớn (ảnh 960px nén q60 bị phóng gần 2 lần) → thêm `s2/` (bản gốc avix rộng 1386, chép nguyên tệp; Tamyn nguồn 600px nên dùng bản 960), sân khấu và bảng chi tiết dùng `srcset` (máy nhỏ vẫn tải bản 960; điện thoại mật độ cao và màn rộng tải s2). Giảm phóng ảnh khi cuộn còn 1,14 → ~1,1, độ trôi ±25px. `sw.js` lưu lâu cả `s2/`.
- Ảnh nổi khối (chủ web chọn cách 2): 5 tướng đứng đầu (Ryoma, Billow, Zata, Eland'orr, Y'bneth) có lớp tướng tách nền + nền đã xoá tướng (`c/`, `tools/cutout/make.py`, mặt nạ gộp 3 mô hình rembg vì từng mô hình riêng cắt hỏng ở tướng khác nhau; BiRefNet quá nặng cho máy 7 GB). Máy tính: rê chuột thì tướng lệch ±16px, nền ngược ±8px; cuộn thì tướng trôi chậm hơn nền; tướng bồng bềnh nhẹ. Điện thoại: cuộn + bồng bềnh. Lớp chỉ bật khi tải xong cả hai ảnh; giảm chuyển động thì không tải. Đã đo: các lớp luôn phủ kín khung ở mọi vị trí chuột/cuộn.
- Chủ web muốn kiểu "nhân vật thở": bỏ bồng bềnh, lớp tướng (bọc trong `.fgw`, gốc biến đổi ở mép dưới khung) phồng nhẹ scale(1.004, 1.013) chu kỳ 4,6s, hít nhanh thở chậm, chỉ slide đang hiện. Đầu/vai nhích lên ~5–7px, chân gần như đứng yên.
- Chủ web muốn "cử động toàn thân": thay thở CSS bằng WebGL (`ALIVE`, một canvas dùng chung gắn vào slide đang hiện) uốn lớp tướng trong shader: thở 1,2% chiều cao từ mép dưới, lắc người 10px (phần trên lắc nhiều hơn, chu kỳ ~8,8s), tóc/áo choàng/mép bóng lay 7px theo sóng dựa trên `c/<key>-flex.webp` (khoảng cách tới mép bóng; mép khung ảnh không tính). Điện thoại ~30 hình/giây, dừng khi sân khấu khuất hoặc tab ẩn; mất WebGL thì quay về thở CSS.
- Chủ web gửi clip TikTok kiểu live wallpaper và bảo bỏ hết kiểu trước (tách lớp, rê chuột, thở, lắc người). Đã xoá `c/`, `tools/cutout/`. Làm mới: WebGL vẽ lại ảnh bìa, flow map `a/<key>.webp` (`tools/anim/make.py`: hướng theo nét vẽ, toả ra khỏi thân + đi lên; dải sát mép trong bóng tướng + quầng ngoài chảy, mặt/da/thân giữa/nền xa đứng yên), lửa năng lượng dạng dải mảnh (nhiễu gờ uốn miền) màu của đường trong kênh B, lấp lánh chỗ sáng, 110 hạt sáng (điện thoại 50). Giữ thu/trôi khi cuộn (áp chung cho ảnh và canvas).
- 18/10/2026: chủ web thử ảnh nổi khối, nhân vật thở, cử động toàn thân, ảnh động kiểu live wallpaper rồi bảo bỏ hết, quay về ảnh tĩnh (giữ ảnh nét s2/ và sân khấu tràn mép). **Đã chốt: không làm lại các hiệu ứng động cho ảnh tướng trừ khi chủ web yêu cầu.**
- Chủ web muốn ảnh sân khấu nét nhất có thể, "như thật kiểu Bugatti". Nguồn chính thức không có bản lớn hơn (Garena Học viện: 1280–1386px, vài skin 1920) → thêm `s3/` = Real-ESRGAN x2plus phóng ×2 từ s2/ (2772px, WebP q82 ~100–190 kB, xoá vệt nén), chỉ sân khấu dùng qua srcset (`S3_KEYS`). Đã so: anime_6B làm mịn quá, x2plus giữ chất vẽ.
- Đổi sang phong cách Bugatti 2026 (đã xem bugatti.com): font phụ JetBrains Mono (có tiếng Việt) cho nhãn, nút, tab; nút/thẻ lọc/nhãn dạng viên thuốc; ảnh chân dung bo 8px, bảng chi tiết bo 12px; logo giữa thanh trên (máy tính); tiêu đề mục, hộp, chú giải hiện từ mờ → nét; chữ sân khấu hiện từ mờ. Gộp ở khối CSS cuối `<style>` ("Phong cách Bugatti 2026").
- UX học từ bugatti.com: nút MENU góc trái (điện thoại: MENU trái, logo giữa, nút sáng/tối phải), bảng menu trượt từ trái, nền sau mờ; trong menu có mục trên trang và 5 thẻ ảnh lớn tướng đứng đầu mỗi đường (bấm mở bảng chi tiết); Esc/bấm nền để đóng, giữ focus trong menu. Hàng tab đường trên sân khấu thành kính mờ (như bảng chú thích của Bugatti).
- 18/10/2026: sau vài lần thử, chủ web chốt: cuộn trôi + dừng lại ở thông tin quan trọng (đầu trang, sân khấu, đầu bảng tier, mục Cách xếp và nguồn), không ghim sân khấu đổi tướng theo cuộn; sân khấu giữ trình chiếu tự chuyển 7 giây.
- Cuộn trôi kiểu Bugatti/Lenis (chủ web yêu cầu): máy tính có chuột, lăn chuột thì trang trôi tới vị trí mới rồi chậm dần (hàm `glide`, nội suy theo thời gian ~0,7s); điện thoại/cảm ứng/giảm chuyển động dùng cuộn gốc; vùng tự cuộn bên trong (bảng chi tiết, menu, bộ lọc) cuộn riêng; Ctrl+lăn vẫn phóng to; phím/kéo thanh cuộn huỷ hoạt ảnh.
- Cuộn trôi có điểm dừng (hàm `glide`): máy tính có chuột lăn qua điểm dừng thì dừng hẳn ở đó, đứng yên ~0,45s (lăn tiếp trong lúc dừng bị bỏ qua), rồi mới đi tiếp; giữa các điểm trôi tự do. Cảm ứng: dừng tay trong ~20% chiều cao màn quanh điểm dừng thì hút vào nhẹ.
- Điểm dừng khi cuộn bị chê khựng → bỏ khoá cứng 0,45s: tới điểm dừng thì trôi êm vào (nội suy 7,5%/khung ~0,8s), lăn tiếp chỉ nhún nhẹ (12% lượng lăn, như có lực cản), lăn tổng ~260px mới vượt qua, ngừng lăn thì trôi về đúng điểm.
- Chủ web: dừng hơi lâu, khó cuộn đi → ngưỡng vượt 260→90px (~1 nấc chuột), nhún 25%, trôi nhanh hơn (11%/khung ~0,55s).
- Zalo (Android): thanh dính (Meta/Tìm/Lọc + hàng đường) dính cách mép trên một khoảng, nội dung lộ phía trên → do trình duyệt trong Zalo báo `safe-area-inset-top` khác 0. Giờ chỉ dùng vùng an toàn phía trên khi web được cài như ứng dụng (`display-mode: standalone`, biến `--sat`); trình duyệt thường và trong app dính sát mép 0.

## 2026-10-24 (việc định kỳ Thứ Bảy)
- Sửa tương phản nhãn tier ("Tier S · Rất mạnh") trong bảng chi tiết: chữ màu tier trên nền nhuộm 14% chỉ đạt 3,6–4,2:1 ở giao diện sáng
  (S, A, B, D) và 4,37:1 với tier D ở giao diện tối. Nay chữ pha 70% màu tier + 30% màu chữ chính (`.tag.tt`, biến `--tg`): giữ sắc màu tier,
  đạt ≥ 4,5:1 ở cả 10 trường hợp. Nhìn gần như cũ, chỉ đậm hơn một chút.
- Link "trang Học viện của Garena" cuối Bộ chiêu thức: vùng chạm 15px → 27px (padding dọc trên chữ nội dòng, dòng chữ không xê dịch).
- Máy tính (≥ 720px): tên đồ trong build 12,5px → 13,5px cho dễ đọc. Đã quét 146 bảng chi tiết: không tên đồ nào bị cắt bởi giới hạn 2 dòng.
- Kiểm tra: 1440/390/360, sáng/tối; 146 bảng chi tiết mở không lỗi (build + Bộ chiêu thức), 5 slide, không tràn ngang, không ảnh 404,
  không vi phạm CSP. axe-core 4.10: trang chính sạch, bảng chi tiết hết lỗi color-contrast (trước có ở giao diện sáng). So ảnh trước/sau:
  chỉ khác ở nhãn tier, tên đồ (máy tính), còn lại là nhiễu chuyển động.
- Ghi chú môi trường kiểm tra: ảnh chiêu Garena, font Google, GA bị chặn trong máy kiểm tra (hiện chữ cái đầu thay ảnh chiêu) — bình thường.
- Ý tưởng để lần sau:
  - Cột Tà Thần dài hơn hẳn các cột khác trên máy tính, xem có cách đỡ trống ở cột ngắn.
  - Danh sách nguồn trong mục Cách xếp và nguồn: link cao 17px trên máy tính (điện thoại đã đủ), có thể nới khoảng cách dòng.
  - Tên tướng trong danh sách "Thay đổi theo bản" trên máy tính cao 18px; đủ chuẩn 24px nhờ khoảng cách, chỉ cân nhắc nếu thấy khó bấm.
- Chrome Android "Tự động làm tối trang web" (auto dark) đảo màu cả trang: đầu trang đen thành kem, nút sáng thành tối, vùng số liệu thành trắng. Thêm `<meta name="color-scheme" content="dark light only">` và `color-scheme: only dark / only light` ở :root (index, 404) để trình duyệt không tự đảo màu; web tự lo giao diện sáng/tối.
- Chrome Android (máy thật của chủ web): khi tải/cuộn, vùng số liệu đầu trang và cả đầu trang thành ô trắng, thiên hà phát sáng xanh trên nền trắng = Chrome chưa kịp vẽ lớp (thiếu bộ nhớ đồ hoạ). Sửa: nền đặc #000 dưới gradient đầu trang và khối số liệu (ô chưa vẽ sẽ đen chứ không trắng); điện thoại bỏ will-change thường trực, bỏ kính mờ ở tab sân khấu, không dịch khối số liệu khi cuộn, không tải ảnh s3 2772px (giải nén ~19 MB/tấm) mà dùng s2.
- Bản quay màn hình 25/10 (Chrome Android): (1) khối xanh đặc thay cho tiêu đề "Bảng tier theo đường" khi cuộn = hoạt ảnh filter:blur; (2) khoảng đen trống trước tiêu đề mục khi cuộn nhanh = hiện từ mờ 1,3s; (3) thẻ Marja trong menu đen lúc mở = ảnh tải lười, dựng lại mỗi lần mở; (4) bấm TikTok mở tab mới rồi app TikTok vào trang Đề xuất, không vào kênh. Sửa: điện thoại bỏ mọi hiệu ứng mờ (filter/backdrop-filter ở menu, nút bảng chi tiết), hiện mục nhanh 0,45s không mờ, tiêu đề đầu trang hiện dần thay vì giãn chữ; menu dựng thẻ một lần, ảnh tải sớm (khi chạm nút hoặc sau 4s); link TikTok trên màn cảm ứng mở ngay trong tab để Android chuyển thẳng sang app.
- Tự rà lỗi điện thoại 25/10: màn 320px nút sáng/tối bị đẩy ra ngoài mép (thu chữ logo ≤380px); "Bộ lọc" xuống 2 dòng; xoay ngang: chữ điều hướng xuống dòng (ẩn ở ≤1040px, đã có MENU), sân khấu cao đúng màn; máy cảm ứng ô tìm 16px để iPhone không tự phóng to; fitNames chỉ chạy khi đổi chiều ngang (thanh địa chỉ ẩn/hiện khi cuộn cũng phát resize, gây giật). Thử: 4 máy × sáng/tối OK, 320px, 844×390 ngang, 768 máy tính bảng.
- Menu trên điện thoại: bấm mục thì nhảy về đầu trang. Nguyên nhân: khoá cuộn bằng overflow:hidden trên html (Chrome Android đặt lại vị trí) và trả focus về nút MENU ở đầu trang khi đóng (trình duyệt cuộn tới nút). Sửa: khoá cuộn bằng body position:fixed giữ nguyên vị trí, focus({preventScroll:true}), mục trong menu tự cuộn tới đúng tiêu đề (trừ chiều cao thanh dính), tắt hút điểm dừng 2s sau khi nhảy.
- Giữ chân người xem (theo GA: ~6% quay lại, 51% mở bảng chi tiết, Google + ChatGPT là nguồn chính): dải "Theo bản 15/10 · 3 tăng · 2 giảm…" ở đầu trang (bấm tới danh sách thay đổi); "Xem gần đây" trên bảng tier (lưu máy người xem, hiện khi đã xem ≥2 tướng); nút "Tiếp theo" cuối bảng chi tiết; mời thêm vào màn hình chính sau 3 tướng (Android nút cài, iPhone hướng dẫn, tắt thì 14 ngày); ảnh tier list có địa chỉ web to + mã QR (utm anh_tier_list); mục Hỏi nhanh (FAQ) + 146 trang riêng từng tướng + sitemap cho Google (tools/seo/build.js). Cuộn tới mục (goTo) tự chỉnh lại khi bố cục phía trên đổi lúc đang cuộn.
- Chrome Android: chuyển đường thì thẻ tướng thành ô đen/tím (ảnh không vẽ, lớp gradient vẽ sai màu) = View Transition chụp mọi thẻ thành lớp đồ hoạ, máy thiếu bộ nhớ. Tắt View Transition trên điện thoại và máy cảm ứng (`vtOn`), máy tính giữ nguyên.
- Vẫn ô đen/tím ở thẻ tướng (cả trình duyệt khác) sau khi tắt View Transition. Giảm tiếp trên điện thoại: bỏ content-visibility:auto ở hàng tier (Chrome có lỗi ảnh trong vùng bỏ qua vẽ hiện đen), bỏ transform 3D thị sai trên ảnh 5 slide sân khấu (lần tối ưu 25/10 ghi transform lên cả 5 ảnh lớn → giữ 5 lớp đồ hoạ lớn), bỏ lớp gradient ::after và transition ở ảnh chân dung, menu không tải sẵn ảnh sau 4s. Chưa tái hiện được trên giả lập; chờ chủ web thử máy thật.
- Tối ưu điện thoại 26/10: nút Quay lại (Android) đóng bảng chi tiết / menu / bộ lọc thay vì rời web (BACK + pushState; link riêng #tuong- lúc mở trang cũng vậy; history.scrollRestoration=manual); gõ tìm tướng không có ở đường đang xem thì tự chuyển sang đường có kết quả; thiên hà trên điện thoại vẽ ~30 hình/giây, độ phân giải ≤1,25×, dừng hẳn khi khuất. Đo (CPU chậm 4×): TBT 595 → 434 ms, mở bảng chi tiết 939 → 613 ms.
- Hàng tab sân khấu bỏ kính mờ (máy tính lag khi cuộn qua sân khấu), dùng nền chuyển đen đặc hơn.

## 2026-10-26 (làm tay theo yêu cầu chủ web: dấu lên/xuống bậc kiểu Prydwen)
- Ảnh tướng: thay nhãn chữ cũ bằng cột ô vuông 20px góc phải trên (giống prydwen.gg/star-rail/tier-list): lên bậc / xuống bậc (mũi tên, ô đặc) tách khỏi tăng / giảm sức mạnh (dấu + / −, ô tối).
- Mốc so sánh: tier ngày 17/10 (`PREV_T` trong data.js, tạo bằng `tools/tiers/snapshot.js`). 13 ô lên bậc, 9 ô xuống bậc.
- Thêm danh sách "Đổi bậc so với ngày 17/10" dưới mục thay đổi bản; bộ lọc có thêm "Lên bậc"/"Xuống bậc"; bảng chi tiết ghi "Lên bậc · B → A"; ảnh tải về cũng có dấu; trang riêng từng tướng ghi lên/xuống bậc.

## 2026-10-27 (làm tay theo yêu cầu chủ web: làm đẹp icon)
- Dấu trên ảnh tướng: đổi mũi tên khối sang chữ V nét mảnh, hai chữ V khi đổi từ 2 bậc (ví dụ Rourke B → D); ô nổi cách mép 3px, bo 5px, màu theo bảng màu web (#5fd398 / #ff7466 / vàng tier S); MỚI dùng chữ JetBrains Mono.
- Biểu tượng lớp tướng vẽ lại thành bộ nét mảnh; ô lớp ở góc trái cùng kiểu ô với dấu bên phải. Biểu tượng Trợ thủ đổi từ dấu + sang trái tim.
- Icon giao diện (tìm, lọc, tải ảnh, chia sẻ, sáng/tối, dừng/chạy, đóng menu, lên đầu trang, nút ‹ › × trong bảng chi tiết, mũi tên "Tiếp theo") chuyển về cùng một bộ nét 1,6.
- Danh sách thay đổi bản và thẻ trong bảng chi tiết dùng chung ô dấu với ảnh tướng; ảnh tải về vẽ dấu y như web.

## 2026-10-27 (làm tay theo yêu cầu chủ web: học các web thống kê lớn)
- Tham khảo OP.GG, U.GG, Lolalytics, Mobalytics, Prydwen. Điểm chung web mình còn thiếu: bảng số liệu sắp xếp được theo cột, có số chênh lệch so với kỳ trước, ngưỡng số trận tối thiểu cho tỉ lệ thắng.
- Thêm chế độ "Số liệu" (nút thứ ba cạnh Meta / Tự xếp): mỗi tướng một dòng với Thắng / Chọn / Cấm / Có mặt / Trận ở ĐTDV, số nhỏ bên dưới là chênh lệch so với mùa trước; bấm tên cột để sắp xếp (mặc định Có mặt); tướng dưới 10 trận chữ xám và xếp sau khi sắp theo tỉ lệ thắng; dùng chung bộ lọc đường, lớp, thay đổi, tìm kiếm; bấm dòng mở bảng chi tiết. Hàng tiêu đề bảng dính dưới thanh lọc.
- Điện thoại ≤480px: nút Lọc chỉ còn biểu tượng (44×44) để ô tìm đủ rộng; ≤374px bảng số liệu ẩn ảnh đại diện cho vừa 4 cột.
- Sửa lỗi cũ: gõ tên tướng rồi Enter, bảng chi tiết mở ra rồi đóng ngay (Enter "bấm" luôn nút × vừa được focus).
- Không làm: "Khắc chế" (weak against) như OP.GG vì chưa có nguồn số liệu đối đầu.

## 2026-10-30 (làm tay: chủ web muốn dấu tăng/giảm sức mạnh dễ nhận hơn)
- Dấu sức mạnh trước là ô tối có dấu +/−/± nét mảnh, trông giống ô lớp tướng bên trái nên khó nhận. Nay là **hình tròn đặc màu** + mũi tên có thân nét đậm:
  xanh ↑ tăng, đỏ ↓ giảm, vàng cam ⇅ điều chỉnh. Dấu bậc giữ **ô vuông chữ V** (khác cả hình lẫn nét). Trên ảnh tướng có viền tối mỏng để nổi trên ảnh sáng.
- Ảnh tải về vẽ giống hệt (drawMarks). Mục "Ký hiệu trên thẻ" trong Cách đọc bảng dùng đúng dấu thật, thêm dòng lên/xuống bậc.
- Cùng ngày, chủ web muốn "hiện đại, hợp vibe web hơn": đổi mọi dấu (bậc, sức mạnh, MỚI) sang kiểu **kính tối phát sáng** cùng họ với ô lớp tướng —
  nền tối mờ có sắc màu từ trên xuống, viền mảnh + nét cùng màu, quầng sáng nhẹ. Giữ quy ước hình: bậc = ô vuông chữ V, sức mạnh = tròn mũi tên, MỚI = viên thuốc.
  Ngoài ảnh tướng ở nền sáng: nền màu nhạt + nét đậm màu (`--mcd`) cho đủ tương phản. Ảnh tải về vẽ giống hệt (`MKC` trong drawMarks).

## 2026-10-30 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, thao tác chạm: iPhone 13, iPhone SE, Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối. Các bước: tải trang, menu (mở, đóng ×, bấm từng mục từ đầu/giữa/cuối trang),
  sân khấu (đổi tab, vuốt, Xem chi tiết), thanh dính + hàng đường, chọn đường, tìm có/không kết quả, bộ lọc (kể cả đường không có tướng khớp), bảng chi tiết (build, hộp thông tin món đồ, Bộ chiêu thức, đóng),
  link `#tuong-zata-mid`, Tự xếp (chọn + đặt hàng, thanh báo), Số liệu, đổi sáng/tối, chân trang. Không lỗi JS, không ảnh 404, không tràn ngang, menu tới đúng mục (không nhảy về đầu trang), ảnh thẻ menu tải đủ.
- Sửa: **ô tìm trên điện thoại quá hẹp** (320px: 42px, gõ vào không thấy chữ, chỉ thấy nút ×; 360–390px: 82–96px, tên dài như Eland'orr bị cắt). Nay khi đang gõ (≤480px) tạm ẩn Meta/Tự xếp/Số liệu, ô tìm giãn hết hàng (232–320px); bỏ focus thì hàng chế độ hiện lại. Chiều cao thanh dính không đổi.
- Sửa: **điện thoại xoay ngang** (rộng 844px) trước đây dùng kiểu máy tính nên còn những thứ đã bỏ trên điện thoại vì gây màn trắng/xanh ở Chrome Android: kính mờ (menu, nút bảng chi tiết), hiệu ứng hiện từ mờ `filter:blur` ở tiêu đề mục,
  `will-change` thường trực ở 5 ảnh sân khấu, và ảnh sân khấu s3/ 2772px (sizes 1040px × DPR 3). Nay áp các quy tắc điện thoại cho `(pointer:coarse) and (max-height:500px)`; ảnh s3 không dùng trên điện thoại (`PHONE` trong app.js: màn cảm ứng, cạnh ngắn ≤500px), máy tính bảng và máy tính giữ nguyên.
- Vùng chạm trên màn cảm ứng: nút chia sẻ/‹ ›/× trong bảng chi tiết khi xoay ngang 38 → 44px; phép bổ trợ trong build 36 → 40px; mục trong menu 38 → 42px. Ẩn phím tắt "/" ở ô tìm và chữ "Trên máy tính, rê chuột…" khi xoay ngang.
- Hiệu năng (measure.js, 3 lần, đo bản cũ/mới cùng lúc): điện thoại TBT 412 → 429 ms, mở bảng chi tiết 581 → 569 ms, LCP 580 → 600 ms (dao động); máy tính không đổi đáng kể. Không thêm yêu cầu tải.
- Kiểm 1440/390 sáng/tối: 5 slide, bảng có thẻ (147/38), không tràn ngang, không lỗi JS.
- Không tự kiểm được: chữ "SỐ LIỆU" dấu tách rời trong ảnh chụp là do máy kiểm tra không tải được font Google (JetBrains Mono), máy thật bình thường. Cần chủ web thử máy thật: gõ tìm trên điện thoại (hàng Meta/Tự xếp/Số liệu ẩn tạm khi gõ),
  xoay ngang Chrome Android (còn màn trắng/xanh không), trình duyệt trong Zalo/Messenger/TikTok.
- Ý tưởng để lần sau: xoay ngang, bảng chi tiết cao ~310px nên ảnh bìa chiếm gần hết, phải cuộn trong bảng mới thấy build — cân nhắc thu ảnh bìa khi màn thấp.

## 2026-10-31 (việc định kỳ Thứ Bảy)
- Rà 1440/390/360 sáng/tối + điện thoại xoay ngang 844×390: đầu trang, sân khấu, bảng tier, bảng chi tiết (build), bộ lọc, tìm có/không kết quả, Tự xếp, Số liệu, Cách xếp và nguồn. axe-core 4.10: trang chính và bảng chi tiết không lỗi.
- Sửa: **bảng chi tiết khi điện thoại xoay ngang** (ý tưởng để dành từ 30/10): ảnh bìa 16/7 cao ~330px chiếm gần hết khung 350px, chỉ thấy ảnh + tên, phải cuộn mới thấy tier/build.
  Nay khi màn thấp (max-height:500px, nằm ngang) ảnh bìa cao clamp(120px, 38vh, 170px), lề ngoài 20 → 8px: mở ra thấy ngay tên, nhãn tier/đường/lớp và hàng đồ build. Chỉ CSS, máy tính và điện thoại dọc không đổi.
- Sửa: link trong danh sách Nguồn (mục Cách xếp và nguồn) trên máy tính cao 17px → 28px (inline-block + padding 3px, dòng chữ gần như không xê dịch). Điện thoại đã có padding riêng từ trước.
- Kiểm tra: 1440/390 sáng/tối: 5 slide, 147/38 thẻ, mở 147 bảng chi tiết không lỗi, không lỗi JS/CSP, không ảnh 404, không tràn ngang. So ảnh trước/sau: chỉ khác ở bảng chi tiết xoay ngang; đầu trang khác do thiên hà chuyển động.
- Không sửa JS nên không đổi `?v=`.
- Ý tưởng để lần sau:
  - Điện thoại xoay ngang (≥720px) dùng bộ lọc dạng hàng chip của máy tính, cao ~240px: khi gõ tìm, bàn phím che nửa màn nên không thấy kết quả. Cân nhắc dùng nút Lọc + tấm trượt như điện thoại dọc cho `(pointer:coarse) and (max-height:500px)`.
  - Mục lục tên tướng trong Hỏi nhanh: tên ngắn như "Qi" rộng 19px (đủ chuẩn nhờ khoảng cách " · ", chỉ cân nhắc).

## 2026-11-06 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, chạm/vuốt bằng sự kiện cảm ứng thật (CDP touch): iPhone 13, iPhone SE, Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối. Các bước: tải trang, thiên hà, menu (mở, đóng ×, bấm từng mục từ đầu/giữa/cuối trang, ảnh thẻ menu),
  sân khấu (đổi tab, vuốt ngang, Xem chi tiết, nút Quay lại), thanh dính + hàng đường (sát mép trên), chọn 5 đường, tìm có/không kết quả, bộ lọc, bảng chi tiết (build, hộp thông tin món đồ, Bộ chiêu thức, nút Gửi tướng, đóng ×),
  link `#tuong-zata-mid`, Tự xếp (chọn tướng, đặt hàng, thanh báo), Số liệu, tải ảnh tier list, chia sẻ, TikTok, nút lên đầu trang (hiện khi vuốt ngược lên), vuốt qua các điểm dừng từ đầu tới cuối (không bị kéo ngược), đổi sáng/tối.
  Không lỗi JS, không ảnh 404, không tràn ngang, không chữ bị cắt, menu tới đúng mục, điện thoại không tải ảnh s3/.
- Sửa: **thông báo nhỏ (toast) xuống 2 dòng** dù chữ ngắn ("Lorion → tier S", "Đã đưa hết về Chưa xếp", "Đã lấy lại bảng Meta"…): hộp đặt `left:50%` nên trình duyệt chỉ cho rộng tối đa nửa màn (160px ở màn 320, 195px ở iPhone 13).
  Nay `width:max-content; max-width:calc(100vw - 32px)`: mọi thông báo một dòng (cao 52 → 38px), chữ dài (link khi không sao chép được) tự xuống dòng trong màn.
- Sửa vùng chạm trên màn cảm ứng: 5 mục "Tra cứu" trong menu 36 → 42px (cùng cỡ các mục khác); link nguồn build "AOV-Builds · server Việt" trong bảng chi tiết 32 → 40px (margin âm nên dòng tiêu đề build không cao thêm). Chỉ CSS, máy tính không đổi.
- Hiệu năng (measure.js, 3 lần): điện thoại LCP 472 ms, TBT 171 ms, bảng có thẻ 1264 ms, mở bảng chi tiết 308 ms, 82 kB / 5 yêu cầu tới lúc bảng hiện (không đổi); máy tính LCP 116 ms. Môi trường đo hôm nay nhanh hơn tuần trước, không so trực tiếp.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 147/38 thẻ, 147 bảng chi tiết, không tràn ngang). Không sửa JS nên không đổi `?v=`.
- Không phải lỗi (đừng sửa): menu trên điện thoại phủ kín màn nên không có nền để bấm đóng (đóng bằng × hoặc nút Quay lại); hàng Meta/Tìm/Lọc ẩn khi cuộn xuống trong bảng, chỉ còn hàng đường dính sát mép trên (đã chốt từ trước);
  chạm vùng tối phía trên bảng chi tiết thì đóng cả bảng (đúng kiểu tấm trượt); tên ngắn trong mục lục Hỏi nhanh (Qi, Ata…) rộng 19–40px nhưng cao 44–50px.
- Cần chủ web thử máy thật: Zalo, Messenger, app TikTok (trình duyệt trong app), Chrome Android còn màn trắng/xanh không; thông báo nhỏ khi đặt tướng ở Tự xếp giờ nằm một dòng.
- Ghi chú cho lần sau: `Input.synthesizeScrollGesture` của CDP không cuộn được trang trong Playwright giả lập điện thoại; dùng chuỗi `Input.dispatchTouchEvent` (touchStart → nhiều touchMove → touchEnd) mới cuộn và kích hoạt hút điểm dừng như người thật.

## 2026-11-07 (việc định kỳ Thứ Bảy)
- Rà 1440/390/360 sáng/tối + xoay ngang 844×390: đầu trang, sân khấu, bảng tier, bảng chi tiết (build), bộ lọc điện thoại, tìm có/không kết quả, Tự xếp, Số liệu, Cách xếp và nguồn. axe-core 4.10: trang chính và bảng chi tiết không lỗi; không tràn ngang.
- Sửa: **mục Cách xếp và nguồn trên điện thoại**, dòng đầu "Công thức đầy đủ…: trang Phương pháp." bị vỡ: link nhảy xuống dòng riêng, dấu chấm rơi xuống dòng thứ ba (cao 112px).
  Nguyên nhân: quy tắc nới vùng chạm `.box li>a:only-child{display:block}` dành cho danh sách nguồn, nhưng `:only-child` không tính chữ thường nên link nằm giữa câu cũng khớp.
  Nay link giữa câu gắn `class="inl"` (inline-block, padding 11px, margin âm: vẫn cao 44px nhưng nằm trong dòng). Thêm link giữa câu trong `.box li` sau này thì nhớ gắn `inl`.
- Sửa: **bảng Số liệu trên điện thoại**, tên cột "CẤM" và "CÓ MẶT ⌄" (cột sắp mặc định, có mũi tên) chỉ cách 4px nên đọc như một cụm "CẤM CÓ MẶT". Cột Có mặt rộng 19% (trước 15%) + đệm trái 12px: khoảng cách 4 → 14px (320–414px), tên tướng không xuống dòng thêm.
- Nhỏ: tiêu đề "Không có tướng nào khớp" chia dòng cân (`text-wrap:balance`), chú thích bảng Số liệu và lời gợi ý không để một chữ mồ côi (`text-wrap:pretty`; trình duyệt cũ bỏ qua).
- `smoke.js` thêm 2 điều kiện: tên cột Số liệu cách nhau ≥6px; link giữa câu trong mục Cách xếp không bị `display:block`. Đã thử trên bản cũ: báo đúng 2 lỗi.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 147/38 thẻ, mở 147 bảng chi tiết, không ảnh 404, không tràn ngang). So ảnh trước/sau: máy tính không đổi (khác biệt chỉ do hoạt ảnh). Chỉ CSS/HTML, không sửa JS nên không đổi `?v=`.
- Đã xem rồi để lại: điện thoại xoay ngang, chạm ô tìm thì bộ lọc dạng chip (cao 238px) nằm ngay dưới nên không thấy kết quả. Thử nghĩ ẩn bộ lọc khi ô tìm có focus, nhưng trên máy thật bàn phím che gần hết màn ngang nên lợi ích không rõ; vẫn để dành (cân nhắc tấm trượt như điện thoại dọc).
- Ý tưởng để lần sau:
  - Máy tính: nút lên đầu trang (cố định góc phải dưới) che số ở cột "Trận" của bảng Số liệu khi cuộn; cân nhắc chừa lề phải cho bảng hoặc dời nút khi ở chế độ Số liệu.
  - Cột Tà Thần dài hơn hẳn các cột khác trên máy tính (còn từ trước).

## 07/11/2026 (chủ web báo lỗi)
- Sửa: trên máy tính thẻ tướng rộng theo tên (`width:auto`), nên tên dài như "Wonder Woman" (ô Rừng mới thêm) làm thẻ rộng ra và đẩy thẻ cạnh nó (Yan) lệch khỏi cột. Nay `.card{width:var(--sz)}` ở mọi cỡ màn, tên dài (>10 ký tự, lớp `.ln`) thu chữ 11px, vẫn không xuống dòng (giữ mục Đã chốt); có `text-overflow:ellipsis` phòng tên dài hơn nữa. Đo 1440/1100/800/390: mọi thẻ cùng một độ rộng, không tên nào bị cắt.
- Rà lại toàn bộ kiểu lỗi này (07/11, chủ web yêu cầu "check lại hết các lỗi tương tự"): đo 14 cỡ màn 320–1920px, sáng/tối, từng tab đường trên điện thoại, cả 180 thẻ: độ rộng/độ cao thẻ, tên bị cắt hoặc xuống dòng, thẻ chồng nhau hoặc ra ngoài ô, cột thẳng hàng, nhãn tier, tiêu đề đường, tràn ngang; thêm chế độ Tìm, Số liệu, Tự xếp, menu, bộ lọc, Giới thiệu, bảng chi tiết Wonder Woman/Điêu Thuyền; và 199 trang trong sitemap ở 320/390/768/1440 (tràn ngang, chữ bị cắt). Đối chiếu dữ liệu: tier mọi ô có khoá `tướng-đường` trong `SRC.rm` đúng quy tắc lùi một bậc (chỉ lệch ở `aoi-jg` và `gildur-mid`, đều là chủ web chốt).
- Sửa (chỉ màn ≤350px): "Wonder Woman" bị cắt thành "Wonder Wo…" ở 320px → chữ tên dài tính theo bề rộng thẻ `(--sz + 8px) / 7.9` (≈8,7px ở 320px); nhãn tier C "Tình huống" (white-space:nowrap) tràn 7px ra mép cột nhãn → cho xuống dòng ở ≤350px. 320–360px đo lại: không tên bị cắt, nhãn không tràn.
- Sửa tiếp cùng ngày (chủ web hỏi "tại sao chưa sửa" ba chỗ đã ghi để dành):
  - Máy tính bảng dọc 720–999px: bảng không còn cuộn ngang. `--minw` do `app.js` đặt inline (944px) nên CSS ghi đè bằng `!important` trong khung 720–999px; cột nhãn tier 150 → 110px (ẩn dòng mô tả `.tl em`), ô và tiêu đề đường thu lề, chữ tiêu đề 11,5px. Cả 5 đường vừa khít, đo 720/768/800/834/900/999px: không thẻ nào ra ngoài màn, khung bảng không cuộn.
  - Màn dưới 320px (Galaxy Fold gập 280px): 2 thẻ mỗi hàng thay vì 3 (`--sz` chia 2); tab đường chữ 9,5px (trước bị "TÀ TH…", "TRỢ T…"); hàng Meta/Tự xếp/Số liệu/ô tìm/Lọc gọn lại (nút Lọc không còn đè ô tìm); bảng Số liệu thu chữ, ẩn biểu tượng nhỏ cạnh tên (`.st-m`) để vừa 248px (trước tràn tới 313px, cột "Có mặt %" bị cắt). 280/300/319px: không tên bị cắt, không tràn.
  - Chiều cao thẻ: `.card.ln .nm{line-height:16px}` (15px trên điện thoại) bằng dòng chữ của thẻ thường nên mọi thẻ cao bằng nhau ở mọi cỡ màn.
- Đã xem rồi để lại: ở 320px hàng Rừng, khung bảng rộng hơn khung nhìn 3px do hộp tên (rộng thẻ + 8px) của cột thứ 3 chạm lề; nằm trong lề trang 16px nên không thấy và không tràn trang. Nút tên tướng ở mục "Đổi bậc" có `scrollWidth` lớn hơn 8px (vùng bấm mở rộng), không phải chữ tràn.

## 11/11/2026 (chủ web yêu cầu thêm tỉ lệ thắng game rank)
- Chế độ Số liệu có nút chuyển nguồn "ĐTDV (giải) | Game rank" (dùng lại kiểu `.seg`, đặt trên dòng chú thích). Game rank: cột Thắng / Chọn / Cấm / Có mặt, bỏ cột Trận, không hiện số nhỏ so mùa trước, không có kiểu "mẫu nhỏ"; chú thích ghi nguồn LQMB GG, ngày đọc và "không nêu bậc rank, số trận, ngày cập nhật · không tính vào điểm tier". Cột Trận đang sắp xếp mà chuyển sang Game rank thì về sắp xếp theo Có mặt.
- Bảng chi tiết: hàng "Game rank" (Thắng · Chọn · Cấm) đặt SAU điểm tổng và dòng giải thích tier, có vạch ngăn riêng và dòng nhỏ ghi nguồn, để không bị hiểu là một phần của điểm. Không có thanh, vì không vào điểm.
- Đã xem ở 390px và 1440px; không tràn ngang.
- Cùng ngày, đổi nguồn Game rank từ LQMB GG sang số trong game Garena (chủ web quay video bảng Phân Bậc Tướng). Giao diện giữ nguyên; chú thích nay ghi "Garena, Đấu hạng (Tất cả) · ghi 11/11/2026 · số trong game, không ghi số trận · không tính vào điểm tier"; dòng Game rank trong bảng chi tiết hiện hai chữ số thập phân với dấu phẩy như trong game (54,63%), không còn link ngoài. Flowborn Rồng và Giữa có hai số riêng.
- Cùng ngày, chủ web yêu cầu "thêm một cột là xếp hạng của Garena": bảng Số liệu Game rank có cột **Garena** (T0–T4) đứng đầu các cột số, đúng thứ tự trong game (Bậc → Thắng → Chọn → Cấm); bấm tên cột để sắp (T0 trước, cùng bậc thì theo Thắng). Bảng chi tiết: "Bậc Garena T3 · Thắng … · Chọn … · Cấm …" (mỗi mục `nowrap` để xuống dòng theo mục, không tách "Cấm" khỏi số), dòng nhỏ ghi rõ bậc do Garena xếp, khác tier S–D. Chữ trong ô để màu thường (không tô màu để khỏi lẫn với màu tier S–D).
- Điện thoại: 5 cột số làm bảng tràn ngang 20px ở 390px (cột hero có độ rộng tối thiểu ~174px) nên ở Game rank ẩn cột "Có mặt" (số tự tính chọn + cấm, game không có), còn 4 cột như trong game; máy tính vẫn đủ 5 cột. Vào Game rank thì mặc định sắp theo Thắng giảm dần (đúng thứ tự trong game); về ĐTDV thì sắp theo Có mặt như cũ.
- `smoke.js`: bảng chi tiết nào cũng có "Bậc Garena T0–T4", cột Garena có đủ ô, Tamyn T3, sắp theo Garena không giảm bậc và T0 đứng đầu, ĐTDV không có cột Garena, không tràn ngang cả khi sắp theo Garena.
- Cùng ngày (11/11), chủ web yêu cầu tính cả số game rank vào điểm: bảng chi tiết bỏ hàng "Game rank" riêng có vạch ngăn, thay bằng thanh "Game rank" cùng kiểu các nguồn khác (giữa Rank cộng đồng và Điểm tổng; chữ "Bậc Garena T3 · Thắng · Chọn · Cấm" vẫn xuống dòng theo mục), dòng nhỏ nguồn đặt dưới điểm tổng và nói rõ thắng/chọn/cấm có tính vào điểm còn bậc T0–T4 thì không. Chú thích bảng Số liệu Game rank đổi theo. Ngày "Dữ liệu cập nhật" đổi 07/11 → 11/11.

## 2026-11-11 (rà toàn web theo yêu cầu chủ web)
- Đã quét 16 loại trang ở 390/1440 (không lỗi JS, không tràn ngang, không nút nhỏ hơn 24px, đủ h1/description) và axe-core 4 chế độ: chỉ còn `label-content-name-mismatch` (nhãn "Airi, hạng 2, tier S" so với chữ "02 Airi", không phải lỗi) và tương phản đo lúc đang mờ dần (báo nhầm).
- Trang tướng và trang đường ghi rõ tier chỉnh tay (câu trong đoạn mở đầu, nhãn "chỉnh tay" ở trang đường), vì 146/182 ô đang ghim nên điểm và tier hay lệch nhau.
- Mục Cách xếp và nguồn: hai danh sách dài "Chỉnh tay" (146 ô) và "Đường phụ" (52 ô) gập lại sau nút "Xem danh sách (N ô) +" (`details.nl`); trang chủ trên điện thoại ngắn đi ~930px (14.844 → 13.914px).

- 11/11/2026 21:22 chủ web: "không cần icon tăng giảm tier nữa chỉ chừa lại icon tăng giảm sức mạnh". Bỏ ô vuông chữ V lên/xuống bậc trên ảnh (cả ảnh tải về), danh sách "Đổi bậc", nút lọc Lên/Xuống bậc, hai dòng chú giải, câu "lên/xuống từ tier" ở trang tướng, trang đường, Phương pháp. Giữ dấu tròn tăng/giảm sức mạnh, điều chỉnh, tướng mới.

## 2026-11-13 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, thao tác chạm: iPhone 13, iPhone SE, Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối. Các bước: tải trang, thiên hà, menu (mở, đóng ×, bấm 3 mục từ đầu/giữa/cuối trang, ảnh thẻ menu), sân khấu (đổi tab, Xem chi tiết, nút Quay lại),
  thanh dính + hàng đường, chọn 5 đường, tìm có/không kết quả, bộ lọc, bảng chi tiết (`#tuong-zata-mid`, `#tuong-flowborn-ad`: build, hộp thông tin món đồ, thanh Game rank, khắc chế, bộ chiêu, đóng ×), Số liệu (ĐTDV và Game rank, sắp theo từng cột), Tự xếp, cuối trang, nút lên đầu trang, đổi sáng/tối.
  Không lỗi JS, không ảnh 404, không tràn ngang, menu tới đúng mục, ảnh menu và sân khấu tải đủ.
- Sửa: **nút "ĐTDV (giải) | Game rank"** (chế độ Số liệu, thêm 11/11) chỉ cao 14px theo dòng chữ, khó chạm trên điện thoại. Thêm lớp vô hình `::before` nới vùng chạm lên ~44px; bố cục, vạch gạch dưới và viền focus giữ nguyên chỗ (đo vị trí trước/sau ở 390 và 1440px: không xê dịch). (Thử padding + margin âm trước, nhưng viền focus to chùm lên dòng chú thích nên bỏ.)
- Sửa: **bảng Số liệu Game rank trên điện thoại**, tên cột "GARENA" và "THẮNG ⌄" (cột sắp mặc định) chỉ cách 2–5px nên đọc như một cụm (cùng kiểu lỗi "CẤM CÓ MẶT" đã sửa 07/11); khi sắp theo Chọn/Cấm thì "THẮNG" dính "CHỌN ⌄", "CHỌN" dính "CẤM ⌄".
  Bảng dùng bố cục tự động nên đổi `width:%` không có tác dụng; nay header cột Thắng (Game rank) chừa lề trái 12px, cột đang sắp (có mũi tên) chừa 8px (≤760px, trừ cột Có mặt đã có 12px). Đo 280–760px, cả hai nguồn, mọi cách sắp: cách nhau ≥6px, không tràn ngang, không tên tướng nào xuống dòng thêm.
- `smoke.js` thêm: nút ĐTDV / Game rank chạm được ≥40px chiều cao; tên cột Game rank không dính nhau và không tràn ngang khi sắp theo từng cột, ở cả 5 đường trên điện thoại (độ rộng cột đổi theo tên tướng mỗi đường). Đã thử trên bản cũ: báo đúng lỗi.
- Hiệu năng (measure.js, 3 lần): điện thoại LCP 516 ms, TBT 223 ms, bảng có thẻ 1439 ms, mở bảng chi tiết 413 ms, 91 kB / 5 yêu cầu tới lúc bảng hiện (85 kB ngày 08/11, tăng do số Game rank trong data.js); máy tính LCP 128 ms. Chỉ sửa CSS nên không đổi.
- Không sửa JS nên không đổi `?v=`.
- Đã xem rồi để lại:
  - Điện thoại xoay ngang, bấm "Cách xếp và nguồn" trong menu từ đầu trang: trang cao dần lên (7.954 → 15.506px) trong lúc cuộn mượt nên phải nhờ vòng chỉnh của `goTo` mất ~3 giây mới tới đúng chỗ (cuối cùng vẫn tới đúng). Điện thoại dọc tới trong ~1 giây.
  - Xoay ngang: nút lên đầu trang (góc phải dưới) che số cột "Có mặt" của bảng Số liệu khi cuộn (đã ghi ý tưởng từ 07/11 cho máy tính).
  - 280px (Galaxy Fold gập), ĐTDV: "CẤM" và "CÓ MẶT ⌄" cách 5px (từ trước, chỉ màn <320px).
- Cần chủ web thử máy thật: chạm nút "Game rank" ở chế độ Số liệu trên điện thoại; Zalo, Messenger, app TikTok (trình duyệt trong app); Chrome Android còn màn trắng/xanh không.

## 2026-11-14 (việc định kỳ Thứ Bảy)
- Rà 1440/390/360 sáng/tối: đầu trang, sân khấu, bảng tier, bảng chi tiết (`#tuong-zata-mid`: build, bộ chiêu, khắc chế), bộ lọc điện thoại, tìm có/không kết quả, Tự xếp, Số liệu (ĐTDV và Game rank), Cách xếp và nguồn. axe-core 4.10: trang chính và bảng chi tiết không lỗi; không lỗi JS/CSP, không tràn ngang.
- Sửa (ý tưởng để dành từ 07/11): **máy tính, nút lên đầu trang che số cột cuối bảng Số liệu** (ĐTDV: cột Trận; Game rank: cột Có mặt). Nút cố định góc phải dưới, ở 761–1440px nằm đè lên cột cuối (1440px: đè 20px).
  Nay ở >760px ô cột cuối (và nút tên cột) có `padding-right: max(4px, clamp(16px,3vw,32px) + 68px − max(20px,(100vw − 1320px)/2))` = chừa đúng phần nút lấn vào, cộng 8px dư cho thanh cuộn 15px của Chrome máy tính; màn ≥ ~1500px (lề đủ rộng) như cũ. Số luôn cách nút ≥16px ở 761–1920px, cả hai nguồn; không tràn ngang, tên tướng không xuống dòng. Điện thoại không đổi (nút chỉ hiện khi vuốt ngược lên, chừa 56px thì mất chỗ cho tên tướng).
- `smoke.js` thêm: ở 1440px chữ số cột cuối bảng Số liệu không nằm dưới nút lên đầu trang. Đã thử trên bản cũ: báo đúng lỗi (cách −20px).
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 182/45 thẻ, mở 182/182 bảng chi tiết, 384 ảnh, không tràn ngang). So ảnh trước/sau: chỉ cột cuối bảng Số liệu máy tính dịch trái. Chỉ CSS, không sửa JS nên không đổi `?v=`.
- Để dành:
  - Điện thoại: nút lên đầu trang (hiện khi vuốt ngược lên) vẫn che số cột Có mặt/Cấm của một dòng ở bảng Số liệu.
  - Xoay ngang: bộ lọc dạng chip che kết quả tìm khi bàn phím mở (từ 31/10).
  - Cột Tà Thần dài hơn hẳn các cột khác trên máy tính (từ trước).
- 14/11/2026: cuối bảng chi tiết thêm khối "Phụ kiện gợi ý" (nhãn "Liên kết tiếp thị", 2 món, câu giải thích hoa hồng), sau bộ chiêu và trước nút gửi bạn bè; không chen vào phần build hay điểm. Chủ web cho phép đặt, vì các chỗ cũ gần như không ai thấy.

## 2026-11-19 (làm tay theo yêu cầu chủ web)
- Làm lại bộ icon: 6 icon lớp tướng (`ICON` trong data.js) vẽ lại theo dáng Lucide, cùng lưới 24, nét 2 (chip 1,9, ô trên ảnh 2,2): khiên, kiếm chéo, dao găm (vẽ riêng), sao bốn cánh, tâm ngắm, trái tim. Kiếm chéo và dao găm cũ ở cỡ 12px trông như dấu X và vệt mờ.
- Dấu tăng/giảm/điều chỉnh (`MKD`/`mkS` trong app.js) chuyển sang lưới 24, mũi tên có thân kiểu Lucide, nét 3 (≈1,5px ở cỡ 12px). Bỏ nền gradient + quầng sáng neon: trên ảnh tướng nền tối đặc 82% pha màu 18%, viền màu 70%; ngoài ảnh nền màu 14% viền 50% (nền sáng 18%/80%, chữ màu đậm).
- Một thang cỡ: ô trên thẻ 20px (icon 12), bảng chi tiết 24px (icon 14), nhãn/số liệu 18px (icon 11), chip lọc và chú giải 20px (icon 12). Ô lớp tướng trên ảnh 19→20px, bo 6px, viền trắng 20%.
- MỚI: chữ đậm font thường 9px thay font đánh máy (dấu Ớ bị ép). Chấm màu đường trong chip 7→8px.
- Ảnh tier list tải về (`drawMarks` trong app.js) vẽ dấu theo kiểu mới: lưới 24, nền tối pha màu, không quầng sáng, MỚI chữ đậm font thường.
- Kiểm tra: ảnh trước/sau ở 1440 tối/sáng và 390, thử vẽ dấu trên canvas; all.sh đạt.

## 2026-11-19 tối (làm tay theo yêu cầu chủ web)
- Bảng chi tiết, phần build: ô có nhiều bộ (Aya Giữa, Aya Trợ thủ) hiện hai nút "Bộ 1 / Bộ 2" kiểu gạch chân như thanh chế độ (`.bld-tab`, hai nút chia đều chiều ngang, tên bộ dưới nhãn "Bộ N"), bên dưới là khung của bộ đang chọn: một dòng mô tả (`.bld-desc`), 6 món đồ, bảng ngọc, phép bổ trợ, phù hiệu. Chọn bằng chạm hoặc phím ←/→, đổi chỉ bằng ẩn/hiện (không dựng lại, không chuyển động mới ngoài gạch chân trượt 0,4s như `.seg`, tắt khi giảm chuyển động). Chọn tab thay vì xếp chồng hai bộ để bảng không dài gấp đôi trên điện thoại.
- Kiểm tra ảnh 390 và 1440: không tràn ngang, tên bộ không bị cắt.

## 2026-11-21 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, thao tác chạm: iPhone 13, iPhone SE, Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối. Các bước: tải trang, thiên hà, menu (mở, đóng ×, 3 mục "Nổi bật / Bảng tier / Cách xếp" từ đầu, giữa, cuối trang, ảnh thẻ menu), sân khấu (đổi tab, vuốt ngang, Xem chi tiết, nút Quay lại), thanh dính + hàng đường, chọn 5 đường, tìm có/không kết quả, bộ lọc, bảng chi tiết qua link (`#tuong-zata-mid`, `#tuong-aya-mid` có hai nút Bộ 1/Bộ 2 mới thêm 19/11, `#tuong-flowborn-ad`: cuộn hết bảng, hộp thông tin món đồ, đóng ×), Tự xếp (chọn tướng, chạm hàng tier để đặt, thanh báo, tải ảnh ra tệp), Số liệu, cuối trang, nút lên đầu trang, đổi sáng/tối.
  Không lỗi JS, không ảnh 404, không tràn ngang, không phần tử ra ngoài màn, không chữ bị cắt; menu tới đúng mục; thanh dính sát mép trên (khi vuốt xuống thanh Meta/Tìm ẩn lên, hàng đường dính ở 0); hộp thông tin món đồ nằm trong màn hình; nút Bộ 1/Bộ 2 của Aya chạm được (cao ≥40px) và không cắt tên bộ ở 320px.
- Sửa: **điện thoại xoay ngang, nút "Còn đi: <đường>" trong bảng chi tiết** (ví dụ Aya Giữa → "Trợ thủ · C") chỉ cao 30px: quy tắc `min-height:40px` chỉ nằm trong `@media (max-width:719px)`, mà xoay ngang rộng 844px. Thêm vào khối `@media (pointer:coarse)` (cạnh `.sp-b`). Đo lại: 40px ở cả dọc và ngang; máy tính không đổi.
- Hiệu năng (measure.js, 3 lần, lúc máy rảnh): điện thoại LCP 380 ms, TBT 97 ms, bảng có thẻ 991 ms, mở bảng chi tiết 222 ms, 94 kB / 5 yêu cầu tới lúc bảng hiện (92 kB ngày 15/11; +2 kB do build hai bộ của Aya và bộ icon mới); máy tính LCP 80 ms. Chỉ sửa CSS nên không đổi.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết). Không sửa JS nên không đổi `?v=`.
- Đã xem rồi để lại:
  - Menu điện thoại phủ kín màn hình nên không có "nền" để bấm đóng; đóng bằng × hoặc nút Quay lại (đúng thiết kế).
  - iPhone SE / 320px, bảng Số liệu: nút tên cột "CHỌN", "CẤM" rộng 36px (cao 44px), vẫn trên mức tối thiểu 24px; không nới vì sẽ lấn chỗ tên tướng.
  - Mở bảng chi tiết bằng link riêng (không qua chạm) thì nút × hiện viền focus vàng (do `focus()` khi chưa có thao tác nào); chỉ là viền, không che gì.
  - Điện thoại: nút lên đầu trang (hiện khi vuốt ngược lên) che vài chữ cuối đoạn văn ở góc phải dưới (như các tuần trước).
- Cần chủ web thử máy thật: xoay ngang mở một tướng có nhiều đường và chạm nút "Còn đi"; Zalo, Messenger, app TikTok (trình duyệt trong app); Chrome Android còn màn trắng/xanh không.

## 2026-11-21 (việc định kỳ Thứ Bảy)
- Rà 1440/390/360, sáng/tối: đầu trang, sân khấu, bảng tier, bảng chi tiết (`#tuong-zata-mid`, cuộn hết: build, Vì sao tier, khắc chế, bộ chiêu, phụ kiện), bộ lọc điện thoại, tìm có/không kết quả, Tự xếp, Số liệu (ĐTDV, Game rank), menu, Cách xếp và nguồn. axe-core 4.10: trang chính, bảng chi tiết, Số liệu, Tự xếp sạch; không lỗi JS/CSP, không tràn ngang; focus bàn phím thấy rõ ở mọi nút (thẻ tướng viền quanh ảnh).
- Sửa: **số thập phân viết lẫn dấu chấm và dấu phẩy**. Trong cùng bảng chi tiết, thanh Game rank ghi "Thắng 52,40%" (kiểu Việt, như trong game) nhưng ĐTDV ghi "Thắng 54.22%", điểm "4.46 / 5", ngọc "Công phép +4.2"; bảng Số liệu thì đã dùng dấu phẩy. Nay mọi số hiển thị dùng dấu phẩy: điểm ở sân khấu, hộp gợi ý khi trỏ chuột, bảng chi tiết (thanh ĐTDV, Mùa trước, RoV Pro League, Điểm tổng, dòng sàn ĐTDV, chỉ số ngọc); trang tướng (câu mở đầu, mục Vì sao, bảng ngọc), trang đường, trang Bảng ngọc. Hàm `dc` trong `app.js` và `build.js` chỉ đổi chữ lúc hiện, không đụng dữ liệu; "bản 1.64" của ROV META giữ nguyên (không đi qua `dc`). Quét 181 bảng chi tiết: không còn số dấu chấm ngoài "bản 1.64".
- Sửa: hai vùng `<nav>` cùng nhãn "Mục trên trang" (thanh trên máy tính và menu) khi mở menu (axe `landmark-unique`) → nav trong menu đổi nhãn thành "Menu".
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết, 385 ảnh). So ảnh trước/sau: chỉ khác chữ số (còn lại là nhiễu chuyển động). Đổi `?v=` cả ba script.
- Đã xem rồi để lại: axe báo tương phản `.band .r1` khi mở menu ở 1440 sáng (chữ viền trang trí, `aria-hidden`, báo nhầm); link "Xem tất cả phụ kiện" cao 15px trên máy tính nhưng nằm trong câu (được miễn cỡ vùng chạm).
- Để dành: mô tả món đồ/phù hiệu/phép (lấy từ avix-data) và ảnh tier list tải về vẫn có số dấu chấm ("1.5 giây"); điện thoại: nút lên đầu trang che vài chữ góc phải dưới khi vuốt ngược lên; cột Tà Thần dài hơn hẳn trên máy tính.

## 25/11/2026 — Trang Đoán tướng hôm nay
- Thêm `/doan-tuong/` (trò chơi mỗi ngày kiểu LoLdle) theo yêu cầu chủ web. Giữ phong cách web: tab chữ mono gạch chân, nút viên thuốc, ô nhập bo tròn cao 48px (vừa ngón tay), bảng ô màu xanh/cam/đỏ có chữ trắng và nhãn đọc màn hình (không chỉ dựa vào màu). Ô lật lần lượt 0,25 s, tắt khi bật giảm chuyển động. Đã xem ở 390px và 1440px: không tràn ngang.
- Trang chủ: thêm dải mỏng "Đoán tướng hôm nay" cùng kiểu dải Phụ kiện, đặt ngay trên nó.
- 22:30 cùng ngày, chủ web: "nhìn vào không biết mục nào như nào cả". Thay 3 tab chữ bằng 3 ô chế độ có hình minh hoạ (ô màu xanh/cam/đỏ; khung chiêu "?"; mảnh ảnh tướng của đề hôm qua), tên, mô tả một dòng, trạng thái hôm nay (Chưa chơi / Đang đoán / ✓ Đúng sau N lượt). Cổ điển có dải chân dung mờ với ô "?" viền vàng ở giữa (đúng rồi thì hiện chân dung đáp án) và một lượt đoán mẫu kèm chú giải màu khi chưa đoán lượt nào.
- 23:00 cùng ngày, chủ web gửi ảnh chụp trang bị vỡ kiểu (trình duyệt giữ page.css cũ vì tệp CSS không có `?v=`) và yêu cầu "thiết kế tựa như loldle". Làm lại theo bố cục LoLdle (không lấy hình hay tên của LoLdle): cột canh giữa, nền ảnh bìa tướng mờ dần, 3 biểu tượng chế độ tròn viền vàng, khung viền vàng, ô nhập + nút ▶ vàng, bảng ô vuông có tam giác mờ chỉ cao/thấp hơn, khung Chú thích màu, khung Chính xác!. Kiểu tách sang `assets/game.css`; page.css và game.css có `?v=`.
- 26/11/2026, chủ web: "tôi muốn đoán liên tục hoặc tạo ra chế độ đoán liên tục". Thêm công tắc viên thuốc "Đề hôm nay | Chơi liên tục" trên hàng biểu tượng chế độ; ở Chơi liên tục có dòng "Chuỗi đúng liên tiếp", nút chữ "Bỏ qua, xem đáp án", khung thắng có nút vàng "Tướng tiếp theo ▶" (tự lấy tiêu điểm để bấm Enter là sang tướng mới), bỏ qua thì khung viền đỏ "Đáp án là".
- 26/11 12:0x, chủ web đồng ý cho ảnh nền trang Đoán tướng tự đổi: 30 giây một lần, mờ dần 1,6 giây (chỉ opacity), không bao giờ là đáp án, dừng khi tab ẩn, tắt khi máy bật giảm chuyển động.
- 26/11 12:08, chủ web gửi góp ý (dạng nhận xét giao diện) rồi làm theo: tam giác Cao hơn/Thấp hơn đổi sang màu kem sáng (trước là đen mờ, khó phân biệt với ô Sai); khung "Chú thích màu" thành mục gập được có dấu "?" (mở sẵn khi chưa đoán, tự gập từ lượt đầu, bấm để mở lại) và phần giải thích tách 3 dòng; khung hướng dẫn và chú thích viền vàng mờ, ô nhập viền vàng sáng + phát sáng nhẹ (chỗ cần bấm nổi nhất); nút "Bỏ qua, xem đáp án" chỉ hiện sau lượt đoán đầu và phải bấm 2 lần (lần đầu hỏi lại, 4 giây tự huỷ); chữ hướng dẫn viết gọn, không tách "bí ẩn" (khoảng trắng không ngắt + text-wrap:pretty); tiêu đề trang thành "Đoán tướng Liên Quân", dòng nhỏ trên tiêu đề đổi theo kiểu chơi ("Đề hôm nay #N" / "Chơi liên tục"); chữ "Tier · Liên Quân" ở đầu trang có mũi tên ← để biết là nút về trang chủ (chỉ trang Đoán tướng).
- 26/11 12:13, góp ý bảng kết quả Đoán tướng: ô ảnh tướng cùng cỡ đúng như 7 ô chữ (64px, 43px trên điện thoại) và có tên tướng in nhỏ trên nền đen mờ ở đáy ảnh (điện thoại không di chuột xem tên được); ô Cao hơn/Thấp hơn có thêm mũi tên ▲/▼ trắng ngay dưới chữ, tam giác nền mờ hơn; cột "Năm ra mắt" ghi "Năm" trên điện thoại; khi bảng rộng hơn màn hình thì mép phải có vệt mờ báo còn cột; ô màu viền sáng mảnh rgba(255,255,255,.15). Đã có sẵn từ trước nên không đổi: lượt mới nhất ở trên cùng, ô lật lần lượt, chú thích màu tự gập từ lượt đầu.
- 26/11 12:17, góp ý danh sách gợi ý tên (Đoán tướng): ô nhập + danh sách đặt `z-index:50` để không bao giờ bị khung Chú thích màu bên dưới đè (Chromium thử không thấy đè, nhưng thêm cho chắc trên trình duyệt khác); di chuột chỉ đổi dòng đang chọn nên luôn chỉ một dòng sáng, Enter chốt đúng dòng đó (bỏ kiểu `:hover` riêng), dòng chọn có vạch vàng bên trái; thanh cuộn mảnh màu vàng mờ; chữ khớp với chữ đã gõ tô vàng (so không dấu). Tướng đã đoán vốn đã bị loại khỏi danh sách. `smoke.js` kiểm một dòng sáng, có tô chữ, danh sách không bị che.
- 26/11 13:13, chủ web: game Đoán tướng "hơi ẩn", muốn ngang hàng bảng tier. Trang chủ: nút "Chơi đoán tướng" viền trắng cạnh "Xem bảng tier" ở đầu trang (trên điện thoại hai nút chia đôi hàng, "Cách đọc bảng" xuống hàng dưới); link "Đoán tướng" màu vàng trên thanh đầu trang máy tính; mục lớn "Đoán tướng hôm nay" ngay sau bảng tier (3 thẻ cách chơi có vòng tròn biểu tượng vàng như trang game, trạng thái hôm nay "Chưa chơi / Đang đoán · N lượt / Đã đoán đúng sau N lượt" viền xanh, nút Chơi đề hôm nay + Chơi liên tục, đếm ngược); menu có nhóm Trò chơi chữ lớn; bỏ dải mỏng cũ ở cuối trang. Trang game: công tắc viên thuốc "Bảng tier | Đoán tướng" ở góc phải đầu trang.
- 26/11 13:19, chủ web: nút "Chơi đoán tướng" ở đầu trang "còn hơi thô" (góc vuông, viền trắng lệch kiểu hai nút bên cạnh). Đổi thành viên thuốc như hai nút kia, viền và chữ vàng nhạt, nền vàng rất mờ, phát sáng nhẹ, biểu tượng 4 ô (cùng biểu tượng Cổ điển của game) trước chữ.
- 26/11 13:21, chủ web: "thêm chuỗi trong cả chế độ ngày và vô tận". Huy hiệu bo tròn dưới hàng chế độ ở trang Đoán tướng: ngọn lửa (xám khi 0, cam phát sáng khi có chuỗi), số lớn, "ngày liên tiếp"/"tướng liên tiếp", "Kỷ lục N", dòng nhắc nhỏ ("đoán đúng đề hôm nay để giữ chuỗi", "đã giữ chuỗi hôm nay", "bỏ qua là về 0"). Dòng "Chuỗi đúng liên tiếp" cũ dưới ô nhập bỏ (trùng). Thẻ trang chủ thêm "· chuỗi N ngày".
- 26/11 13:30, chủ web gửi góp ý đầu trang trên điện thoại (4 ý): (1) tiêu đề không còn tách "Liên Quân" (`.nw` nowrap; máy hẹp thì ngắt META / LIÊN QUÂN); (2) cả đầu trang canh giữa một trục: thẻ "Bản 17/11", đoạn mô tả (text-wrap:balance), cụm nút; (3) nền tối mờ hình elip sau khối chữ để đoạn mô tả không bị hạt sáng làm chói; (4) "Xem bảng tier" + "Chơi đoán tướng" chung một hàng, "Cách đọc bảng" thành link chữ nhỏ gạch chân ở dưới (bớt ~50px, thiên hà còn chỗ chạm); máy ≤374px bỏ biểu tượng trong nút game cho vừa; `touch-action:pan-y` trên thiên hà và đầu trang để vuốt dọc luôn cuộn trang (chạm một cái vẫn khuấy hạt như trước). Máy tính không đổi. Lưu ý: CSS của mục Đoán tướng trang chủ trước đó lỡ nằm trong khối <style> nhỏ đầu tiên (khối chống nhúng iframe), đã dời vào khối CSS chính.
- 26/11 13:47, chủ web gửi góp ý đầu trang máy tính: (1) phụ đề "Trong chuyển động" tách khỏi dải hạt: khối tiêu đề lên ~18px (padding trên 6,5vh), thiên hà nhỏ đi ~12% (uZoom 0,95→0,84) và tâm hạ xuống (gOff −0,36→−0,42, --gy 71%), phụ đề có bóng tối mờ; (2) thanh trên đối xứng qua logo giữa (giữ "logo giữa" đã chốt): trái Menu, Nổi bật, Bảng tier · phải Đoán tướng (vàng), Cách xếp & nguồn, nút sáng/tối (`.hero-r1`); giữ nút Menu vì trong menu còn Tra cứu, Trò chơi, Mạnh nhất mỗi đường; (3) góc dưới trái: nền tối hình elip sau thẻ cập nhật + mô tả, thẻ cập nhật nền tối hơn và làm mờ phía sau (backdrop-filter CHỈ ở máy tính có chuột, không dùng trên màn cảm ứng vì Chrome Android thiếu bộ nhớ đồ hoạ), mô tả 38ch cân dòng; (4) "Khám phá": chữ sáng hơn, vạch dài 56px, chấm chạy màu vàng phát sáng (chuyển động vốn đã có); link thanh trên đổi "Cách xếp" → "Cách xếp & nguồn" để khỏi nhầm với nút "Cách đọc bảng" (hai thứ khác nhau: một là mục nguồn và công thức, một là bảng giải thích thang tier/ký hiệu).
- 27/11 00:02, chủ web hỏi cách để game được đề xuất nhiều hơn: tách 3 trang theo cách chơi (/doan-tuong/, /doan-tuong/ky-nang/, /doan-tuong/hinh-anh/), ảnh chia sẻ riêng og-doan-tuong.jpg (lưới 8 chân dung + ô "?", hàng ô màu), nút chế độ đổi tên Kỹ năng / Hình ảnh, h1 đổi theo cách chơi, nút "Khoe chuỗi" ở Chơi liên tục, đoạn giới thiệu dưới trò chơi cách xa 44px.
- 27/11 00:15, rà toàn bộ game: thêm nút gợi ý mở dần (viên thuốc viền vàng, khoá thì xám ghi "🔒 … · sau N lượt", mở rồi hiện nội dung trong viên vàng đậm), khung thắng có thống kê cá nhân với 4 thanh phân bố (thanh nhóm hôm nay màu xanh), danh sách gợi ý tên co lại theo bàn phím điện thoại.
- 27/11 10:52, chủ web: gửi Gemini góp ý bố cục game rồi tự xét đúng sai mà sửa. Gemini (Neon Cao, https://gemini.google.com/app/bdea71cc68a4fb6f) xem 9 ảnh chụp. ĐÃ LÀM (kiểm chứng đúng): đầu trang điện thoại quá cao, ô nhập nằm ~738px trên màn 844 → tiêu đề một dòng (cỡ chữ 6,6vw; máy tính nowrap), huy hiệu chuỗi một dòng và chỉ hiện dòng nhắc khi chuỗi sắp mất, khung đề Cổ điển bỏ câu hướng dẫn sau lượt đầu và ẩn hẳn khi đã thắng, tiêu đề khung đề "Tướng hôm nay là ai?" (bớt lặp với h1), vòng chế độ 52px trên điện thoại; chữ trong bảng 8,8px quá nhỏ → cột rộng hẹp theo nội dung (Giới tính 33, Tier 30, Năm 38, Đường 50, Phe 52px), chữ 9,8px; tam giác mờ nền + ▲▼ trùng nhau → bỏ tam giác, chú thích cũng dùng ▲▼; chuỗi tính riêng từng cách chơi mà không ghi → ghi "· Cổ điển"; nút gợi ý đã mở giống nút khoá → nền vàng, chữ đậm, phát sáng; "sau N lượt" → "còn N lượt", "Chữ cái đầu" → "Chữ đầu"; khung thắng lệch bề rộng nút → cột nút rộng tối đa 440px, Đề hôm nay: Chia sẻ (vàng) → Chơi tiếp: <chế độ> ▶ (viền vàng) → thống kê, đếm ngược → [Xem tier | Chơi liên tục]; Chơi liên tục: Tướng tiếp theo rộng cả khung → [Xem tier | Khoe chuỗi N] (Khoe chỉ từ chuỗi 2); khung thắng Cổ điển hiện sau khi hàng ô lật xong (trễ 2,4 s, tắt khi giảm chuyển động); "Thống kê của bạn:" → "Thống kê:"; trang chủ: thẻ cách chơi có dấu ›, nút "Chơi đề hôm nay" màu vàng. KHÔNG LÀM (kiểm chứng sai hoặc cố ý giữ): tiêu đề mục game trang chủ "tàng hình" là ảnh chụp lúc hiệu ứng hiện dần chưa xong (đo lại sau khi cuộn: opacity 1, màu #f3f2ef); dấu tiếng Việt vỡ ("CHƠI ĐỀ", "CHUÔI") là do máy chụp không tải được font JetBrains Mono nên dùng font thay thế; ô trống ở hàng mới nhất là ảnh chụp giữa lúc lật ô (nhưng đã cho khung thắng hiện sau khi lật xong); bảng cuộn ngang ô 56px (phương án A) không làm vì giữ thấy đủ 7 ô một lần như yêu cầu trước; link "← Tier · Liên Quân" nhỏ: đã có công tắc "Bảng tier" to bên cạnh.
- 27/11 vòng 2 với Gemini (cùng cuộc trò chuyện, Neon Cao): Gemini đồng ý cả 5 lý do không làm ở vòng 1 và xác nhận các sửa đổi đúng ý. Làm thêm theo vòng 2: hàng nút gợi ý chỉ hiện từ lượt đoán đầu (lúc 0 lượt hai nút khoá xuống 2 hàng, tốn chỗ); màn ≤374px bảng thu cột thêm (khoảng cách ô 2px, chữ 9,2px) — đo 360px: vừa 8 cột, không cuộn ngang; Hình ảnh trên điện thoại khung ảnh 2:1 (ô nhập 707 → 685px); thẻ Cổ điển trang chủ có hàng 7 ô màu nhỏ minh hoạ. Không làm: bỏ hiệu ứng hiện dần khi cuộn ở trang chủ (phong cách đã chốt của cả web).

## 27/11/2026 — Góp ý Gemini cho trang chủ (Neon Cao, 1 vòng)
Chủ web: "giờ làm vậy với trang chủ đi" (gửi Gemini, tự xét đúng sai rồi sửa). Đo lại bằng Playwright có font thật trước khi nhận ý nào.
Đã làm (ý đúng):
- Bảng tier lên TRƯỚC "Mạnh nhất mỗi đường": trên 390×844 hàng S trước đây cách đầu trang ~2,8 màn, nay tiêu đề bảng ở ~1,2 màn. Sân khấu giữ nguyên thiết kế (tràn mép, tự chuyển 7s), chỉ đổi chỗ; thanh trên máy tính và menu đổi thứ tự "Bảng tier" trước "Nổi bật". Chủ web không thích thì đổi lại.
- Câu dẫn bảng tier khớp bảng chi tiết (mở ra là build trước): "…xem lên đồ, bảng ngọc và điểm từng nguồn."
- Điện thoại: chú giải ký hiệu gập lại thành "Ký hiệu trên ảnh tướng +" (`details#lsD`, máy tính luôn mở); hàng công cụ Meta/Tự xếp/Số liệu một hàng, ô tìm rộng + nút Lọc hàng dưới (ô tìm trước chỉ 97px, 83px ở 360px).
- Điện thoại: nhãn tier (`.tli`) dính theo khi cuộn qua hàng dài (top 64px dưới thanh dính); tên bậc 11px để "Tình huống" không tràn cột 64px.
- Máy tính: bỏ 4 ký hiệu Tăng/Giảm/Điều chỉnh/Mới ở chú giải vì đã có y hệt ở hàng lọc "Thay đổi" (giữ PHỤ).
- Bảng chi tiết: nút ‹ bị tắt (tướng đầu) ẩn hẳn thay vì ô trống mờ; dòng link nguồn build (`.bld-hint`) xuống cuối cụm, sau ngọc/phép/phù hiệu; điện thoại phép bổ trợ (ngắn) lên trước bảng ngọc.
- Menu: Phụ kiện và TikTok thành nhóm "Khác", TikTok cùng cỡ chữ nhỏ (trước to bằng mục chính, nằm lẫn trong Tra cứu).
Bác bỏ / giữ nguyên:
- "Chữ 'chuột để xem nhanh' bị cắt" ở máy tính: do ảnh ghép khi chụp, trang hiện đủ câu.
- Đổi thiết kế sân khấu, bỏ tự chuyển 7s, làm gradient tối hơn: thuộc mục Đã chốt (sân khấu tràn mép, tự chuyển 7s), không đổi.

## 27/11/2026 tối — Góp ý (chủ web dán từ Gemini) cho MENU
Chủ web: "đọc phần này thấy phần nào đúng thì sửa". Chụp menu 390px và 1440px trước khi nhận.
Đã làm (ý đúng):
- Máy tính: lưới 2 cột 5 thẻ để trống góc phải dưới → thêm thẻ thứ 6 "Toàn bộ bảng tier ›" (5 đường · số ô tướng · bản vá), bấm thì đóng menu và cuộn tới bảng tier (`data-board`).
- Thẻ tướng: bỏ "Hạng 1" (tiêu đề đã nói mạnh nhất mỗi đường), thay bằng chấm màu đường + "Tier S · 4,52 điểm"; lớp tối đáy thẻ đậm hơn (0,9) để chữ không chìm trên ảnh sáng (Billow, Y'bneth). Không dùng backdrop-filter (lỗi đồ hoạ Chrome Android).
- Điện thoại: 5 thẻ chồng dọc làm menu dài ~1.810px → hàng thẻ vuốt ngang (cuộn bắt điểm), menu còn ~1.070px.
- "Cách xếp và nguồn" → "Cách xếp & nguồn"; mục Tra cứu "Phương pháp" → "Công thức chấm điểm" để không trông trùng nhau. Cột chữ máy tính rộng 300px để ít xuống dòng.
- Đoán tướng có nhãn vàng "Đề mới mỗi ngày".
- TikTok: biểu tượng chuyển ra sau chữ để chữ thẳng lề với Phụ kiện.
Bác bỏ / không làm:
- Nhãn nhóm (Trên trang, Tra cứu…) "chìm": màu đã là #9b9a9f, đúng khoảng Gemini đề xuất.
- Trạng thái trang hiện tại: menu chỉ có ở trang chủ, các mục là neo trong trang hoặc trang khác, không có "trang đang mở" để tô.
- Biểu tượng riêng từng đường: dùng chấm màu đường sẵn có của web thay vì vẽ thêm bộ biểu tượng.

## 27/11/2026 22:1x — Tự rà menu điều hướng (chủ web: "tự xem menu điều hướng và chỉnh sửa lại giao diện sao cho hợp lí")
Chụp menu ở 390/360 (tối, sáng), 820 (máy tính bảng), 1440 (tối, sáng) và thanh dính khi cuộn sâu vào bảng.
- **Lỗi lớn nhất: chỉ có một nút Menu, nằm ở đầu trang.** Cuộn xuống bảng tier (trang dài >12.000px trên điện thoại) là không mở được menu. Thêm nút Menu (`#menuBtn2`, `.bar-menu`) ở đầu thanh dính: máy tính "≡ MENU" trước Meta/Tự xếp/Số liệu (luôn thấy khi dính); điện thoại nút tròn 44px cạnh Meta/Tự xếp/Số liệu (hàng này hiện lại khi cuộn ngược lên, như trước). Cả hai nút cùng mở một menu, `aria-expanded` đồng bộ, đóng thì trả focus về đúng nút đã mở và không nhảy trang. Hàng công cụ điện thoại có thêm 6px phía trên để nút tròn không chạm mép màn khi dính.
- Menu "Trên trang" thêm "Bản cập nhật" (tới mục Thay đổi theo bản, kèm ngày bản lấy từ `PATCH`), theo đúng thứ tự trên trang: Bảng tier, Nổi bật, Bản cập nhật, Cách xếp & nguồn.
- Máy tính bảng (720–1100px): cột chữ 300px làm các thẻ tướng hẹp, chữ "Tà Thần · Tier S · 4,52 điểm" xuống 2 dòng → cột chữ 250px, chữ mục nhỏ hơn (1,08rem), chữ nhỏ trên thẻ giãn ít hơn.
- Thẻ "Toàn bộ bảng tier" bỏ "5 đường" cho dòng nhỏ khỏi xuống dòng.
- `smoke.js`: cuộn sâu vào bảng, cuộn ngược lên, nút Menu trong thanh dính phải hiện, mở được menu, có ngày bản, đóng không nhảy trang. Lưu ý: bấm bằng `page.click` sẽ tự cuộn nút vào khung nhìn (nút nằm trong thanh dính) làm lệch phép đo, nên bấm theo toạ độ bằng `mouse.click`.

## 2026-11-28 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, thao tác chạm: iPhone 13, iPhone SE (320px), Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối (thêm đo 280px màn gập cho trang Đoán tướng). Các bước: tải trang, thiên hà, menu (mở, đóng ×, 4 mục "Bảng tier / Nổi bật / Bản cập nhật / Cách xếp" từ đầu trang và từ trong bảng bằng nút Menu ở thanh dính, ảnh thẻ menu), sân khấu (đổi tab, Xem chi tiết, Quay lại), thanh dính + hàng đường, chọn 5 đường, tìm có/không kết quả, bộ lọc, bảng chi tiết qua link (`#tuong-zata-mid`, `#tuong-aya-mid`, `#tuong-flowborn-ad`: build, hộp thông tin món đồ, cuộn hết bảng, đóng ×), Tự xếp (chọn tướng, thanh báo), Số liệu, cuối trang, nút lên đầu trang, đổi sáng/tối, trang Đoán tướng.
  Không lỗi JS, không ảnh 404, trang chủ không tràn ngang, hộp thông tin món đồ nằm trong màn hình, menu tới đúng mục.
- Sửa: **trang Đoán tướng ở 320px**: công tắc "Bảng tier | Đoán tướng" đầu trang tràn 22px ra ngoài màn (chữ "Đoán tướng" bị cắt). Ở ≤374px lề đầu trang 16px, chữ "Tier · Liên Quân" 10px giãn .08em, nút công tắc hẹp hơn; ≤319px (màn gập 280px) công tắc xuống hàng dưới. Đo 280/320/360/375/390/414/844: không phần tử nào ra ngoài màn.
- Sửa: **trang Đoán tướng ở 320px, huy hiệu chuỗi** xuống 2–3 dòng ("ngày liên tiếp · Cổ điển", "Kỷ lục 0" bị gãy). Ở ≤374px chữ 11,5px, không cho xuống dòng; đo cả Đề hôm nay, Chơi liên tục, trang Kỹ năng ở 280–375px: một dòng, nằm trong màn.
- Sửa: **thanh dính ở 320px**: nút Lọc rớt xuống một hàng riêng (thanh cao 209px = 37% màn iPhone SE khi vuốt ngược lên) vì ô tìm lấy bề rộng tự nhiên của ô nhập. Nay ô tìm `flex:1 1 120px`: ô tìm + nút Lọc cùng hàng ở 280–414px, thanh còn 157px. 360px trở lên không đổi.
- Sửa vùng chạm < 40px: link "← Tier · Liên Quân" đầu mọi trang con (chỉ cao 12–14px) nới bằng padding + margin âm thành 42px, bố cục không đổi (đầu trang vẫn cao 67px); công tắc Bảng tier/Đoán tướng 36 → 40px; "Chú thích màu" 36 → 40px; menu khi điện thoại xoay ngang (bố cục máy tính, ≥720px, màn cảm ứng) mục chính 37 → 41px, mục nhỏ 39 → 41px.
- Hiệu năng (measure.js, 3 lần): điện thoại LCP 468 ms, TBT 193 ms, bảng có thẻ 1204 ms, mở bảng chi tiết 267 ms, 99 kB / 5 yêu cầu tới lúc bảng hiện (94 kB ngày 22/11; tăng do thay đổi trang chủ/menu/Đoán tướng tuần này, không do lần sửa CSS này). Máy tính: 311 kB / 55 yêu cầu tới lúc bảng hiện (94 kB / 5 ngày 22/11) — từ khi bảng tier lên trước sân khấu (27/11) ảnh thẻ tướng nằm trong màn đầu nên tải sớm; để lịch tối ưu Chủ nhật xem.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết, Đoán tướng thắng đủ 3 chế độ). Chỉ sửa CSS (`index.html`, `page.css`, `game.css`) nhưng `page.css`/`game.css` dùng số `?v=` của `app.js` nên đã đổi `?v=` và chạy lại `build.js` (các trang con chỉ đổi số `?v=`).
- Đã xem rồi để lại:
  - Cuộn qua khỏi bảng tier (Nổi bật, Đoán tướng, Bản cập nhật, Cách xếp, cuối trang — hơn nửa trang trên điện thoại) thì không còn nút Menu nào (nút Menu ở thanh dính chỉ đi theo trong phạm vi bảng). Vẫn về được bằng nút lên đầu trang. Muốn có nút Menu nổi ở mọi chỗ là đổi thiết kế, chờ chủ web quyết.
  - Điện thoại xoay ngang, bấm "Nổi bật" trong menu từ đầu trang: trang trôi ~2,8 giây mới tới đích vì phần phía trên nở ra trong lúc trôi (`goTo` tự đuổi theo, cuối cùng tới đúng chỗ).
  - Nhãn tier dính (`.tli`, top 64px) bị thanh dính che khi vuốt ngược lên (thanh hiện lại cao 157px); khi vuốt xuống thì hiện đúng.
  - Nút "Cách đọc bảng" ở đầu trang điện thoại cao 36px (rộng cả hàng) — cố ý dạng chữ gạch dưới, các tuần trước đã để lại.
- Cần chủ web thử máy thật: trang Đoán tướng trên máy nhỏ (iPhone SE, Android 360px, màn gập) xem đầu trang và huy hiệu chuỗi; Zalo, Messenger, app TikTok (trình duyệt trong app); Chrome Android còn màn trắng/xanh không.

## 2026-11-28 (việc định kỳ Thứ Bảy)
- Sáng cùng ngày đã có lượt rà điện thoại (mục trên), nên lượt này soi máy tính, giao diện sáng và cuộn hết bảng chi tiết. Rà 1440/390/360, sáng/tối: đầu trang, bảng tier, bảng chi tiết `#tuong-zata-mid` cuộn hết (build, phù hiệu, Vì sao tier, điểm mạnh/yếu, khắc chế, bộ chiêu), hộp thông tin món đồ/phù hiệu. axe-core 4.10: trang chính và bảng chi tiết sạch ở cả 6 cỡ/kiểu; không lỗi JS, không ảnh 404, bảng chi tiết không tràn ngang (ảnh bìa `.m-ban img` rộng hơn màn nhưng bị khung cắt).
- Sửa: **dòng gợi ý build đè lên chữ "Cấp I/II" của phù hiệu** (mọi ô tướng, mọi cỡ màn). Từ 27/11 dòng `.bld-hint` dời xuống cuối cụm (sau phù hiệu) nhưng vẫn giữ `margin-top:-6px` của chỗ cũ, nên chữ "Cấp I" của hàng phù hiệu phụ bị dòng "Chạm vào món đồ…" đè lên. Nay cách 16px. `smoke.js` thêm điều kiện: dòng gợi ý không được nằm lên phần tử ngay trên (đã thử với CSS cũ: báo đúng, cách −6px).
- Sửa (để dành từ 21/11): **số thập phân dấu chấm còn sót** trong hộp thông tin món đồ, phép bổ trợ, phù hiệu ("bất động trong 1.5 giây") và ở 3 trang tra cứu Trang bị, Phù hiệu, Phép bổ trợ. Nay qua `dc()` lúc hiện ("1,5 giây"), dữ liệu `builds.js` không đổi. Đã soát dữ liệu: không có chuỗi phiên bản kiểu "v1.2" bị đổi nhầm.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết, 385 ảnh, Đoán tướng thắng đủ 3 chế độ). So ảnh trước/sau ở 360/390/1440: chỉ khác khoảng cách dòng gợi ý. Đổi `?v=` cả ba script, chạy lại `build.js`.
- Để dành: ảnh tier list tải về vẫn còn số dấu chấm (nếu có); bộ chiêu (`skills.js`) chưa soát số dấu chấm; điện thoại: nút lên đầu trang che vài chữ góc phải dưới khi vuốt ngược lên; cột Tà Thần dài hơn hẳn trên máy tính; không còn nút Menu khi cuộn qua khỏi bảng tier (chờ chủ web).

## 2026-12-05 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, thao tác chạm: iPhone 13, iPhone SE, Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối. Các bước: tải trang, thiên hà, menu (mở, cuộn hết, đóng ×, nút Quay lại, 4 mục Bảng tier / Nổi bật / Bản cập nhật / Cách xếp từ đầu, giữa, cuối trang, ảnh thẻ menu), thanh dính + hàng đường khi cuộn xuống và vuốt ngược, chọn 5 đường, tìm có/không kết quả, bộ lọc, bảng chi tiết qua link (`#tuong-zata-mid`, `#tuong-aya-mid`, `#tuong-flowborn-ad`: hộp thông tin món đồ, cuộn hết, Quay lại), sân khấu (5 tab, ảnh), Tự xếp (chọn tướng, đặt hàng), Số liệu, cuối trang, nút lên đầu trang, đổi sáng/tối.
  Không lỗi JS, không ảnh 404, không tràn ngang, không phần tử ra ngoài màn, không chữ bị cắt; menu tới đúng mục, không nhảy về đầu trang; hộp thông tin món đồ nằm trong màn hình.
- Sửa: **đang gõ tìm mà chạm nút Lọc thì bộ lọc không mở** (mọi điện thoại dọc ≤480px). Quy tắc 30/10 `.row1:has(#q:focus) .seg{display:none}` (ẩn Meta/Tự xếp/Số liệu khi gõ vì ô tìm khi đó quá hẹp) vẫn còn sau khi 27/11 ô tìm có hàng riêng: chạm ô tìm thì hàng trên biến mất, ô tìm nhảy lên 49px ngay dưới ngón tay; chạm Lọc thì bàn phím đóng, hàng hiện lại, nút Lọc trượt xuống 49px trước khi cú chạm được tính nên chạm rơi vào chỗ trống. Bỏ quy tắc này (ô tìm đã đủ rộng: 320px vẫn cùng hàng với Lọc). `smoke.js` thêm điều kiện: ở 390px, focus ô tìm không được làm nút Lọc dời (đã thử với CSS cũ: báo đúng −49px).
- Hiệu năng (measure.js, 3 lần): điện thoại LCP 524 ms, TBT 148 ms, bảng có thẻ 1135 ms, mở bảng chi tiết 313 ms, 99 kB / 5 yêu cầu tới lúc bảng hiện (như 28/11; LCP/mở bảng trong mức dao động). Máy tính LCP 136 ms.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết, Đoán tướng 3 chế độ). Chỉ sửa CSS nội tuyến trong `index.html` nên không đổi `?v=`.
- Đã xem rồi để lại (như các tuần trước): không còn nút Menu khi cuộn qua khỏi bảng tier (chờ chủ web); "Cách đọc bảng" cao 36px (dạng link chữ, cố ý); link tên tướng trong mục lục là link trong dòng chữ; điện thoại xoay ngang, thanh "Thêm vào màn hình chính" che một dải đáy cho tới khi bấm ×.
- Cần chủ web thử máy thật: gõ tìm tướng rồi chạm ngay nút Lọc (bàn phím đang mở) xem bộ lọc mở được ngay lần chạm đầu; Zalo, Messenger, app TikTok; Chrome Android còn màn trắng/xanh không.

## 2026-12-05 (việc định kỳ Thứ Bảy)
- Sáng cùng ngày đã có lượt rà điện thoại (sửa nút Lọc khi đang gõ tìm), nên lượt này rà lại tổng thể và xử lý một việc để dành. Rà 1440/390/360, sáng/tối: đầu trang, bảng tier, bảng chi tiết `#tuong-zata-mid` (build, ngọc, phép, phù hiệu). axe-core 4.10: trang chính và bảng chi tiết sạch ở cả 6 cỡ/kiểu; không lỗi JS, không ảnh 404. Focus bàn phím máy tính: mọi phần tử có viền focus (thẻ tướng viền ở ảnh `.por`, ô tìm gạch chân). Nút lên đầu trang nằm dưới lớp phủ khi mở bảng chi tiết (z 7 < 10), không bấm nhầm được. `skills.js` không có số thập phân dấu chấm (việc để dành 28/11: xong, không cần sửa).
- Sửa (để dành từ 28/11): **điện thoại: nút lên đầu trang che chữ góc phải dưới**. Đo bằng Playwright trên iPhone 13, cuộn hết trang và vuốt ngược ở mỗi 300px: nút che cuối dòng ở mục Cách xếp và nguồn (danh sách chỉnh tay, đường phụ, nguồn), Hỏi nhanh, Thay đổi theo bản, mục lục. Nút vẫn chỉ hiện khi vuốt ngược lên như trước, nay **tự ẩn sau 2,5 giây ngừng cuộn** (trừ khi đang được focus), vuốt ngược tiếp thì hiện lại. Máy tính không đổi (nút luôn hiện, có vòng tiến độ đọc; chỉ chạm mép 24px cuối dòng ở mục Cách xếp). `smoke.js` thêm điều kiện ở 390px: vuốt ngược thì nút hiện, chờ 2,8 giây thì ẩn.
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết, 385 ảnh, Đoán tướng 3 chế độ). Đổi `?v=` cả ba script, chạy lại `build.js`.
- Để dành: máy tính, mục Cách xếp và nguồn rộng tới 1380px nên nút lên đầu trang chạm cuối dòng (có thể thu cột chữ hoặc chừa lề phải); ảnh tier list tải về chưa soát số dấu chấm; cột Tà Thần dài hơn hẳn trên máy tính; không còn nút Menu khi cuộn qua khỏi bảng tier (chờ chủ web).

## 2026-12-12 (việc định kỳ: rà UI/UX điện thoại)
- Đã thử bằng Playwright, thao tác chạm: iPhone 13, iPhone SE, Pixel 7, Android 360px, màn 320px, xoay ngang 844×390; sáng và tối. Các bước: tải trang, thiên hà, menu (mở, đóng ×, nút Quay lại, 4 mục Bảng tier / Nổi bật / Bản cập nhật / Cách xếp từ đầu trang, ảnh thẻ menu tải đủ), sân khấu (5 tab), thanh dính + hàng đường (dính sát mép trên: top 0, không khe hở), chọn 5 đường, tìm có/không kết quả, bộ lọc, bảng chi tiết qua link (`#tuong-zata-mid`, `#tuong-aya-mid`, `#tuong-flowborn-ad`: hộp thông tin món đồ, cuộn hết 6 nấc, Quay lại đóng bảng), Tự xếp (chọn tướng, đặt hàng, thanh báo), Số liệu, cuối trang, nút lên đầu trang, đổi sáng/tối, trang Đoán tướng, trang tướng, trang đường.
  Không lỗi JS, không ảnh 404, không cuộn ngang, không phần tử ra ngoài màn, không chữ bị cắt; hộp thông tin món đồ nằm trong màn hình; menu tới đúng mục.
- Sửa: **nút "Xem bảng tier" ở đầu trang, màn 320–374px (gồm Android 360px, iPhone SE)**: mũi tên ↓ dính sát chữ "TIER" (khoảng trống chỉ ~3px vì quy tắc ≤374px đặt `gap:6px` mà đầu mũi tên nhô sang trái 3px). Nay riêng `.hero-go` ở ≤374px `gap:11px` (khoảng trống ~8px, gần bằng 9px ở 390px); nút vẫn vừa (320px: nội dung 138px = bề rộng nút, không tràn). Chỉ sửa CSS nội tuyến trong `index.html` nên không đổi `?v=`.
- Hiệu năng (measure.js, 3 lần): điện thoại LCP 460 ms, TBT 123 ms, bảng có thẻ 1171 ms, mở bảng chi tiết 243 ms, 99 kB / 5 yêu cầu tới lúc bảng hiện (như 05/12). Máy tính LCP 116 ms. (Lần đo đầu chạy song song với lượt rà ra 113 kB / 9 yêu cầu do máy bận; đo lại khi máy rảnh thì như cũ.)
- Kiểm tra: `tools/check/all.sh` TẤT CẢ ĐẠT (1440/390: 5 slide, 181/45 thẻ, mở 181/181 bảng chi tiết, Đoán tướng 3 chế độ). Chạy lại lượt rà ở iPhone SE, 320px, 360px sau khi sửa: sạch.
- Đã xem rồi để lại: xoay ngang (≥720px) không có nút Lọc trên thanh dính — bộ lọc nằm ngay trên bảng như máy tính, đúng thiết kế; thanh dính trượt theo đáy bảng khi cuộn từ dưới lên tới mục Nổi bật (sticky hết phạm vi, không phải lỗi); nút "ĐTDV (giải) | Game rank" đo hộp chỉ 14px nhưng đã có `::before` nới vùng chạm (21/11); "Cách đọc bảng" cao 36px (link chữ, cố ý); không còn nút Menu khi cuộn qua khỏi bảng tier (chờ chủ web).
- Cần chủ web thử máy thật: nút "Xem bảng tier" trên điện thoại nhỏ; Zalo, Messenger, app TikTok (trình duyệt trong app); Chrome Android còn màn trắng/xanh không.

## 2026-12-17 (chủ web: "nghĩ ra icon và đổi icon web cho chuẩn")
- Thay icon chữ S mảnh bằng khiên vàng #d9b56c có 3 vạch đen ngắn dần (bậc tier S, A, B), nền đen, đúng tông Bugatti của web. Khiên đặc để nhận ra ở 16 px; bản 16/32 px dùng vạch mảnh đặt trên toạ độ chẵn cho nét sắc, bản lớn vạch dày hơn.
- Đủ bộ chuẩn: `favicon.ico` (16/32/48), `favicon.svg`, `apple-touch-icon.png` 180 nền đặc, `icon-192/512.png` (any), `icon-maskable-192/512.png` (khiên nằm trong vùng an toàn 80%). Sinh bằng `tools/icon/make.py`.
- Thẻ icon thêm `?v=2` ở mọi trang vì `sw.js` lưu ảnh mãi theo địa chỉ; chạy lại `build.js`, chỉ khác dòng icon. `tools/check/links.js` sạch. Không chạy được Playwright lần này (máy làm việc không tải được Chromium), nên chưa chụp lại trang.

## 2026-12-17 (lần 2: chủ web chê khiên vàng "hơi kỳ, không bắt mắt, khó nhớ")
- Làm lại theo các hướng dẫn favicon (Creative Bloq, Webflow): một khối duy nhất, chữ cái hoặc biểu tượng gắn với thương hiệu, màu ít nhưng tương phản mạnh, đọc được ở 16 px, thử trên tab sáng và tối.
- Icon mới: chữ S đen rất đậm trên ô vàng sáng chuyển màu, như huy hiệu tier S mà người chơi nhìn là hiểu. Ô vàng tự nổi trên tab đen lẫn trắng (bản cũ nền đen chìm vào tab tối). `?v=3` cho mọi thẻ icon.
- Ý tưởng để lần sau: nếu có logo chính thức cho kênh TikTok, dùng chung hình để người xem nhận ra ở cả hai nơi.
