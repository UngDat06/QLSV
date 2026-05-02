# Bao cao de tai: Ung dung quan ly sinh vien

## 1. Gioi thieu bai toan

Ung dung quan ly sinh vien duoc xay dung nham ho tro viec luu tru, cap nhat va tra cuu thong tin sinh vien trong mot lop hoc hoac khoa hoc nho. Chuong trinh cho phep nguoi dung quan ly danh sach sinh vien, nhap diem, tinh GPA, xep loai hoc luc va xuat bao cao ket qua.

De tai duoc cai dat bang ngon ngu Python, chay tren giao dien console. Du lieu sinh vien duoc luu trong file `students.json`, giup chuong trinh co the doc lai du lieu o cac lan chay sau.

## 2. Phan tich yeu cau

### 2.1. Yeu cau chuc nang

- Them sinh vien moi.
- Sua thong tin sinh vien.
- Xoa sinh vien khoi danh sach.
- Nhap diem cac mon hoc.
- Tinh GPA tu dong dua tren diem trung binh 3 mon.
- Xep loai hoc luc theo GPA.
- Tim kiem sinh vien theo ma sinh vien, ho ten, lop, email hoac hoc luc.
- Hien thi danh sach sinh vien.
- Xem bao cao thong ke.
- Xuat bao cao ra file CSV.
- Ghi log cac thao tac vao file `app.log`.

### 2.2. Yeu cau phi chuc nang

- Chuong trinh de su dung, co menu ro rang.
- Du lieu duoc luu lai sau khi thoat chuong trinh.
- Kiem tra diem nhap vao trong khoang tu 0 den 10.
- Khong cho phep them trung ma sinh vien.
- Ma nguon duoc chia thanh cac file rieng de de bao tri.

## 3. Thiet ke chuong trinh

### 3.1. Cau truc file

```text
QLSV/
├── main.py             # Giao dien menu console va xu ly nhap/xuat
├── models.py           # Lop Student, tinh GPA va xep loai hoc luc
├── student_manager.py  # Quan ly CRUD, tim kiem, thong ke, xuat CSV
├── requirements.txt    # Khong can thu vien ngoai
├── students.json       # File du lieu sinh ra khi chay chuong trinh
├── app.log             # File log sinh ra khi chay chuong trinh
└── README.md           # Bao cao de tai
```

### 3.2. So do class

```text
+-------------------------+
|        Student          |
+-------------------------+
| - student_id: str       |
| - full_name: str        |
| - class_name: str       |
| - email: str            |
| - math_score: float     |
| - programming_score     |
| - english_score: float  |
+-------------------------+
| + get_gpa()             |
| + get_academic_rank()   |
| + to_dict()             |
+-------------------------+

             1
             |
             | quan ly nhieu
             |
             *
+-----------------------------+
|       StudentManager        |
+-----------------------------+
| - data_file: Path           |
| - students: list[Student]   |
+-----------------------------+
| + load_students()           |
| + save_students()           |
| + add_student(student)      |
| + update_student(id, data)  |
| + delete_student(id)        |
| + find_by_id(id)            |
| + search_students(keyword)  |
| + show_statistics()         |
| + export_csv()              |
+-----------------------------+
```

### 3.3. Mo ta cac lop

`Student`:
- Luu thong tin cua mot sinh vien.
- Tinh GPA tu 3 diem: Toan, Lap trinh, Tieng Anh.
- Xep loai hoc luc dua tren GPA.
- Chuyen doi du lieu sang dictionary de luu file JSON.

`StudentManager`:
- Quan ly danh sach sinh vien.
- Doc va ghi du lieu tu file `students.json`.
- Xu ly them, sua, xoa, tim kiem sinh vien.
- Tao thong ke va xuat bao cao CSV.

`logging`:
- Ghi lai cac thao tac quan trong khi chay chuong trinh.
- Neu them, sua, xoa, tim kiem, xuat bao cao hoac nhap sai du lieu, chuong trinh se ghi vao file `app.log`.
- File log giup kiem tra lai qua trinh su dung va tim loi de sua.

## 4. Mo ta cac chuc nang

### 4.1. Them sinh vien

Nguoi dung nhap ma sinh vien, ho ten, lop, email va diem 3 mon. Chuong trinh kiem tra ma sinh vien khong duoc trung va diem phai nam trong khoang 0 den 10.

