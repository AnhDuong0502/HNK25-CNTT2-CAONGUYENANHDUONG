raw_books = [
    {"book_code": "B301", "type": "Công nghệ", "price": 120000, "status": "available"},
    {"book_code": " b101 ", "type": "Kinh tế", "price": 50000, "status": "available"},
    {"book_code": "B202", "type": "Văn học", "price": 250000, "status": "borrowed"},
    {"book_code": "B102", "type": "Kinh tế", "price": 60000, "status": "maintenance"},
    {"book_code": "B302", "type": "Công nghệ", "price": 150000, "status": "available"},
]


def clean_and_validate_books(raw_books):
    result = []
    pattern = re.compile(r"^[Pp]\d{3}$")

    for item in raw_books:
        code = str(item.get("Book_code", "")).strip().upper()
        if not pattern.fullmatch(code):
            continue
        result.append(
            {
                "Book_code": code,
                "type": item.get("type"),
                "price": item.get("price"),
                "status": item.get("status"),
            }
        )
    return result
