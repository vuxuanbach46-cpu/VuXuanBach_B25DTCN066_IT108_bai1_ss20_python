# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
player_stats_list = [
    ("Faker", "10", "2", "8"),  # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"),  # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5"),  # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]


# Hàm tính KDA
def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


# Hàm xử lý dồn cục, đặt tên biến
def tinh_toan(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_stats in player_stats_list:
      name = player_stats[0]
      kills = player_stats[1]
      deaths = player_stats[2]
      assists = player_stats[3]
    
      try:
        kills = int(kills)
        deaths = int(deaths)
        assists = int(assists)

        kda = calculate_kda(
          kills,
          deaths,
          assists
        )

        print(f"{name}: KDA = {kda}")

      except ZeroDivisionError:
        print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
        continue

      except ValueError:
        print(f"{name}: Lỗi dữ liệu không hợp lệ!")
        continue


# Chạy hệ thống
tinh_toan(player_stats_list)

# chương trình in ra dòng ZeroDivisionError: division by zero vì ở dữ liệ mẫu thứ 2 có số 0 và ở dưới thực hiện / 0 lên dẫn đến bị lỗi
#  nếu tạm xóa dwxlieej 2 ra thì báo lỗi ở dữ liệu 3 vì ở đây đang thực hiện thao tác tính toán với số nhưng ớ dữ liệu mãu đang là chữ ba lên gây ra lỗi valuerror
#  Hiện tại cách đặt tên biến k có ý nghĩa khi đọc lại code rất khó hiểu
# Nên dổi thành ds : player_stats_list , x : player_stats
# nếu tách công thức tính KDA ra thành 1 hàm riêng thì mang lại lợi ích lớn . dễ tái sử dụng . dẽ đọc code . dẽ dàng kiểm thử