### 4.2. Sua sinh vien

Nguoi dung nhap ma sinh vien can sua. Neu ton tai, chuong trinh cho nhap lai thong tin moi va cap nhat vao danh sach.

### 4.3. Xoa sinh vien

Nguoi dung nhap ma sinh vien can xoa. Chuong trinh hien thi xac nhan truoc khi xoa de tranh thao tac nham.

### 4.4. Nhap diem va tinh GPA

Diem gom 3 mon:
- Toan
- Lap trinh
- Tieng Anh

Cong thuc tinh GPA:

```text
GPA = (Diem Toan + Diem Lap trinh + Diem Tieng Anh) / 3
```

### 4.5. Xep loai hoc luc

```text
GPA >= 8.5: Xuat sac
GPA >= 7.0: Kha
GPA >= 5.0: Trung binh
GPA < 5.0 : Yeu
```

### 4.6. Tim kiem sinh vien

Chuong trinh ho tro tim kiem theo:
- Ma sinh vien
- Ho ten
- Lop
- Email
- Hoc luc

### 4.7. Xuat bao cao

Chuong trinh co the xuat danh sach sinh vien ra file `student_report.csv`, bao gom thong tin ca nhan, diem tung mon, GPA va hoc luc.

### 4.8. Ghi log

Chuong trinh su dung thu vien `logging` co san trong Python de ghi lai qua trinh hoat dong vao file `app.log`.

Vi du noi dung log:

```text
2026-05-02 16:05:10,123 - INFO - Bat dau chuong trinh quan ly sinh vien.
2026-05-02 16:05:20,456 - INFO - Da them sinh vien: SV001 - Nguyen Van A.
2026-05-02 16:05:30,789 - WARNING - Nguoi dung chon sai menu: 9.
```

## 5. Demo ket qua

### 5.1. Chay chuong trinh

```bash
python main.py
```

### 5.2. Menu chinh

```text
===== QUAN LY SINH VIEN =====
1. Them sinh vien
2. Sua sinh vien
3. Xoa sinh vien
4. Hien thi danh sach
5. Tim kiem sinh vien
6. Xem bao cao
7. Xuat bao cao CSV
0. Thoat
```

### 5.3. Vi du ket qua danh sach

```text
Ma SV       Ho ten                  Lop         Email                   GPA     Hoc luc
SV001       Nguyen Van A            CNTT01      a@example.com           8.60    Xuat sac
SV002       Tran Thi B              CNTT01      b@example.com           7.40    Kha
```

### 5.4. Vi du bao cao thong ke

```text
BAO CAO THONG KE
Tong sinh vien: 2
GPA trung binh: 8.0
Xuat sac: 1
Kha: 1
Trung binh: 0
Yeu: 0
```

## 6. Phan cong cong viec

| Thanh vien | Cong viec |
| --- | --- |
| Thanh vien 1 | Phu trach phan **model va xu ly nghiep vu sinh vien**: thiet ke class `Student`, khai bao thong tin sinh vien, viet ham `get_gpa()`, `get_academic_rank()`, kiem tra diem hop le va ho tro hien thi du lieu sinh vien. |
| Thanh vien 2 | Phu trach phan **quan ly du lieu va chuc nang he thong**: xay dung class `StudentManager`, xu ly them/sua/xoa, tim kiem sinh vien, doc/ghi file `students.json`, thong ke va xuat bao cao CSV. |
| Ca hai | Cung thong nhat cau truc project, ghep code, sua loi khi tich hop, chay thu cac chuc nang, viet bao cao va chuan bi demo. |

### 6.1. Cach lam viec chung trong project

De 2 nguoi cung lam tren mot project khong bi trung viec, co the chia theo cac buoc sau:

```text
Buoc 1: Ca hai cung thong nhat yeu cau va cau truc file.
Buoc 2: Thanh vien 1 lam models.py.
Buoc 3: Thanh vien 2 lam student_manager.py.
Buoc 4: Ca hai cung ghep vao main.py.
Buoc 5: Ca hai cung test them/sua/xoa/tim kiem/xuat bao cao.
Buoc 6: Ca hai cung hoan thien README va chuan bi demo.
```

### 6.2. Phan chia theo file

