import pandas as pd
import json

with open("favorite-trees.json") as f:
    favorites_data = json.load(f)

favorites_df = pd.DataFrame(favorites_data["data"])

forestry_df = pd.read_csv("Forestry_Tree_Points_20260302.csv")

joined_df = favorites_df.merge(
    forestry_df,
    left_on="treeId",
    right_on="OBJECTID",
    how="inner",
)

print(joined_df.head())
print(f"\nMatched {len(joined_df)} of {len(favorites_df)} favorited trees")
