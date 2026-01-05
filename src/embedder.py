from sentence_transformers import SentenceTransformer, util
import torch

# 1. Khởi tạo mô hình chuyên về ngữ nghĩa
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_max_similarity(term, description_text):
    # Tách description thành các subheadings dựa trên dấu ;
    subheadings = [s.strip() for s in description_text.split(';') if s.strip()]
    
    if not subheadings:
        return 0.0

    # Mã hóa Term và danh sách Subheadings thành Vector
    term_embedding = model.encode(term, convert_to_tensor=True)
    sub_embeddings = model.encode(subheadings, convert_to_tensor=True)

    # Tính toán độ tương đồng (Cosine Similarity)
    cosine_scores = util.cos_sim(term_embedding, sub_embeddings)

    # Lấy giá trị lớn nhất (Max)
    max_score = torch.max(cosine_scores).item()
    return max_score

# --- Ví dụ áp dụng dựa trên ảnh của bạn ---
term_1 = "Gas cleaners and purifiers"
class_1_full_desc = "Chemicals used in industry; fire extinguishing compositions; gas cleaners and purifiers; adhesives"

score_1 = get_max_similarity(term_1, class_1_full_desc)

print(f"Term: {term_1}")
print(f"Max Similarity Score: {score_1:.4f}")