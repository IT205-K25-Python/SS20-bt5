# 1. Phân tích Input/Output:
#    - Input:
#      + Lựa chọn chức năng từ menu.
#      + Mã tuyển thủ.
#      + Số token đầu tư/rút.
#      + Hệ số phong độ.
#      + Điểm gốc trận đấu.
#
#    - Output:
#      + Hiển thị danh sách tuyển thủ.
#      + Kết quả đầu tư, rút vốn.
#      + Kết quả cập nhật phong độ.
#      + Kết quả chấm điểm.
#      + Ghi log vào file fantasy_league.log.
#
# 2. Hàm phụ trợ:
#    - find_player_by_id()
#    - calc_actual_withdrawal()
#
# 3. Các chức năng chính:
#    - display_market()
#    - invest_tokens()
#    - withdraw_tokens()
#    - update_form()
#    - calculate_match_points()
#
# 4. Có xử lý ngoại lệ:
#    - ValueError khi nhập sai kiểu dữ liệu.
#    - Kiểm tra dữ liệu âm, bằng 0.
#
# 5. Tuân thủ:
#    - PEP 8
#    - Type Hinting
#    - Logging
#    - Modular Design

import logging


logging.basicConfig(
    filename="fantasy_league.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,
        "match_points": 0,
        "form_multiplier": 1.0
    },
    {
        "player_id": "GEN01",
        "name": "Chovy",
        "market_value": 4800,
        "fan_tokens": 800,
        "match_points": 500,
        "form_multiplier": 1.2
    },
    {
        "player_id": "DRX01",
        "name": "Deft",
        "market_value": 3000,
        "fan_tokens": 0,
        "match_points": 0,
        "form_multiplier": 0.8
    }
]


def find_player_by_id(players: list, player_id: str) -> int:
    """
    Tìm vị trí tuyển thủ theo mã.
    """
    player_id = player_id.strip().upper()

    for index, player in enumerate(players):
        if player.get("player_id", "").upper() == player_id:
            return index

    return -1


def calc_actual_withdrawal(withdraw_amount: int) -> float:
    """
    Tính số token thực nhận sau khi trừ 10% phí.
    """
    if withdraw_amount < 0:
        raise ValueError("Withdraw amount cannot be negative.")

    return withdraw_amount * 0.9


def display_market(players: list) -> None:
    """
    Hiển thị sàn giao dịch tuyển thủ.
    """
    if not players:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return

    print("\n--- SÀN GIAO DỊCH TUYỂN THỦ ---")
    print(
        "ID | Tên tuyển thủ | Giá trị thị trường | "
        "Fan Token | Điểm trận | Hệ số | Trạng thái đầu tư"
    )
    print("-" * 100)

    for player in players:
        player_id = player.get("player_id", "Unknown")
        name = player.get("name", "Unknown")
        market_value = player.get("market_value", 0)
        fan_tokens = player.get("fan_tokens", 0)
        match_points = player.get("match_points", 0)
        form_multiplier = player.get("form_multiplier", 1.0)

        if fan_tokens == 0:
            status = "Chưa có người đầu tư"
        elif fan_tokens <= 1000:
            status = "Đang thu hút"
        else:
            status = "Tuyển thủ Hot"

        print(
            f"{player_id:<8} | "
            f"{name:<10} | "
            f"{market_value:,} | "
            f"{fan_tokens:,} | "
            f"{match_points} | "
            f"{form_multiplier} | "
            f"{status}"
        )

    logging.info("User viewed the player market.")


