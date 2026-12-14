"""Mục "Sản phẩm đã xem gần đây" trên ứng dụng Tiki, dùng deque có giới hạn."""


from collections import deque
from itertools import islice


class RecentlyViewed:
    """Giữ tối đa limit sản phẩm đã xem gần nhất, mới nhất trước; xem lại sản phẩm đã có thì đưa nó lên đầu."""

    def __init__(self, limit):
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")
        self._items = deque(maxlen=limit)          # mới nhất ở bên trái

    def view(self, product):
        """Ghi nhận khách vừa xem product (mã đã bỏ khoảng trắng hai đầu và đổi sang chữ in hoa)."""
        code = product.strip().upper()
        if code == "":
            return  # mã rỗng thì bỏ qua
        # Kiểm tra và gỡ mã cũ: O(N) với N là giới hạn (nhỏ). Phải gỡ TRƯỚC khi thêm để không có mã trùng
        if code in self._items:
            self._items.remove(code)
        # Thêm vào bên trái (mới nhất); nếu đầy, maxlen tự bỏ phần tử bên phải (cũ nhất) trong O(1)
        self._items.appendleft(code)

    def items(self):
        """List mã sản phẩm, mới nhất trước."""
        return list(self._items)

    def set_limit(self, limit):
        """Đổi giới hạn; giới hạn nhỏ hơn thì chỉ giữ các sản phẩm mới nhất."""
        if type(limit) is not int or limit < 1:
            raise ValueError("Giới hạn phải là số nguyên dương")  # báo lỗi trước khi sửa gì, danh sách giữ nguyên
        # maxlen không đổi được nên tạo deque mới. Chỉ lấy limit phần tử ĐẦU (bên trái = mới nhất):
        # đưa thẳng deque cũ vào deque(maxlen=...) sẽ giữ phần tử bên phải, tức là giữ nhầm các sản phẩm cũ nhất
        self._items = deque(islice(self._items, limit), maxlen=limit)

    def clear(self):
        """Xóa toàn bộ lịch sử xem."""
        self._items.clear()  # giữ nguyên maxlen hiện tại


if __name__ == "__main__":
    history = RecentlyViewed(3)
    for product in ("SP01", "sp02", " SP03 ", "SP04", "SP02", "   "):
        history.view(product)
        print(f"Xem {product!r:9} -> {history.items()}")
    history.set_limit(2)
    print("Giới hạn 2:", history.items())
    history.set_limit(5)
    history.view("SP09")
    print("Giới hạn 5, xem SP09:", history.items())