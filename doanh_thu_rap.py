"""Số vé bán theo khoảng ngày của Galaxy Cinema: mảng cộng dồn."""


def make_sales():
    """Có sẵn. Số vé bán mỗi ngày trong 14 ngày gần nhất (ngày 1 là phần tử đầu)."""
    return [120, 95, 80, 150, 210, 340, 310, 130, 90, 85, 160, 230, 360, 330]


def check_day(text, days):
    """Có sẵn. Ngày là số nguyên từ 1 đến days; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= days:
        raise ValueError("Ngày phải là số nguyên từ 1 đến %d" % days)
    return int(t)


def build_prefix(sales):
    """Tạo mảng cộng dồn, prefix[i] là tổng vé của i ngày đầu."""
    prefix = [0]
    for tickets in sales:
        prefix.append(prefix[-1] + tickets)
    return prefix


def tickets_between(prefix, first, last):
    """Tổng vé từ ngày first đến last bằng đúng một phép trừ."""
    if first > last:
        raise ValueError(f"Khoảng ngày không hợp lệ: {first} - {last}")
    return prefix[last] - prefix[first - 1]


def average_between(prefix, first, last):
    """Trung bình số vé mỗi ngày, làm tròn 1 chữ số thập phân."""
    total = tickets_between(prefix, first, last)
    return round(total / (last - first + 1), 1)


def add_day(sales, prefix, text):
    """Thêm ngày mới và cập nhật prefix tại chỗ bằng một lần append."""
    value = text.strip()
    if not value.isdigit() or not 0 <= int(value) <= 100000:
        raise ValueError("Số vé phải là số nguyên từ 0 đến 100000")

    tickets = int(value)
    sales.append(tickets)
    prefix.append(prefix[-1] + tickets)
    return len(sales)
