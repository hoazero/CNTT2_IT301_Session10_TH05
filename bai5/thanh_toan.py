
"""Nghiệp vụ hàng đợi yêu cầu thanh toán của ví MoMo."""

import sys
import timeit
from collections import deque


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi liên kết của Session 09."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value


class PaymentQueue:
    """Hàng đợi thanh toán sử dụng deque."""

    def __init__(self):
        self.requests = deque()
        self.issued = 0


def money(value):
    """Định dạng số tiền."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(queue, phone_text, amount_text):
    """Kiểm tra dữ liệu và gửi yêu cầu thanh toán."""

    phone = str(phone_text).strip()
    amount = str(amount_text).strip()

    # Kiểm tra số điện thoại.
    if len(phone) != 10 or not phone.isdigit() or phone[0] != "0":
        raise ValueError(
            "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
        )

    # Kiểm tra số tiền.
    try:
        if not amount.isdigit():
            raise ValueError

        amount_value = int(amount)

        if not 1000 <= amount_value <= 50000000:
            raise ValueError

    except ValueError:
        raise ValueError(
            "Số tiền phải là số nguyên từ 1.000 đến 50.000.000"
        )

    # Tạo mã yêu cầu.
    queue.issued += 1
    request_id = f"YC{queue.issued:05d}"

    request = (request_id, phone, amount_value)

    # Thêm vào cuối deque.
    queue.requests.append(request)

    return request


def make_queue():
    """Tạo hàng đợi mẫu gồm 4 yêu cầu."""
    queue = PaymentQueue()

    for phone, amount in [
        ("0901112223", "150000"),
        ("0934556677", "2500000"),
        ("0987001122", "45000"),
        ("0909090909", "800000")
    ]:
        submit(queue, phone, amount)

    return queue


def process(queue, k_text):
    """Xử lý tối đa k yêu cầu đầu hàng đợi."""

    # Kiểm tra số lượng yêu cầu.
    k_text = str(k_text).strip()

    if not k_text.isdigit() or int(k_text) <= 0:
        raise ValueError("Số yêu cầu phải là số nguyên dương")

    k = int(k_text)

    # Kiểm tra hàng đợi rỗng.
    if not queue.requests:
        raise ValueError("Không có yêu cầu đang chờ")

    processed = []

    # Lấy tối đa k yêu cầu bằng popleft.
    for _ in range(k):
        if not queue.requests:
            break

        request = queue.requests.popleft()
        processed.append(request)

    return processed


def bench_drain(sizes):
    """Đo thời gian lấy hết hàng đợi bằng ba cách."""

    results = []

    for n in sizes:

        # Dựng ba hàng đợi trước khi đo.
        list_queue = list(range(n))

        linked_queue = LinkedQueue()
        for i in range(n):
            linked_queue.enqueue(i)

        deque_queue = deque(range(n))

        # Đo list.pop(0).
        list_time = timeit.timeit(
            lambda: drain_list(list_queue),
            number=1
        ) * 1000

        # Đo LinkedQueue.dequeue.
        linked_time = timeit.timeit(
            lambda: drain_linked(linked_queue),
            number=1
        ) * 1000

        # Đo deque.popleft.
        deque_time = timeit.timeit(
            lambda: drain_deque(deque_queue),
            number=1
        ) * 1000

        results.append((n, list_time, linked_time, deque_time))

    return results


def drain_list(queue):
    """Lấy hết phần tử bằng pop(0)."""
    while queue:
        queue.pop(0)


def drain_linked(queue):
    """Lấy hết phần tử bằng dequeue."""
    while queue._size > 0:
        queue.dequeue()


def drain_deque(queue):
    """Lấy hết phần tử bằng popleft."""
    while queue:
        queue.popleft()


def memory_report(n):
    """Đo bộ nhớ list và deque chứa n số nguyên."""

    list_queue = list(range(n))
    deque_queue = deque(range(n))

    return (
        sys.getsizeof(list_queue),
        sys.getsizeof(deque_queue)
    )
