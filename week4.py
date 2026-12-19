"""World Happiness: three questions in Python.

Run one "# %%" section at a time (VS Code, Spyder or PyCharm).
Keep world_happiness_dataset.csv in the same folder.
"""

# %% [markdown]
# # World Happiness: three questions in Python
#
# Dataset: `world_happiness_dataset.csv` (20 countries, 7 numeric measures).
#
# **Questions**
# 1. Which countries score highest and lowest on happiness, and how do they compare to the group average?
# 2. Does higher GDP per capita correspond to higher happiness, and where does life expectancy fit in?
# 3. If GDP isn't driving happiness here, which variables actually correlate with one another?
#
# **Note on the data:** some values do not match real-world figures (for example Denmark scores 3.61 and Canada's life expectancy is 49.6). Treat this as a practice dataset and say "in this dataset" when reporting results.

# %% [markdown]
# ## Step 0: Load and check the data
#
# Before any chart, confirm the size, the column types and whether anything is missing. Here there are 20 rows and no missing values, so no cleaning is needed.

# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.patches import Patch
from scipy import stats

df = pd.read_csv("world_happiness_dataset.csv")

print(df.shape)          # (20, 8): 20 countries, 8 columns
print(df.isna().sum())   # missing values per column
df.describe().round(2)

# %% [markdown]
# ## Q1: Who is highest and lowest, compared with the average?
#
# **Chart choice:** one number compared across categories, so a sorted horizontal bar chart. A dashed line marks the average.
#
# **Design choices**
# - Sorting the bars makes the ranking readable at a glance.
# - Colour shows above or below average, and the legend explains it.
# - The bars start at 0, so bar lengths compare fairly.

# %%
ranked = df.sort_values("Happiness_Score")
average = df["Happiness_Score"].mean()

print("Average:", round(average, 2))
print("Highest:", ranked.iloc[-1]["Country"], ranked.iloc[-1]["Happiness_Score"])
print("Lowest: ", ranked.iloc[0]["Country"], ranked.iloc[0]["Happiness_Score"])

colours = ["tab:blue" if s > average else "tab:orange" for s in ranked["Happiness_Score"]]

plt.figure(figsize=(9, 7))
plt.barh(ranked["Country"], ranked["Happiness_Score"], color=colours)
plt.axvline(average, color="black", linestyle="--")
plt.xlabel("Happiness score")
plt.title("Canada scores highest, South Africa lowest")
plt.legend(handles=[
    Patch(color="tab:blue", label="Above average"),
    Patch(color="tab:orange", label="Below average"),
    plt.Line2D([0], [0], color="black", linestyle="--", label=f"Average {average:.2f}"),
], loc="lower right")
plt.tight_layout()
plt.show()

# %% [markdown]
# **Answer:** Canada is highest at 7.34, about 2.2 points above the average of 5.17. South Africa is lowest at 3.53, about 1.6 points below. Ten countries sit above the average and ten below, with a clear gap between Australia (5.31) and Iceland (4.68). The bottom four (Sweden, Germany, Denmark, South Africa) are tightly packed between 3.5 and 3.6.

# %% [markdown]
# ## Q2: Does GDP go with happiness, and where does life expectancy fit?
#
# **Chart choice:** the relationship between two numbers, so a scatter plot. Colour adds life expectancy as a third variable. A grey trend line makes a flat or sloped pattern obvious.
#
# **Reading r:** the correlation coefficient runs from -1 to 1. Values near 0 mean no straight-line relationship.

# %%
plt.figure(figsize=(10, 7))
sns.regplot(data=df, x="GDP_per_Capita", y="Happiness_Score",
            scatter=False, ci=None, color="grey")
points = plt.scatter(df["GDP_per_Capita"], df["Happiness_Score"],
                     c=df["Healthy_Life_Expectancy"], cmap="viridis", s=90)
plt.colorbar(points, label="Healthy life expectancy")

# Default label sits up and to the right of the dot.
# These countries need a nudge because their dots are close together.
nudge = {
    "United States": (-8, -12, "right"),
    "Germany":       (-8, 6, "right"),
    "South Africa":  (8, -12, "left"),
}
for _, row in df.iterrows():
    dx, dy, align = nudge.get(row["Country"], (6, 6, "left"))
    plt.annotate(row["Country"],
                 (row["GDP_per_Capita"], row["Happiness_Score"]),
                 xytext=(dx, dy), textcoords="offset points",
                 ha=align, fontsize=8)

