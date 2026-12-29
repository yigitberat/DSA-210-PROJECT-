"""Prepare the gum survey and export aggregate counts only.

Install pandas and openpyxl, then run:
    python prepare_data.py /path/to/private-responses.xlsx
Keep the workbook outside the repository. The public CSV supports the
unadjusted comparison. Adjusted models need the private in-memory data.
"""
from pathlib import Path
import argparse
import pandas as pd

FIELDS = {
    "Yaşınız ?": "age_group",
    "Cinsiyetiniz ?": "gender",
    "Ne sıklıkla sakız çiğnersiniz?": "frequency",
    "En çok hangi aromayı tercih ediyorsunuz ?": "flavor",
    "Yeni çıkan bir sakız aromasını deneme olasılığınız nedir ?": "intent",
}
FLAVORS = {
    "Nane": "Mint", "Meyveli": "Fruit", "Karpuz": "Fruit",
    "Çilek": "Fruit", "Karbonatlı": "Other", "Diğer": "Other",
}
INTENT = {
    "Hiç denemem": "Never", "Pek denemem": "Unlikely",
    "Kararsızım": "Undecided", "Muhtemelen denerim": "Probably",
    "Kesinlikle denerim": "Definitely",
}


def clean(raw):
    df = raw.copy()
    df.columns = df.columns.str.strip()
    print("Rows and columns:", df.shape)
    print("Exact duplicate rows:", df.duplicated().sum())
    # Identical answers at different times may come from different people.
    answers = df.drop(columns="Zaman damgası")
    print("Repeated answer patterns beyond first:", answers.duplicated().sum())
    print("Blank final comments:", df.iloc[:, -1].isna().sum())
    data = df.drop_duplicates().loc[:, list(FIELDS)].rename(columns=FIELDS)
    for col in data:
        data[col] = (data[col].astype("string").str.strip()
                     .str.replace("–", "-", regex=False).replace("", pd.NA))
    print("Missing values in selected fields:", data.isna().sum().to_dict())
    for field, mapping in [("flavor", FLAVORS), ("intent", INTENT)]:
        if not data[field].dropna().isin(mapping).all():
            raise ValueError(f"Review unexpected labels in {field}")
    data["group"] = data["flavor"].map(FLAVORS)
    data["intent"] = data["intent"].map(INTENT)
    data = data.dropna(subset=["group", "intent"]).copy()
    # Undecided is retained as a separate answer and is not a positive.
    data["willing"] = data["intent"].isin(["Probably", "Definitely"]).astype(int)
    return data


def summarize(data):
    counts = pd.crosstab(data["group"], data["intent"])
    return counts.reindex(index=["Mint", "Fruit", "Other"],
                          columns=list(INTENT.values()), fill_value=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    data = clean(pd.read_excel(args.workbook, engine="openpyxl"))
    counts = summarize(data)
    assert counts.to_numpy().sum() == len(data)
    primary = data[data["group"].isin(["Mint", "Fruit"])]
    print("Primary comparison:", len(primary))
    print("Complete cases for adjusted model:", len(primary.dropna()))
    print(counts)
    counts.to_csv(Path(__file__).with_name("flavor_counts.csv"))
