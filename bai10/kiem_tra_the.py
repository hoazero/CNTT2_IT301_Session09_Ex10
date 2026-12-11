
"""Kiểm tra thẻ định dạng trong mô tả sản phẩm người bán đăng lên Tiki."""


def find_tags(text):
    """Có sẵn. List các bộ (vị trí, thẻ) theo thứ tự xuất hiện; thẻ là chuỗi dạng <ten>, </ten> hoặc <ten/> với ten chỉ gồm chữ cái."""
    tags = []
    i = 0
    while i < len(text):
        if text[i] == "<":
            end = text.find(">", i)
            if end != -1:
                inner = text[i + 1:end]
                core = inner[1:] if inner.startswith("/") else inner
                core = core[:-1] if core.endswith("/") and not inner.startswith("/") else core
                if core.isalpha():
                    tags.append((i, text[i:end + 1]))
                    i = end + 1
                    continue
        i += 1
    return tags


def check_tags(text):
    """None nếu mọi thẻ mở, đóng đúng cặp và đúng thứ tự lồng; ngược lại là dòng mô tả lỗi đầu tiên."""
    stack = []
    tags = find_tags(text)

    for position, tag in tags:
        # Thẻ tự đóng không cần đưa vào Stack.
        if tag.endswith("/>"):
            continue

        # Thẻ mở: lưu tên chữ thường và vị trí mở.
        if not tag.startswith("</"):
            tag_name = tag[1:-1].lower()
            stack.append((tag_name, position))

        # Thẻ đóng.
        else:
            closing_name = tag[2:-1].lower()

            # Không có thẻ mở tương ứng.
            if not stack:
                return (
                    f"Thẻ {tag} ở vị trí {position} "
                    "không có thẻ mở"
                )

            # Lấy thẻ mở gần nhất nhưng chưa xóa khỏi Stack.
            opening_name, opening_position = stack[-1]

            # Thẻ đóng không khớp với thẻ mở trên đỉnh Stack.
            if closing_name != opening_name:
                opening_tag = f"<{opening_name}>"
                return (
                    f"Thẻ {tag} ở vị trí {position} "
                    f"không khớp với {opening_tag} "
                    f"ở vị trí {opening_position}"
                )

            # Đóng đúng thẻ: Pop khỏi Stack.
            stack.pop()

    # Còn thẻ mở chưa được đóng.
    if stack:
        opening_name, opening_position = stack[-1]
        return (
            f"Thẻ <{opening_name}> ở vị trí {opening_position} "
            "chưa đóng"
        )

    return None


def review_message(text):
    """Dòng kết quả duyệt mô tả."""
    error = check_tags(text)

    if error is not None:
        return f"Từ chối: {error}"

    tag_count = len(find_tags(text))
    return f"Hợp lệ ({tag_count} thẻ)."


if __name__ == "__main__":
    samples = [
        "<b>Tai nghe</b> <i>chống ồn</i><br/>Pin <b>30 giờ</b>",
        "<b>Giảm <i>50%</b></i>",
        "Giá < 100k, </u>bảo hành 12 tháng",
        "<B>Hàng chính hãng</b>",
        "<ul><li>Màu đen<li>Màu trắng</ul>",
        "Không có thẻ nào",
    ]
    for text in samples:
        print(review_message(text))
