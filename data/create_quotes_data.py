import pandas as pd

df = pd.read_csv("quotes.csv")

df["tags"] = df["tags"].fillna("general")
df["category"] = df["tags"].apply(lambda x: x.split(",")[0].strip())

categories = df["category"].unique()

with open("data/nlu.yml","w",encoding="utf-8") as f:

    f.write('version: "3.1"\n\n')
    f.write("nlu:\n")

    for c in categories:

        f.write(f"\n- intent: ask_{c}\n")
        f.write("  examples: |\n")

        f.write(f"    - give me {c} quote\n")
        f.write(f"    - {c} quote\n")
        f.write(f"    - show {c} quote\n")