| File | Nguoi phu trach chinh | Noi dung |
| --- | --- | --- |
| `models.py` | Thanh vien 1 | Tao class `Student`, viet ham `get_gpa()`, `get_academic_rank()`, chuyen du lieu sang dictionary. |
| `student_manager.py` | Thanh vien 2 | Quan ly danh sach sinh vien, CRUD, tim kiem, luu JSON, xuat CSV, thong ke. |
| `main.py` | Ca hai | Xay dung menu, nhap du lieu, goi cac chuc nang tu `StudentManager`. |
| `README.md` | Ca hai | Viet bao cao, mo ta chuc nang, demo ket qua, huong phat trien. |

### 6.3. Phan chia khi thuyet trinh

| Thanh vien | Noi dung trinh bay |
| --- | --- |
| Thanh vien 1 | Gioi thieu bai toan, phan tich yeu cau, class `Student`, cach tinh GPA va xep loai. |
| Thanh vien 2 | Class `StudentManager`, cac chuc nang CRUD, tim kiem, luu file, xuat bao cao va demo chuong trinh. |

### 6.4. Phan cua toi neu la Thanh vien 2

Neu ban la **Thanh vien 2**, phan can tap trung trinh bay la file `student_manager.py`.

Cac noi dung chinh can nam:

- `StudentManager`: class quan ly danh sach sinh vien.
- `load_students()`: doc du lieu tu file `students.json`.
- `save_students()`: luu danh sach sinh vien vao file `students.json`.
- `add_student()`: them sinh vien va kiem tra trung ma sinh vien.
- `update_student()`: sua thong tin sinh vien theo ma sinh vien.
- `delete_student()`: xoa sinh vien theo ma sinh vien.
- `find_by_id()` va `find_index_by_id()`: tim sinh vien trong danh sach.
- `search_students()`: tim kiem theo ma, ten, lop, email hoac hoc luc.
- `show_statistics()`: thong ke so luong sinh vien theo hoc luc.
- `export_csv()`: xuat bao cao ra file `student_report.csv`.
- `logging`: ghi lai thao tac vao file `app.log`.

Khi thuyet trinh, co the noi:

```text
Em phu trach phan StudentManager trong file student_manager.py.
Phan nay xu ly quan ly danh sach sinh vien, bao gom doc/ghi file JSON,
them/sua/xoa, tim kiem, thong ke, xuat bao cao CSV va ghi log thao tac.
```

### 6.5. Phan cua Thanh vien 1

Neu la **Thanh vien 1**, phan can tap trung trinh bay la file `models.py` va mot phan nhap/hien thi trong `main.py`.

Cac noi dung chinh can nam:

- `Student`: class dai dien cho mot sinh vien.
- `__init__()`: ham khoi tao thong tin sinh vien.
- `student_id`: ma sinh vien.
- `full_name`: ho va ten sinh vien.
- `class_name`: lop cua sinh vien.
- `email`: email cua sinh vien.
- `math_score`, `programming_score`, `english_score`: diem 3 mon.
- `get_gpa()`: tinh diem trung binh GPA.
- `get_academic_rank()`: xep loai hoc luc dua tren GPA.
- `to_dict()`: chuyen object sinh vien thanh dictionary de co the luu vao JSON.
- `create_student_from_dict()`: tao lai object `Student` tu du lieu doc trong file JSON.

Khi thuyet trinh, co the noi:

```text
Em phu trach phan Student trong file models.py.
Phan nay dinh nghia thong tin cua mot sinh vien, xu ly tinh GPA,
xep loai hoc luc va chuyen du lieu sinh vien sang dang dictionary
de phan StudentManager co the luu vao file JSON.
```

## 7. Huong phat trien them

- Xay dung giao dien do hoa bang Tkinter.
- Xay dung phien ban web bang Flask hoac Django.
- Them dang nhap va phan quyen nguoi dung.
- Them nhieu mon hoc va he so tin chi.
- Xuat bao cao PDF.
- Ket noi co so du lieu SQLite hoac MySQL.
- Them chuc nang sap xep sinh vien theo GPA, ten hoac lop.

## 8. Ket luan

Ung dung quan ly sinh vien da dap ung cac chuc nang co ban cua de tai, bao gom quan ly thong tin sinh vien, nhap diem, tinh GPA, xep loai hoc luc, tim kiem va xuat bao cao. Chuong trinh co cau truc ro rang, de nang cap va phu hop voi muc tieu hoc tap lap trinh Python co ban.