def invest_tokens(players: list) -> None:
    """
    Đầu tư Fan Token.
    """
    print("\n--- ĐẦU TƯ FAN TOKEN ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    index = find_player_by_id(players, player_id)

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logging.warning(
            f"Invest failed - Player {player_id} not found"
        )
        return

    while True:
        try:
            amount = int(input("Nhập số token muốn đầu tư: "))

            if amount <= 0:
                raise ValueError

            players[index]["fan_tokens"] = (
                players[index].get("fan_tokens", 0) + amount
            )

            print(
                f"\nThành công: Đã đầu tư {amount} token "
                f"vào tuyển thủ {player_id}."
            )

            print(
                f"Số Fan Token hiện tại của "
                f"{players[index].get('name')}: "
                f"{players[index].get('fan_tokens'):,}"
            )

            logging.info(
                f"Invested {amount} tokens into {player_id}"
            )

            break

        except ValueError:
            print(
                "Số token phải là số nguyên dương. "
                "Vui lòng nhập lại."
            )
            logging.warning(
                "Invalid token input while investing"
            )


def withdraw_tokens(players: list) -> None:
    """
    Rút vốn Fan Token.
    """
    print("\n--- RÚT VỐN FAN TOKEN ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    index = find_player_by_id(players, player_id)

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    try:
        amount = int(input("Nhập số token muốn rút: "))

        if amount <= 0:
            raise ValueError

        current_tokens = players[index].get(
            "fan_tokens",
            0
        )

        if amount > current_tokens:
            print(
                "Không thể rút. Số token muốn rút vượt quá "
                "số Fan Token hiện có."
            )

            print(
                f"Fan Token hiện có của "
                f"{players[index].get('name')}: "
                f"{current_tokens}"
            )

            logging.warning(
                "Withdraw failed - Amount exceeds current fan tokens"
            )

            return

        fee = amount * 0.1
        actual_received = calc_actual_withdrawal(amount)

        players[index]["fan_tokens"] = (
            current_tokens - amount
        )

        print(
            f"\nThành công: Đã rút {amount} token "
            f"khỏi tuyển thủ {player_id}."
        )

        print(f"Phí giao dịch 10%: {fee} token")
        print(
            f"Số token thực nhận về ví: "
            f"{actual_received} token"
        )

        print(
            f"Fan Token còn lại của "
            f"{players[index].get('name')}: "
            f"{players[index].get('fan_tokens'):,}"
        )

        logging.info(
            f"Withdrawn {amount} tokens from {player_id}. "
            f"Actual received: {actual_received}"
        )

    except ValueError:
        print("Số token phải là số nguyên dương.")
        logging.warning(
            "Invalid token input while withdrawing"
        )


def update_form(players: list) -> None:
    """
    Cập nhật hệ số phong độ.
    """
    print("\n--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    index = find_player_by_id(players, player_id)

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    while True:
        try:
            multiplier = float(
                input(
                    "Nhập hệ số phong độ mới "
                    "(0.5 - 2.5): "
                )
            )

            if not 0.5 <= multiplier <= 2.5:
                print(
                    "Hệ số phong độ chỉ được nằm "
                    "trong khoảng 0.5 đến 2.5."
                )
                continue

            players[index]["form_multiplier"] = multiplier

            print(
                f"\nThành công: Đã cập nhật hệ số "
                f"phong độ cho {players[index].get('name')}."
            )

            print(f"Hệ số mới: x{multiplier}")

            logging.info(
                f"Updated form multiplier for "
                f"{player_id} to {multiplier}"
            )

            break

        except ValueError:
            print(
                "Hệ số phong độ phải là số thực. "
                "Vui lòng nhập lại."
            )
            logging.warning(
                "Invalid form multiplier input"
            )


def calculate_match_points(players: list) -> None:
    """
    Chấm điểm sau trận đấu.
    """
    print("\n--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---")

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    index = find_player_by_id(players, player_id)

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    try:
        base_points = float(
            input("Nhập điểm gốc của trận đấu: ")
        )

        if base_points < 0:
            raise ValueError

        multiplier = players[index].get(
            "form_multiplier",
            1.0
        )

        earned_points = base_points * multiplier

        players[index]["match_points"] = (
            players[index].get(
                "match_points",
                0
            ) + earned_points
        )

        print(
            f"\n>> Tuyển thủ "
            f"{players[index].get('name')} "
            f"nhận được {earned_points:.0f} điểm "
            f"(Hệ số x{multiplier})."
        )

        print(
            f"Tổng điểm: "
            f"{players[index].get('match_points'):.0f}"
        )

        logging.info(
            f"Added {earned_points} match points "
            f"to {player_id}"
        )

    except ValueError:
        print("Điểm gốc phải là số hợp lệ.")
        logging.warning(
            "Invalid base points input"
        )


def main() -> None:
    """
    Hàm điều khiển chương trình.
    """
    while True:
        print("\n===== HỆ THỐNG RIKKEI ESPORTS FANTASY =====")
        print("1. Xem Sàn Giao Dịch Tuyển Thủ")
        print("2. Đầu tư Fan Token")
        print("3. Rút vốn (Hoàn trả Token)")
        print("4. Biến động phong độ")
        print("5. Chấm điểm sau trận đấu")
        print("6. Thoát hệ thống")
        print("=" * 50)

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        if choice == "1":
            display_market(players)

        elif choice == "2":
            invest_tokens(players)

        elif choice == "3":
            withdraw_tokens(players)

        elif choice == "4":
            update_form(players)

        elif choice == "5":
            calculate_match_points(players)

        elif choice == "6":
            logging.info(
                "Fantasy League system closed."
            )
            print(
                "Đóng hệ thống Rikkei Esports Fantasy."
            )
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()