import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def find_player_by_id(roster_list, player_id):
    player_id = player_id.strip().upper()
    for player in roster_list:
        if player.get("player_id", "").upper() == player_id:
            return player
    return None

def calculate_actual_pay(player):
    salary = player["salary"]
    if player["status"] == "Active":
        return salary
    return salary * 0.5

def display_roster(roster_list):
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<10} | {'Tên tuyển thủ':<22} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    for player in roster_list:
        try:
            player_id = player["player_id"]
            name = player["name"]
            role = player["role"]
            salary = player["salary"]
            status = player.get("status", "Unknown")
            if status == "Benched":
                name += " [DỰ BỊ]"
            print(f"{player_id:<10} | {name:<22} | {role:<15} | {salary:,.1f:<12} | {status}")
        except KeyError:
            print("Lỗi dữ liệu tuyển thủ.")
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    if find_player_by_id(roster_list, player_id):
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return
    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()
    while True:
        try:
            salary = float(input("Nhập mức lương hàng tháng: "))
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")
    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    player = find_player_by_id(roster_list,player_id)
    if player is None:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return
    print(f"\nTuyển thủ: {player['name']}")
    print(f"Vị trí: {player['role']}")
    print(f"Lương hiện tại: {player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {player['status']}")
    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái")
    choice = input("Chọn chức năng cập nhật (1-2): ")
    if choice == "1":
        old_salary = player["salary"]
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("Lương phải lớn hơn 0.")
                    continue
                break
            except ValueError:
                print("Lương phải là số.")
        player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
    elif choice == "2":
        print("\n1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ")
        if status_choice == "1":
            player["status"] = "Active"
        elif status_choice == "2":
            player["status"] = "Benched"

        else:
            print("Lựa chọn không hợp lệ.")
            return
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} status to {player['status']}")

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total_payroll = 0
    print(f"{'ID':<10} | {'Tên tuyển thủ':<15} | {'Trạng thái':<12} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    try:
        for player in roster_list:
            salary = player["salary"]
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            print(f"{player['player_id']:<10} | {player['name']:<15} | {player['status']:<12} | {salary:,.1f:<12} | {actual_pay:,.1f}")
        print("-" * 80)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")
    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 80)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {e}")

def show_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
    print("1. Xem đội hình thi đấu hiện tại")
    print("2. Chiêu mộ tuyển thủ mới")
    print("3. Cập nhật lương & Trạng thái thi đấu")
    print("4. Báo cáo quỹ lương hàng tháng")
    print("5. Thoát hệ thống")
    print("=" * 50)

if __name__ == "__main__":
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                display_roster(roster)
            case "2":
                sign_player(roster)
            case "3":
                update_player_status(roster)
            case "4":
                generate_payroll_report(roster)
            case "5":
                logging.info("Roster management system closed.")
                print("Thoát hệ thống.")
                break
            case _:
                print("Lựa chọn không hợp lệ.")