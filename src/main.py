from extract import extract_data

FILE_PATH = "data/raw/sales_data.csv"

def main():
    sales_df = extract_data(FILE_PATH)

    print("Sales Data:")
    print(sales_df)

if __name__ == "__main__":
    main()