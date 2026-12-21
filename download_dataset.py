from datasets import load_dataset
import pandas as pd

dataset = load_dataset("BorisovMaksim/kk_ru_csw", split="train")

df = dataset.select_columns(["Original"]).to_pandas()
df.to_csv("original_only.csv", index=False, encoding="utf-8-sig")

print(df.head())
print("rows: ", len(df))