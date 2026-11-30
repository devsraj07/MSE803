import pandas as pd

sales =pd.DataFrame({"month": ["January", "February", "March", "April", "May", "June"],
                     "revenue": [80000, 85000, 82000, 95000, 110000, 130000],
                     "sold_products": [400, 420, 410, 450, 500, 550]
                     })

'Part A'
print("Total sales revenue for the six months:")
print(sales["revenue"].sum())

print("Average sales revenue per month:")
print(sales["revenue"].mean())

print("Month with the highest sales revenue:")
print(sales.loc[sales["revenue"] == sales["revenue"].max(), "month"].iloc[0])

print("Month with the lowest sales revenue:")
print(sales.loc[sales["revenue"] == sales["revenue"].min(), "month"].iloc[0])

print("Total number of products sold:")
print(sales["sold_products"].sum())

print ("Average revenue per product for each month:")
for index, row in sales.iterrows():
    print(f"{row['month']}: ${row['revenue'] / row['sold_products']:.2f} per product")

print("Percentage increase in revenue from January to June:")
january_revenue = sales.loc[sales["month"] == "January", "revenue"].iloc[0]
june_revenue = sales.loc[sales["month"] == "June", "revenue"].iloc[0]
percentage_increase = ((june_revenue - january_revenue) / january_revenue) * 100
print(f"{percentage_increase:.2f}%") 

print("Part B")

print("Did revenue increase every month?", 
      all(sales["revenue"].diff().dropna() > 0))
print("Month experenced a decline in revenue compared to the previous month:",
      sales.loc[sales["revenue"].diff() < 0, "month"].tolist())
print("Revenue change between February and March, in dollars and percentage:",
        (sales.loc[sales["month"] == "March", "revenue"].iloc[0] - sales.loc[sales["month"] == "February", "revenue"].iloc[0]).round(2),
        ((sales.loc[sales["month"] == "March", "revenue"].iloc[0] - sales.loc[sales["month"] == "February", "revenue"].iloc[0]) / sales.loc[sales["month"] == "February", "revenue"].iloc[0] * 100).round(2)
        )
print("Number of products sold increase between January and June?",
      sales.loc[sales["month"] == "June", "sold_products"].iloc[0] > sales.loc[sales["month"] == "January", "sold_products"].iloc[0])

print("Average revenue per product increase from January to June:", 
      ((sales.loc[sales["month"] == "June", "revenue"].iloc[0] / sales.loc[sales["month"] == "June", "sold_products"].iloc[0]) 
      - (sales.loc[sales["month"] == "January", "revenue"].iloc[0] / sales.loc[sales["month"] == "January", "sold_products"].iloc[0])).round(2))

"Part C: Business interpretation"
#1. Identify three key findings about the company's sales performance.
# Finding 1: The total sales revenue for the six months was $600,000, with an average monthly revenue of $100,000. The month with the highest sales revenue was June, while the month with the lowest sales revenue was January.
# Finding 2: The total number of products sold over the six months was 2,730, with an average revenue per product of $219.18. The average revenue per product increased from January to June, indicating that the company was able to sell its products at a higher price point
# Finding 3: The revenue increased every month, with a percentage increase of 62.5% from January to June. However, there was a decline in revenue between February and March, which may indicate a seasonal trend or a temporary dip in demand. The company should investigate the reasons for this decline and take steps to address any underlying issues.

#2. Explain whether revenue growth appears to be associated with increasing sales volume, increasing average revenue per product, or both. 
# Revenue growth appears to be associated with both increasing sales volume and increasing average revenue per product. 
# The total number of products sold increased from 400 in January to 550 in June, indicating that the company was able to sell more products over time. 
# Additionally, the average revenue per product increased from $200 in January to $236.36 in June, indicating that the company was able to sell its products at a higher price point. 
# Therefore, both factors contributed to the overall revenue growth.

#3. Recommend two actions the company could take to improve its sales performance.
# Action 1: The company could invest in marketing and advertising campaigns to increase brand awareness and attract new customers. 
# Action 2: The company could analyze its pricing strategy and consider adjusting prices to optimize revenue.