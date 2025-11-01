# ==============================
# 📊 Task 2: Unemployment Analysis in India
# ==============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("viridis")

# 📂 قراءة البيانات
data_path = "data/Unemployment_Rate_upto_11_2020.csv"  # ضع الملف هنا
df = pd.read_csv(data_path)

# 🧹 تنظيف الأعمدة
df.columns = df.columns.str.strip()
print("Columns:", df.columns.tolist())

# 📈 عرض معلومات وملخصات البيانات
print(df.info())
print("\nMissing Values:\n", df.isnull().sum())
df.dropna(inplace=True)

print("\nSummary Statistics:\n", df.describe())

# تحويل العمود 'Date' إلى صيغة تاريخ
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# =========================
# 📊 رسم اتجاه البطالة مع الزمن
# =========================
plt.figure(figsize=(12,6))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', data=df, color='orange')
plt.title("Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plots/unemployment_trend.png")
plt.show()

# =========================
# 📊 رسم معدل البطالة حسب المنطقة
# =========================
plt.figure(figsize=(12,6))
sns.barplot(x='Region', y='Estimated Unemployment Rate (%)', data=df, estimator=np.mean, errorbar=None)
plt.title("Average Unemployment Rate by Region", fontsize=14)
plt.xlabel("Region", fontsize=12)
plt.ylabel("Unemployment Rate (%)", fontsize=12)
plt.xticks(rotation=75)
plt.grid(True, axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("plots/unemployment_by_region.png")
plt.show()

# =========================
# 🧾 تحليل إضافي: أعلى وأدنى 5 مناطق
# =========================
top_regions = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False).head(5)
low_regions = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=True).head(5)

print("Top 5 Regions with Highest Unemployment:\n", top_regions)
print("\nTop 5 Regions with Lowest Unemployment:\n", low_regions)
