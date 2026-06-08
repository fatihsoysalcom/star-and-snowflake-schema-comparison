import pandas as pd

# --- Sample Data Generation ---
def generate_sales_data():
    # Fact table: Sales transactions
    sales = {
        'sale_id': [1, 2, 3, 4, 5, 6, 7, 8],
        'product_id': [101, 102, 101, 103, 102, 101, 104, 103],
        'customer_id': [1, 2, 1, 3, 2, 1, 4, 3],
        'store_id': [10, 11, 10, 12, 11, 10, 13, 12],
        'date': ['2023-01-15', '2023-01-16', '2023-01-17', '2023-01-18', '2023-01-19', '2023-01-20', '2023-01-21', '2023-01-22'],
        'quantity': [2, 1, 3, 1, 2, 1, 4, 1],
        'price': [10.50, 25.00, 10.50, 5.75, 25.00, 10.50, 8.00, 5.75]
    }
    return pd.DataFrame(sales)

def generate_dimension_data():
    # Dimension tables
    products = {
        'product_id': [101, 102, 103, 104],
        'product_name': ['Laptop', 'Keyboard', 'Mouse', 'Monitor'],
        'category_id': [1, 1, 2, 2]
    }
    categories = {
        'category_id': [1, 2],
        'category_name': ['Electronics', 'Accessories']
    }
    customers = {
        'customer_id': [1, 2, 3, 4],
        'customer_name': ['Alice', 'Bob', 'Charlie', 'David'],
        'city_id': [100, 101, 100, 102]
    }
    cities = {
        'city_id': [100, 101, 102],
        'city_name': ['New York', 'London', 'Paris']
    }
    stores = {
        'store_id': [10, 11, 12, 13],
        'store_name': ['Downtown', 'Uptown', 'Midtown', 'Suburb']
    }
    return (
        pd.DataFrame(products),
        pd.DataFrame(categories),
        pd.DataFrame(customers),
        pd.DataFrame(cities),
        pd.DataFrame(stores)
    )

# --- Schema Implementations ---

# Star Schema: Fact table directly linked to dimension tables.
# Dimension tables are denormalized.
def build_star_schema(sales_df, products_df, categories_df, customers_df, cities_df, stores_df):
    # Denormalize category into products for Star Schema
    products_star = pd.merge(products_df, categories_df, on='category_id', how='left')
    # Denormalize city into customers for Star Schema
    customers_star = pd.merge(customers_df, cities_df, on='city_id', how='left')

    # Merge fact with denormalized dimensions
    star_df = pd.merge(sales_df, products_star, on='product_id', how='left')
    star_df = pd.merge(star_df, customers_star, on='customer_id', how='left')
    star_df = pd.merge(star_df, stores_df, on='store_id', how='left')
    return star_df

# Snowflake Schema: Dimension tables are normalized, creating more tables.
def build_snowflake_schema(sales_df, products_df, categories_df, customers_df, cities_df, stores_df):
    # Merge fact with dimensions, keeping them normalized
    snowflake_df = pd.merge(sales_df, products_df, on='product_id', how='left')
    snowflake_df = pd.merge(snowflake_df, categories_df, on='category_id', how='left')
    snowflake_df = pd.merge(snowflake_df, customers_df, on='customer_id', how='left')
    snowflake_df = pd.merge(snowflake_df, cities_df, on='city_id', how='left')
    snowflake_df = pd.merge(snowflake_df, stores_df, on='store_id', how='left')
    return snowflake_df

# --- Demonstration ---
if __name__ == "__main__":
    sales_df = generate_sales_data()
    products_df, categories_df, customers_df, cities_df, stores_df = generate_dimension_data()

    print("--- Star Schema Example ---")
    star_schema_df = build_star_schema(sales_df, products_df, categories_df, customers_df, cities_df, stores_df)
    # Displaying a few columns to illustrate the denormalized nature
    print(star_schema_df[['sale_id', 'product_name', 'category_name', 'customer_name', 'city_name', 'store_name', 'quantity', 'price']].head())
    print("\nNotice how product_name, category_name, customer_name, city_name are directly in the main table.")

    print("\n--- Snowflake Schema Example ---")
    snowflake_schema_df = build_snowflake_schema(sales_df, products_df, categories_df, customers_df, cities_df, stores_df)
    # Displaying a few columns to illustrate the normalized nature
    print(snowflake_schema_df[['sale_id', 'product_name', 'category_name', 'customer_name', 'city_name', 'store_name', 'quantity', 'price']].head())
    print("\nNotice how category_name and city_name are in separate tables, requiring joins.")

    print("\n--- Query Example (Conceptual) ---")
    print("\nTo get total sales per category:\n")
    print("Star Schema Query (simpler joins):")
    # In a real DB, this would be a SQL query. Here, we simulate the join logic.
    star_category_sales = star_schema_df.groupby('category_name')['price'].sum()
    print(star_category_sales)

    print("\nSnowflake Schema Query (more joins):")
    # In a real DB, this would involve more explicit joins.
    snowflake_category_sales = snowflake_schema_df.groupby('category_name')['price'].sum()
    print(snowflake_category_sales)

    print("\nBoth schemas can answer the query, but the Star Schema often requires fewer joins for common analytical queries.")
