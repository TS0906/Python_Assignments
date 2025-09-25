def analyze_json(filename):
    # Đọc file JSON
    with open(filename, 'r', encoding='utf-8') as f:
        import json
        data = json.load(f)

    # Khởi tạo các biến thống kê
    token_freq = {}
    total_ids = 0
    max_id = None
    total_images = 0
    total_captions = 0
    captions_longer_20 = 0
    ids_more_4_captions = []
    ids_less_4_captions = []
    ids_more_2_images = []

    # Duyệt qua từng item trong data
    for item in data:
        # Lấy và xử lý ID
        id_ = str(item.get('id', ''))
        total_ids += 1
        if max_id is None or (id_.isdigit() and int(id_) > int(max_id)):
            max_id = id_

        # Xử lý captions
        captions = item.get('captions', [])
        num_captions = len(captions)
        total_captions += num_captions
        total_images += 1  # mỗi item là 1 ảnh

        # Phân loại theo số lượng caption
        if num_captions > 4 and id_ not in ids_more_4_captions:
            ids_more_4_captions.append(id_)
        if num_captions < 4 and id_ not in ids_less_4_captions:
            ids_less_4_captions.append(id_)
        if item.get('num_images', 1) > 2 and id_ not in ids_more_2_images:
            ids_more_2_images.append(id_)

        # Xử lý từng caption
        for caption_info in captions:
            if isinstance(caption_info, dict):
                # Đếm tần suất từ trong processed_tokens
                tokens = caption_info.get('processed_tokens', [])
                for token in tokens:
                    if token in token_freq:
                        token_freq[token] += 1
                    else:
                        token_freq[token] = 1
                # Đếm caption dài
                caption = caption_info.get('caption', '')
                if len(caption) > 20:
                    captions_longer_20 += 1
            elif isinstance(caption_info, str):
                if len(caption_info) > 20:
                    captions_longer_20 += 1

    # In kết quả
    print("Thống kê tần suất các từ (processed_tokens):")
    for token in sorted(token_freq, key=token_freq.get, reverse=True):
        print(f"{token}: {token_freq[token]}")
    print("\nTổng số Id:", total_ids)
    print("Id lớn nhất:", max_id)
    print("Số lượng hình ảnh được mô tả:", total_images)
    print("Tổng số câu mô tả:", total_captions)
    print("Tổng số câu mô tả dài hơn 20 ký tự:", captions_longer_20)
    print("Danh sách các id có nhiều hơn 4 câu mô tả:", sorted(ids_more_4_captions))
    print("Danh sách các id có ít hơn 4 câu mô tả:", sorted(ids_less_4_captions))
    print("Danh sách các id có nhiều hơn 2 ảnh:", sorted(ids_more_2_images))

analyze_json('vn72.json')