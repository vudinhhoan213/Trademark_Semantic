from pathlib import Path
import pandas as pd

# ====== PATH ======
ROOT = Path.cwd()  # nếu chạy notebook
# ROOT = Path(__file__).resolve().parent  # nếu chạy file .py

csv_path = Path("D:\\LAB\\Nghiên Cứu\\Trademark_Semantic\\data\\raw\\NICE_classification_table.csv")
out_path = Path("Subheading.csv")

print("Reading:", csv_path)
print("Exists:", csv_path.exists())

# ====== READ CSV (fix encoding) ======
# thử cp1252 trước vì lỗi 0x92 rất hay gặp ở encoding này
df = pd.read_csv(csv_path, encoding="cp1252")

# df có 2 cột: Class | Heading

def split_heading(text):
    if pd.isna(text):
        return []
    return [x.strip() for x in str(text).split(";") if x.strip()]

df["Subheading"] = df["Heading"].apply(split_heading)

df_exploded = (
    df.explode("Subheading")[["Class", "Subheading"]]
    .dropna(subset=["Subheading"])
)

df_exploded.to_csv(out_path, index=False, encoding="utf-8-sig")
print("Saved:", out_path)