plt.xlabel("GDP per capita (scaled value)")
plt.ylabel("Happiness score")
plt.title("GDP shows almost no link with happiness (r = 0.01)")
plt.tight_layout()
plt.show()

df[["GDP_per_Capita", "Healthy_Life_Expectancy", "Happiness_Score"]].corr().round(2)

# %% [markdown]
# **Answer:** No. In this dataset, higher GDP per capita does not correspond to higher happiness (r = 0.01). Canada has the lowest GDP (0.60) but the highest happiness (7.34), while France has the highest GDP (1.57) and scores only 4.36. Healthy life expectancy has a weak positive link (r = 0.16), and the colours show no clear pattern.
#
# **Limits:** this is 20 countries, so the result applies to this sample only. A correlation near 0 means no straight-line pattern. The scatter shows no curved pattern either.

# %% [markdown]
# ## Q3: Which variables move together?
#
# **Chart choice:** comparing every pair of variables at once, so a correlation heatmap. Showing only the lower triangle avoids reading each pair twice, and the diagonal (each variable against itself) is hidden.
#
# **Colour:** red means two variables rise together, blue means one rises as the other falls, grey means no link.

# %%
corr = df.corr(numeric_only=True)
mask = np.triu(np.ones_like(corr, dtype=bool))   # hide the repeated upper half and diagonal

plt.figure(figsize=(10, 8))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f",
            cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Freedom and generosity have the strongest link (r = -0.56)")
plt.tight_layout()
plt.show()

# %% [markdown]
# ### How strong is "strong"? Check significance
#
# With only 20 countries, a correlation needs to be roughly 0.44 or stronger (positive or negative) to be statistically convincing. The table below lists the five strongest pairs with their p-values. A p-value below 0.05 is the usual threshold.

# %%
cols = df.columns[1:]
rows = []
for i, a in enumerate(cols):
    for b in cols[i + 1:]:
        r, p = stats.pearsonr(df[a], df[b])
        rows.append((a, b, round(r, 2), round(p, 3)))

pairs = pd.DataFrame(rows, columns=["Variable A", "Variable B", "r", "p_value"])
print("Pairs tested:", len(pairs))
pairs.sort_values("r", key=abs, ascending=False).head(5).reset_index(drop=True)

# %% [markdown]
# Only freedom and generosity passes (p = 0.01). Social support with corruption perception (r = 0.41, p = 0.07) and happiness with corruption perception (r = -0.34, p = 0.14) could be chance at this sample size. Because 21 pairs were tested, one strong-looking result can appear by luck, so treat -0.56 as a lead to investigate.
#
# ### Check the strongest pair with a scatter plot
#
# A single number can hide one or two unusual countries. The scatter plot shows whether the trend holds across the whole range.

# %%
plt.figure(figsize=(7, 5))
sns.regplot(data=df, x="Freedom_to_Make_Choices", y="Generosity")
plt.xlabel("Freedom to make choices")
plt.ylabel("Generosity")
plt.title("More freedom goes with less generosity (r = -0.56)")
plt.tight_layout()
plt.show()

# %% [markdown]
# **Answer:** the strongest relationship is between freedom to make choices and generosity (r = -0.56): countries with more freedom tend to score lower on generosity. The downward trend holds across the range, so no single country is creating it. It is loose, though. At freedom 0.6, generosity ranges from 0.11 to 0.52, and freedom explains about a third of the variation (r² ≈ 0.31).
#
# **Limits**
# - 20 countries and 21 pairs compared, so the result may not repeat in other data.
# - Correlation does not show cause. Both measures could depend on something this dataset does not include.

# %% [markdown]
# ## Summary
#
# | Question | Finding |
# |---|---|
# | Q1 | Canada highest (7.34), South Africa lowest (3.53), average 5.17. Ten countries above, ten below. |
# | Q2 | GDP has no link with happiness (r = 0.01). Life expectancy is weak (r = 0.16). |
# | Q3 | Freedom and generosity is the strongest pair (r = -0.56, p = 0.01). Other pairs are weaker and could be chance. |