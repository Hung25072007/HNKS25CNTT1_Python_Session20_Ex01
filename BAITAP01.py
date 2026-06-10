""" 
    Phân tích lỗi
    Khi xử lý tuyển thủ ShowMaker: (15 + 10) / 0 Trong Python, phép chia cho 0 là không hợp lệ nên chương trình phát sinh Exception:
    chương trình bị dừng nên vòng lặp không tiếp tục xử lý
    Nếu bỏ ShowMaker thì Chovy gặp lỗi gì?
    Chovy có dữ liệu deaths = "ba". Khi chương trình thực hiện int("ba"), Python không thể chuyển chữ thành số nên phát sinh lỗi ValueError
    Đánh giá cách đặt tên biến
    Các tên biến như ds, x, n, k, d, a quá ngắn và khó hiểu. Nên đổi thành các tên rõ nghĩa
    Lợi ích của việc tách hàm calculate_kda()
    Việc tách công thức tính KDA thành một hàm riêng giúp tránh lặp lại code, 
    dễ sửa đổi công thức khi cần và thuận tiện cho việc kiểm tra, tái sử dụng trong nhiều nơi khác nhau
 """

player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def process_player_stats(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue

    print("--- HOÀN TẤT ---")

process_player_stats(player_stats)