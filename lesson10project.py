import pandas as pd
import matplotlib.pyplot as plt

# ============================================
# CO2 Emissions Data Visualization
# Environmental Survey Team Analysis
# ============================================

# Sample dataset creation (replace with actual dataset loading)
# Dataset structure: Fuel Type, Vehicle Class, CO2 Emissions, etc.
data = {
    'Vehicle_ID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Fuel_Type': ['Petrol', 'Diesel', 'Petrol', 'Electric', 'Diesel', 
                  'Hybrid', 'Petrol', 'Diesel', 'Electric', 'Hybrid'],
    'Vehicle_Class': ['Sedan', 'SUV', 'Hatchback', 'Sedan', 'SUV',
                      'Hatchback', 'Sedan', 'SUV', 'Hatchback', 'Sedan'],
    'CO2_Emissions': [120, 180, 110, 0, 200, 95, 130, 190, 0, 100],
    'Engine_Size': [1.5, 2.0, 1.2, 0.0, 2.5, 1.4, 1.6, 2.2, 0.0, 1.5],
    'Year': [2020, 2019, 2021, 2022, 2018, 2023, 2020, 2019, 2022, 2023]
}

# Create DataFrame
df = pd.DataFrame(data)

print("=" * 60)
print("CO2 EMISSIONS DATASET ANALYSIS")
print("=" * 60)

# Task 1: Check for null values
print("\n1. NULL VALUE CHECK:")
null_values = df.isnull().sum()
print(null_values)
if null_values.sum() > 0:
    print("\nHandling null values...")
    # Fill numeric nulls with mean, categorical with mode
    for col in df.columns:
        if df[col].isnull().sum() > 0:
            if pd.api.types.is_numeric_dtype(df[col]):
                df[col].fillna(df[col].mean(), inplace=True)
            else:
                df[col].fillna(df[col].mode()[0], inplace=True)
    print("Null values handled successfully!")
else:
    print("\nNo null values found in the dataset.")

# Task 2: Check dataset details
print("\n2. DATASET DETAILS:")
print("\nDataset Info:")
print(df.info())

print("\nDataset Description:")
print(df.describe(include='all'))

print("\nFeature Types:")
for col in df.columns:
    print(f"{col}: {df[col].dtype}")

# Task 3: Create pie chart for Fuel Type
print("\n3. CREATING PIE CHART FOR FUEL TYPE...")
fuel_counts = df['Fuel_Type'].value_counts()

plt.figure(figsize=(10, 6))
plt.subplot(2, 2, 1)

# Create basic pie chart
plt.pie(fuel_counts, labels=fuel_counts.index, autopct='%1.1f%%')
plt.title('CO2 Emissions by Fuel Type')

# Task 4: Customize pie chart with wedge props
print("4. CUSTOMIZING FUEL TYPE PIE CHART WITH WEDGE PROPS...")
plt.subplot(2, 2, 2)

# Custom colors and explode for better visualization
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0']
explode = [0.05] * len(fuel_counts)  # Slightly separate all slices

# Wedge properties: edgecolor, linewidth, linestyle
wedgeprops = {
    'edgecolor': 'white',
    'linewidth': 2,
    'linestyle': '-',
    'antialiased': True
}

plt.pie(fuel_counts, 
        labels=fuel_counts.index, 
        autopct='%1.1f%%',
        colors=colors,
        explode=explode,
        wedgeprops=wedgeprops,
        shadow=True,
        startangle=90)
plt.title('Customized Fuel Type Distribution\n(With Wedge Properties)')

# Task 5: Create pie chart for Vehicle Class
print("5. CREATING PIE CHART FOR VEHICLE CLASS...")
plt.subplot(2, 2, 3)

vehicle_counts = df['Vehicle_Class'].value_counts()
plt.pie(vehicle_counts, labels=vehicle_counts.index, autopct='%1.1f%%')
plt.title('CO2 Emissions by Vehicle Class')

# Task 6: Display CO2 emissions using line plot
print("6. CREATING LINE PLOT FOR CO2 EMISSIONS...")
plt.subplot(2, 2, 4)

plt.plot(df['Vehicle_ID'], df['CO2_Emissions'], 
         marker='o', 
         linestyle='-', 
         color='red',
         linewidth=2,
         markersize=8)
plt.title('CO2 Emissions by Vehicle')
plt.xlabel('Vehicle ID')
plt.ylabel('CO2 Emissions (g/km)')
plt.grid(True, linestyle='--', alpha=0.7)

# Adjust layout and display
plt.tight_layout()
plt.suptitle('Environmental Survey: CO2 Emissions Analysis', 
             fontsize=16, fontweight='bold', y=1.02)

print("\nAll visualizations created successfully!")
print("=" * 60)

# Save the plot
plt.savefig('co2_emissions_analysis.png', dpi=300, bbox_inches='tight')
print("\nPlot saved as 'co2_emissions_analysis.png'")

# Show the plot
plt.show()

# Additional analysis
print("\n" + "=" * 60)
print("ADDITIONAL INSIGHTS")
print("=" * 60)

print("\nCO2 Emissions Summary by Fuel Type:")
print(df.groupby('Fuel_Type')['CO2_Emissions'].agg(['mean', 'min', 'max']))

print("\nCO2 Emissions Summary by Vehicle Class:")
print(df.groupby('Vehicle_Class')['CO2_Emissions'].agg(['mean', 'min', 'max']))

print("\nTop 3 Vehicles with Highest CO2 Emissions:")
print(df.nlargest(3, 'CO2_Emissions')[['Vehicle_ID', 'Fuel_Type', 'Vehicle_Class', 'CO2_Emissions']])

print("\nBottom 3 Vehicles with Lowest CO2 Emissions:")
print(df.nsmallest(3, 'CO2_Emissions')[['Vehicle_ID', 'Fuel_Type', 'Vehicle_Class', 'CO2_Emissions']])

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)