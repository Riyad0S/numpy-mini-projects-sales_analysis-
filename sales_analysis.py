import numpy as np

# each row is a product, each column is a month
sales = np.array([
                 [120, 140, 150],
                 [90, 100, 110],
                 [200, 180, 220],
                 [75, 85, 95],
                 [160, 170, 180]])
print("Sales table:\n", sales)
print("--" * 50)

average_sales_product = np.mean(sales, axis = 1)
print("Average sale per product:", average_sales_product)
print("--" * 50)

average_sales_month = np.mean(sales, axis = 0)
print("Average sale per month:", average_sales_month)
print("--" * 50)

highest_sale = np.max(sales)
print("Highest sale:",highest_sale)
print("--" * 50)

lowest_sale = np.min(sales)
print("Lowest sale:", lowest_sale)
print("--" * 50)

overall_average_sales = np.mean(sales)
print("Average sales:", overall_average_sales)
print("--" * 50)

print("Sales that are above 150:", average_sales_product >= 150)
print("--" * 50)

new_sales = sales * 1.10
print("Sales table after increase by 10%:\n", new_sales)
print("--" * 50)

rounded_sales = np.round(new_sales)
print("Sales after rounding:\n", rounded_sales)
print("--" * 50)

best_selling_product = np.argmax(average_sales_product)
print("Best selling product is product:", best_selling_product + 1)
print("Sales:", new_sales[best_selling_product])
print("Average:", np.mean(new_sales[best_selling_product]))
print("--" * 50)
