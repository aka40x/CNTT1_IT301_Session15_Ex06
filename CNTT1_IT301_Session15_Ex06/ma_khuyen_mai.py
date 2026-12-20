def clean_codes(codes):
    # Danh sách mã sau khi làm sạch: bỏ khoảng trắng hai đầu, đổi in hoa, bỏ mã rỗng,
    # bỏ mã trùng (không phân biệt hoa thường); giữ thứ tự xuất hiện lần đầu.
    da_gap = set()      # tra "đã gặp chưa" trung bình O(1)
    ket_qua = []        # giữ thứ tự xuất hiện lần đầu (set không giữ thứ tự)
    for code in codes:
        code = code.strip().upper()
        if code == "" or code in da_gap:
            continue
        da_gap.add(code)
        ket_qua.append(code)
    return ket_qua


def new_codes(existing, incoming):
    # Các mã của incoming (đã làm sạch) chưa có trong existing (đã làm sạch), giữ thứ tự của incoming.
    old = set(clean_codes(existing))    # đổi sang set một lần, trước vòng lặp
    return [code for code in clean_codes(incoming) if code not in old]


if __name__ == "__main__":
    batch = ["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]
    print("Sau khi làm sạch:", clean_codes(batch))
    print("Mã mới:", new_codes(["GIAM20", "sanbay"], ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]))
    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]
    print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")
