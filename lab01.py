def read_csv_to_list(filename):
    lines = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            # Xử lý từng dòng trong file
            row = line.strip().split(',')
            # strip() loại bỏ ký tự xuống dòng và khoảng trắng thừa
            # split(',') tách dòng thành danh sách các phần tử
            lines.append(row)
            # Thêm danh sách các phần tử vào danh sách chính
    return lines


data = read_csv_to_list('mark_test.csv')
print(data)