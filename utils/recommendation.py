CAREER_GROUPS = {
    "Công nghệ và dữ liệu": {
        "tags": ["technology", "math", "logic", "creative"],
        "description": "Phù hợp để tìm hiểu các hướng như khoa học máy tính, kỹ thuật phần mềm, an toàn thông tin, phân tích dữ liệu."
    },
    "Kinh doanh và quản trị": {
        "tags": ["business", "communication", "leadership", "social"],
        "description": "Có thể khám phá marketing, quản trị kinh doanh, thương mại điện tử, logistics, tài chính."
    },
    "Sức khỏe và khoa học sự sống": {
        "tags": ["biology", "chemistry", "helping", "careful"],
        "description": "Có thể tìm hiểu y tế, điều dưỡng, dược, công nghệ sinh học, dinh dưỡng và các ngành khoa học sức khỏe."
    },
    "Giáo dục và xã hội": {
        "tags": ["helping", "communication", "language", "social"],
        "description": "Có thể khám phá sư phạm, tâm lý học, công tác xã hội, truyền thông và phát triển cộng đồng."
    },
    "Thiết kế và sáng tạo": {
        "tags": ["creative", "art", "technology", "independent"],
        "description": "Có thể tìm hiểu thiết kế đồ họa, truyền thông đa phương tiện, kiến trúc, thiết kế sản phẩm."
    },
    "Kỹ thuật và ứng dụng": {
        "tags": ["math", "physics", "technology", "practical"],
        "description": "Có thể khám phá cơ điện tử, điện-điện tử, tự động hóa, xây dựng, kỹ thuật ô tô."
    }
}

def recommend_groups(interests, strengths, subjects, work_style):
    selected = set(interests + strengths + subjects + work_style)
    scores = []
    for name, item in CAREER_GROUPS.items():
        score = len(selected.intersection(item["tags"]))
        scores.append((name, score, item["description"]))
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:3]
