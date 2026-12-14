
"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo."""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi: <thông báo>."""

    queue = make_queue()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        match choice:
            case "1":
                # Chức năng 1: Xem hàng đợi.
                for request_id, phone, amount in queue.requests:
                    print(f"{request_id} | {phone} | {money(amount)}")

                print(f"Đang chờ: {len(queue.requests)} yêu cầu")

            case "2":
                # Chức năng 2: Gửi yêu cầu.
                try:
                    phone = input("Số điện thoại: ")
                    amount = input("Số tiền: ")

                    request = submit(queue, phone, amount)

                    print(
                        f"Đã nhận {request[0]}: {money(request[2])}."
                    )

                except ValueError as error:
                    print(f"Lỗi: {error}")

                except EOFError:
                    return

            case "3":
                # Chức năng 3: Xử lý yêu cầu.
                try:
                    k = input("Số yêu cầu cần xử lý: ")

                    requests = process(queue, k)

                    for request_id, phone, amount in requests:
                        print(
                            f"Đã xử lý {request_id}: {money(amount)}"
                        )

                except ValueError as error:
                    print(f"Lỗi: {error}")

                except EOFError:
                    return

            case "4":
                # Chức năng 4: Đo hiệu năng.
                print("\nn | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")

                rows = bench_drain(SIZES)

                for n, list_time, linked_time, deque_time in rows:
                    print(
                        f"{n} | {list_time:.1f} | "
                        f"{linked_time:.1f} | {deque_time:.1f}"
                    )

                list_size, deque_size = memory_report(80000)

                print(
                    f"80000 phần tử: list {list_size} byte, "
                    f"deque {deque_size} byte"
                )

            case "5":
                # Chức năng 5: Thoát.
                print("MoMo cảm ơn bạn!")
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )


if __name__ == "__main__":
    main()
