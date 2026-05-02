# Flask No JS - Quan Ly Sinh Vien

Day la ban web rieng dung **Python Flask + HTML + CSS**, khong dung JavaScript.

## Cach chay

Can cai Flask:

```bash
pip install Flask
```

Sau do chay:

```bash
cd flask_no_js
python app.py
```

Mo trinh duyet:

```text
http://127.0.0.1:5000
```

## Luong hoat dong

```text
HTML form -> Flask app.py -> StudentManager -> students.json
```

## Cau truc

```text
flask_no_js/
├── app.py
├── models.py
├── student_manager.py
├── students.json
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    └── styles.css
```

## Chuc nang

- Them sinh vien
- Sua sinh vien
- Xoa sinh vien
- Tim kiem sinh vien
- Tinh GPA
- Xep loai hoc luc
- Thong ke
- Xuat CSV
- Ghi log vao `flask_app.log`
