# A store's information function
def analyze_sales(sales_amounts_list):

    # Total Sales
    total_sales = sum(sales_amounts_list)
    
    # Average Sales
    average_sales = total_sales / len(sales_amounts_list)

    # Highest sales amount
    highest_sales = max(sales_amounts_list)

    # Minimum sales amount
    minimum_sales = min(sales_amounts_list)

    # List of Sales Information
    list_information = {
        "Total Sales" : total_sales,
        "Average Sales" : average_sales,
        "Highest sales amount" : highest_sales,
        "Minimum sales amount" : minimum_sales
    }

    return list_information



sales = []

while True:
    try:
        user_sales = int(input("Enter new sales(exit 0):"))

        if user_sales == 0:
            break

        sales.append(user_sales)
    except ValueError:
        print("Invalid input!")


if sales :
    final_information = analyze_sales(sales)
    print(final_information)
else:
    print("The sales list is empty!")