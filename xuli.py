#tạo hàm tính chỉ số
def tinh(cao,nang):
    bmi = round(((nang * 10000) / (cao * cao)), 3)
    return bmi

#tạo hàm xác định tình trạng dựa trên chỉ số (tương tự bài tập xác định học sinh giỏi khá)
def phanloai(bmi):
    if bmi < 18.5:
        nx = "Bạn đang thiếu cân."
    elif bmi <= 22.9:
        nx = "Bạn bình thường."
    elif bmi <= 24.9:
        nx = "Bạn bị thừa cân (tiền béo phì)."
    elif bmi <= 29.9:
        nx = "Bạn bị béo phì độ I."
    elif bmi < 40:
        nx = "Bạn bị béo phì độ II."
    else:
        nx = "Bạn bị béo phì độ III."
    return nx
