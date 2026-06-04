patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def validate_gender(gender_input):
    cleaned_gender = gender_input.strip().lower()
    return cleaned_gender in ["nam", "nu"]

def find_patient_index(patient_list, patient_id):

    cleaned_id = patient_id.strip().upper()
    for index, patient in enumerate(patient_list):
        if patient[0] == cleaned_id:
            return index
    return -1

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for index, p in enumerate(patient_list, 1):
        print(f"{index}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    p_id = input("Nhập mã bệnh nhân: ").strip()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    p_id = p_id.upper()
    
    if find_patient_index(patient_list, p_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    p_name = input("Nhập tên bệnh nhân: ").strip()
    if not p_name:
        print("Tên bệnh nhân không được để trống!")
        return
    p_name = p_name.title()

    while True:
        p_gender_input = input("Nhập giới tính Nam/Nu: ").strip()
        if validate_gender(p_gender_input):
            p_gender = p_gender_input.title() 
            break
        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    p_diag = input("Nhập chẩn đoán bệnh: ").strip()
    if not p_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
    p_diag = p_diag.capitalize()

    patient_list.append([p_id, p_name, p_gender, p_diag])
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, p_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {p_id.upper()}!")
        return

    patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diag = input("Nhập chẩn đoán mới: ").strip()
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient[3] = new_diag.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    keyword_lower = keyword.lower()
    results = []

    for p in patient_list:
        if keyword_lower in p[3].lower():
            results.append(p)

    print("\nKết quả tìm kiếm:")
    if results:
        for index, p in enumerate(results, 1):
            print(f"{index}. Mã: {p[0]} | Tên: {p[1]} | Giới tính: {p[2]} | Bệnh: {p[3]}")
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {len(results)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    while True:
        print('\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====')
        print('1. Hiển thị danh sách bệnh nhân')
        print('2. Tiếp nhận bệnh nhân mới')
        print('3. Cập nhật chẩn đoán bệnh theo mã BN')
        print('4. Tìm kiếm và thống kê theo tên bệnh')
        print('5. Thoát chương trình')
        print('===========================================')
        choice = input('Nhập lựa chọn của bạn: ')
        match choice:
            case '1':
                display_patients(patients)
            case '2':
                add_patient(patients)
            case '3':
                update_diagnosis(patients)
            case '4':
                search_by_disease(patients)
            case '5':
                print('Thoát chương trình')
                break
            case _:
                print('Vui lòng nhập lại lựa chọn!')
                
main()