import pandas as pd


file_name = "sales_data_sample.csv"
# Check if the file exists and read it into a DataFrame
encoding = "latin1"

try:
    with open(file_name, "rb") as file:
        print(f"File '{file_name}' found and is ready to be read.")
except FileNotFoundError:
    print(f"File '{file_name}' not found. Please check the file path.")
    exit()

# Close the file after checking
file.close()
df = pd.read_csv(file_name, encoding=encoding)

print(df.head())
print(df.info())
print(df.describe())

df.columns = (
    df.columns.str.strip()  # Remove leading/trailing whitespace
    .str.lower()  # Convert to lowercase
    .str.replace(" ", "_")  # Replace spaces with underscores
    .str.replace("(", "")  # Remove opening parentheses
    .str.replace(")", "")  # Remove closing parentheses
    .str.replace("[^a-z0-9_]", "", regex=True)  # Remove special characters except underscores
)
print((df.columns))
# Column not necessary for analysis
list_col_not = ["phone", "addressline1", "addressline2", "postalcode",
                "contactlastname", "contactfirstname"]
df = df.drop(columns=list_col_not)
print(df.info())

# Count the number of missing values in each column
missing_values = df.isnull().sum()
print("Missing values in each column:")
print(missing_values)

# Fill missing value in Territory with other value
df['territory'] = df['territory'].where(df['country'] != 'USA',
                                        other='Americas')

print(df['territory'].value_counts())

# We can work only with city for location
df = df.drop(columns=['state'])

print(df.info())
print(df.head())

# We search for duplicates
duplicates = df.duplicated()
print(f"Number of duplicate rows: {duplicates.sum()}")
df = df.drop_duplicates()
print(f"DataFrame shape after removing duplicates: {df.shape}")
print(df.info())
print(df.head())
# We can convert data and detect outliers but only we make a Dashboard


#Export cleaned data
df.to_csv("cleaned_sales_data.csv", index=False)
