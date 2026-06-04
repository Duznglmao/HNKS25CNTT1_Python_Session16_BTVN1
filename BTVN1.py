"""
Vì sao strip() và title() không làm thay đổi raw_diagnosis?
String trong Python là kiểu dữ liệu bất biến (Immutable).
Các phương thức như strip() và title() sẽ tạo ra một chuỗi mới rồi trả về.
Nếu không gán lại giá trị trả về thì biến raw_diagnosis vẫn giữ nguyên giá trị ban đầu.

Muốn lưu lại chuỗi đã xử lý thì làm thế nào?
Cần gán lại kết quả cho biến: raw_diagnosis = raw_diagnosis.strip().title()

Vì sao extend() làm chuỗi bị vỡ thành từng ký tự?
extend() thêm từng phần tử của đối tượng được truyền vào.
String cũng là một iterable nên Python sẽ lấy từng ký tự trong chuỗi để thêm vào list.
Vì vậy kết quả xuất hiện các phần tử như: 'v', 'i', 'E', 'm', ...

Nên dùng gì thay cho extend()?
Dùng append(), append() sẽ thêm nguyên cả chuỗi vào list như một phần tử duy nhất.
"""
patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "  viEm phE QUan  "
updated_diagnoses = add_diagnosis(new_diagnosis,patient_diagnoses)

print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)