productCategoryValues = {
        'Electronics': ["MobilePhone", "Laptop", "Headphones", "Speaker", "Accessories"]
        ,'Groceries':["Vegetables", "Fruits", "Pulses", " Dairy Item"]
        ,'Fashion':["Shirt","Trousers","Socks","Shoes","Dress","Suits", "Accessories"]
        ,'LifeStyle':[]
        ,'Pharmacy':[]
        }

import pandas as pd

# Hardcoded 50 values for each field
products_data = {
    'Product ID': [2700, 2701, 2702, 2703, 2704, 2705, 2706, 2707, 2708, 2709,
                   2710, 2711, 2712, 2713, 2714, 2715, 2716, 2717, 2718, 2719,
                   2720, 2721, 2722, 2723, 2724, 2725, 2726, 2727, 2728, 2729,
                   2730, 2731, 2732, 2733, 2734, 2735, 2736, 2737, 2738, 2739,
                   2740, 2741, 2742, 2743, 2744, 2745, 2746, 2747, 2748, 2749],
    'Product Name': ['Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones', 
                     'Speakers', 'Charger', 'USB Cable', 'Power Bank', 'Bluetooth Earbuds',
                     'Shirt', 'Trousers', 'Socks', 'Shoes', 'Dress', 
                     'Jacket', 'Scarf', 'Gloves', 'Sweater', 'Blouse',
                     'Vegetables', 'Fruits', 'Pulses', 'Dairy Item', 'Rice', 
                     'Wheat', 'Sugar', 'Salt', 'Spices', 'Flour',
                     'Painkiller', 'Cough Syrup', 'Bandages', 'Face Mask', 'First Aid Kit', 
                     'Tennis Racket', 'Football', 'Basketball', 'Cricket Bat', 'Baseball Glove',
                     'Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones', 
                     'Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones'],
    'Product Brand': ['Realme', 'Samsung', 'Apple', 'OnePlus', 'Xiaomi', 
                      'Sony', 'Anker', 'Bose', 'JBL', 'Sennheiser', 
                      'Nike', 'Adidas', 'Puma', 'Reebok', 'Levi\'s', 
                      'Zara', 'H&M', 'Uniqlo', 'Calvin Klein', 'Tommy Hilfiger', 
                      'Fresh Farms', 'Nature\'s Basket', 'Dairy Fresh', 'Grocery Mart', 'BigBasket', 
                      'Cipla', 'Patanjali', 'Himalaya', 'Dabur', 'Baidyanath', 
                      'Wilson', 'Adidas', 'Nike', 'Spalding', 'Kookaburra', 
                      'Realme', 'Samsung', 'Apple', 'OnePlus', 'Xiaomi', 
                      'Realme', 'Samsung', 'Apple', 'OnePlus', 'Xiaomi', 
                      'Sony', 'Anker', 'Bose', 'JBL', 'Sennheiser'],
    'Product Batch': ['Batch1', 'Batch2', 'Batch3', 'Batch4', 'Batch5', 
                      'Batch6', 'Batch7', 'Batch8', 'Batch9', 'Batch10',
                      'Batch11', 'Batch12', 'Batch13', 'Batch14', 'Batch15',
                      'Batch16', 'Batch17', 'Batch18', 'Batch19', 'Batch20',
                      'Batch21', 'Batch22', 'Batch23', 'Batch24', 'Batch25',
                      'Batch26', 'Batch27', 'Batch28', 'Batch29', 'Batch30',
                      'Batch31', 'Batch32', 'Batch33', 'Batch34', 'Batch35',
                      'Batch36', 'Batch37', 'Batch38', 'Batch39', 'Batch40',
                      'Batch41', 'Batch42', 'Batch43', 'Batch44', 'Batch45',
                      'Batch46', 'Batch47', 'Batch48', 'Batch49', 'Batch50'],
    'Product Quantity': [10, 15, 8, 20, 25, 12, 30, 18, 24, 22,
                         10, 15, 8, 20, 25, 12, 30, 18, 24, 22,
                         10, 15, 8, 20, 25, 12, 30, 18, 24, 22,
                         10, 15, 8, 20, 25, 12, 30, 18, 24, 22,
                         10, 15, 8, 20, 25, 12, 30, 18, 24, 22],
    'Product Category': ['Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics', 
                         'Electronics', 'Accessories', 'Accessories', 'Accessories', 'Accessories', 
                         'Fashion', 'Fashion', 'Fashion', 'Fashion', 'Fashion', 
                         'Fashion', 'Fashion', 'Fashion', 'Fashion', 'Fashion',
                         'Groceries', 'Groceries', 'Groceries', 'Groceries', 'Groceries', 
                         'Groceries', 'Groceries', 'Groceries', 'Groceries', 'Groceries', 
                         'Pharmacy', 'Pharmacy', 'Pharmacy', 'Pharmacy', 'Pharmacy', 
                         'Sports', 'Sports', 'Sports', 'Sports', 'Sports', 
                         'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics', 
                         'Electronics', 'Accessories', 'Accessories', 'Accessories', 'Accessories'],
    'Product SubCategory': ['Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones', 
                            'Speakers', 'Charger', 'USB Cable', 'Power Bank', 'Bluetooth Earbuds', 
                            'Shirt', 'Trousers', 'Socks', 'Shoes', 'Dress', 
                            'Jacket', 'Scarf', 'Gloves', 'Sweater', 'Blouse',
                            'Vegetables', 'Fruits', 'Pulses', 'Dairy Item', 'Rice', 
                            'Wheat', 'Sugar', 'Salt', 'Spices', 'Flour', 
                            'Painkiller', 'Cough Syrup', 'Bandages', 'Face Mask', 'First Aid Kit', 
                            'Tennis Racket', 'Football', 'Basketball', 'Cricket Bat', 'Baseball Glove',
                            'Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones', 
                            'Smartphone', 'Laptop', 'Tablet', 'Smartwatch', 'Headphones'],
    'Product Cost Price': [100, 200, 150, 120, 80, 60, 25, 15, 35, 40, 
                           100, 200, 150, 120, 80, 60, 25, 15, 35, 40, 
                           100, 200, 150, 120, 80, 60, 25, 15, 35, 40, 
                           100, 200, 150, 120, 80, 60, 25, 15, 35, 40, 
                           100, 200, 150, 120, 80, 60, 25, 15, 35, 40],
    'Product Selling Price': [120, 220, 170, 140, 90, 70, 40, 25, 45, 55, 
                              120, 220, 170, 140, 90, 70, 40, 25, 45, 55, 
                              120, 220, 170, 140, 90, 70, 40, 25, 45, 55, 
                              120, 220, 170, 140, 90, 70, 40, 25, 45, 55, 
                              120, 220, 170, 140, 90, 70, 40, 25, 45, 55],
    'Product Profit Margin': [20, 15, 10, 25, 30, 5, 10, 20, 15, 25, 
                              20, 15, 10, 25, 30, 5, 10, 20, 15, 25, 
                              20, 15, 10, 25, 30, 5, 10, 20, 15, 25, 
                              20, 15, 10, 25, 30, 5, 10, 20, 15, 25, 
                              20, 15, 10, 25, 30, 5, 10, 20, 15, 25],
    'Product Profit Percentage': [15, 12, 8, 20, 25, 4, 10, 18, 12, 20, 
                                  15, 12, 8, 20, 25, 4, 10, 18, 12, 20, 
                                  15, 12, 8, 20, 25, 4, 10, 18, 12, 20, 
                                  15, 12, 8, 20, 25, 4, 10, 18, 12, 20, 
                                  15, 12, 8, 20, 25, 4, 10, 18, 12, 20],
}

# Create a DataFrame
df_products = pd.DataFrame(products_data)

# Display the DataFrame
print(df_products)
