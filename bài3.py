so_hoa_don = int(input("Nhap tong so luong hoa don da xuat trong ca: "))
max_hoa_don = 0
min_hoa_don = 0
for i in range(1, so_hoa_don + 1):
    gia_tri = int(input(f"Nhap gia tri hoa don thu {i}: "))
    if i == 1:
        max_hoa_don = gia_tri
        min_hoa_don = gia_tri
    if gia_tri > max_hoa_don:
        max_hoa_don = gia_tri
    if gia_tri < min_hoa_don:
        min_hoa_don = gia_tri
print("\n--- KET QUA ---")
print("Hoa don lon nhat:", max_hoa_don)
print("Hoa don nho nhat:", min_hoa_don)