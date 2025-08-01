# SUVIP Banner Converter

Chuyển đổi banner SUVIP từ dọc sang ngang với kích thước 1920x1080.

## Tính năng

- ✅ Banner ngang 1920x1080
- ✅ Hiệu ứng ánh sáng vàng
- ✅ Hiệu ứng hạt phát sáng
- ✅ Logo SUVIP với hình lục giác
- ✅ Thẻ bài với hiệu ứng phát sáng
- ✅ Text "GAME BÀI" và "ĐỔI THƯỞNG"
- ✅ Thông tin website SU11.VIP

## Cách sử dụng

### Phương pháp 1: Sử dụng Node.js (Khuyến nghị)

1. Cài đặt dependencies:
```bash
npm install
```

2. Chạy script chuyển đổi:
```bash
npm run convert
```

3. Kết quả sẽ được lưu trong file `suvip-banner-1920x1080.png`

### Phương pháp 2: Mở trực tiếp trong trình duyệt

1. Mở file `suvip-banner-horizontal.html` trong trình duyệt
2. Chụp màn hình hoặc sử dụng Developer Tools để chụp ảnh

### Phương pháp 3: Sử dụng công cụ online

1. Mở file HTML trong trình duyệt
2. Sử dụng các công cụ online như:
   - html2canvas.com
   - browserling.com
   - hoặc extension chụp màn hình

## Cấu trúc file

```
├── suvip-banner-horizontal.html    # File HTML chính
├── convert-to-image.js             # Script chuyển đổi
├── package.json                    # Cấu hình Node.js
└── README.md                       # Hướng dẫn này
```

## Tùy chỉnh

Bạn có thể chỉnh sửa file `suvip-banner-horizontal.html` để:
- Thay đổi màu sắc
- Điều chỉnh kích thước
- Thêm/bớt hiệu ứng
- Thay đổi nội dung text

## Lưu ý

- Đảm bảo màn hình có độ phân giải ít nhất 1920x1080 để xem đầy đủ
- File PNG sẽ có chất lượng cao và kích thước nhỏ
- Có thể chuyển đổi sang JPG nếu cần giảm kích thước file
