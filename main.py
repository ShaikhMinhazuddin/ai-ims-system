import tkinter as tk
import pandas as pd
import random
from valueStore import *
from tkcalendar import Calendar,DateEntry
from tkinter import ttk
from tkinter import messagebox

mainWindow = tk.Tk()
mainWindow.geometry('800x600')
mainWindow.attributes('-fullscreen',True)
mainWindow.title('AI Enhanced POS')


#Main Logics

    # if productNameInfo and productBatchInfo and productQuantityInfo and productCategoriesCombo and productSubCategoryCombo and productCostPriceSpinner and productSellingPriceSpinner:
    #     productDetails = {
    #         "Product Name" : productNameInfo,
    #         "Product"
    #     }



#GUI Codes
def homePage():
    destroyPage()
    homePageFrame = tk.Frame(mainFrame)
    homePageFrame.pack()
    demoLabel = tk.Label(mainFrame,text='Welcome to the Home Page, Have a Nice transaction ')
    demoLabel.pack()

def addProductPage():
    destroyPage()
    def addDataIntoExcel():
        prodId = random.randint(1000,9999)
        prodName = productNameInfo.get()
        prodBatch = productBatchInfo.get()
        prodQty = int(productQuantityInfo.get())
        prodCat = productCategoriesCombo.get()
        prodSCat = productSubCategoryCombo.get()
        prodBrand = productBrandEntry.get()
        prodCost = float(productCostPriceSpinner.get())
        prodSell = float(productSellingPriceSpinner.get())
        prodInStock = productStockupDateEntry.get()
        prodMfg = productMfgDateEntry.get()
        prodExp = productExpDateEntry.get()
        completeProductDetail = {
            "Product ID": prodId,
            "Product Name" : prodName,
            "Product Brand": prodBrand,
            "Product Batch": prodBatch,
            "Product Quantity": prodQty,
            "Product Category": prodCat,
            "Product SubCategory": prodSCat,
            "Product Cost Price": prodCost,
            "Product Selling Price": prodSell,
            "Product Profit Margin": prodSell-prodCost,
            "Product Profit Percentage": (prodSell-prodCost)/prodCost,
            "Total Stock Cost" : prodCost * prodQty,
            "Product Manufacturing Date" : prodMfg,
            "Product Stockup Date": prodInStock,
            "Product Expiry Date": prodExp,
        }
        messagebox.showinfo("Success", "Product Added Successfully")
        print(completeProductDetail)
        

    addProductPageFrame = tk.Frame(mainFrame)
    addProductPageFrame.pack()

    productInfo = tk.LabelFrame(addProductPageFrame,text="Product Identification Details")
    productInfo.grid(row=0,column=0,padx=20,pady=20)

    productTypeDetails = tk.LabelFrame(addProductPageFrame,text="Product Type Details")
    productTypeDetails.grid(row=1,column=0,sticky='news',padx=20,pady=20)

    importantDates = tk.LabelFrame(addProductPageFrame,text="Product Date Details")
    importantDates.grid(row=3,column=0,sticky='news',padx=20,pady=20)

    productPriceDetail = tk.LabelFrame(addProductPageFrame,text="Product Price Details")
    productPriceDetail.grid(row=2,column=0,sticky='news',padx=20,pady=20)

    ProductName = tk.Label(productInfo,text="Product Name")
    ProductName.grid(row=0,column=0)
    ProductBatch = tk.Label(productInfo,text="Product Batch")
    ProductBatch.grid(row=0,column=1)
    ProductQuantity = tk.Label(productInfo,text="Product Quantity")
    ProductQuantity.grid(row=0,column=2)

    productNameInfo = tk.Entry(productInfo)
    productNameInfo.grid(row=1,column=0)
    productBatchInfo = tk.Entry(productInfo)
    productBatchInfo.grid(row=1,column=1)
    productQuantityInfo = tk.Spinbox(productInfo,from_=1,to=1000)
    productQuantityInfo.grid(row=1,column=2)
    
    for widget in productInfo.winfo_children():
        widget.grid_configure(padx=20,pady=5)


    def updateSubCat(event):
    # Clear the current values in the subcategory combobox
        productSubCategoryCombo["values"] = ()
    
    # Get the selected category from the category combobox
        choice = productCategoriesCombo.get()
    
    # Check if the selected category has subcategories, then update subcategory combobox
        if choice in productCategoryValues:
            productSubCategoryCombo['values'] = productCategoryValues[choice]
            productSubCategoryCombo.set('')


    
    productCategoriesLabel = tk.Label(productTypeDetails,text = "Product Category") 
    productCategoriesCombo= ttk.Combobox(productTypeDetails,text = "Category",values=list(productCategoryValues.keys()))
    productCategoriesLabel.grid(row=0,column=0)
    productCategoriesCombo.grid(row=1,column=0)
    productCategoriesCombo.bind("<<ComboboxSelected>>",updateSubCat)

    productSubCategoryLabel = tk.Label(productTypeDetails,text='Product SubCategory')
    productSubCategoryLabel.grid(row=0,column=1)
    productSubCategoryCombo = ttk.Combobox(productTypeDetails)
    productSubCategoryCombo.grid(row=1,column=1)
    productBrandLabel = tk.Label(productTypeDetails,text="Product Brand").grid(row=0,column=2)
    productBrandEntry = tk.Entry(productTypeDetails)
    productBrandEntry.grid(row=1,column=2)
    

    for widget in productTypeDetails.winfo_children():
        widget.grid_configure(padx=20,pady=5)

    productCostPriceLabel = tk.Label(productPriceDetail,text = "Cost Price")
    productSellingPriceLabel = tk.Label(productPriceDetail,text="Selling Price")
    productCostPriceLabel.grid(row=0,column=0)
    productSellingPriceLabel.grid(row=0,column=1)
    productCostPriceSpinner = tk.Spinbox(productPriceDetail,from_=0.99,to=100000000.99)
    productSellingPriceSpinner = tk.Spinbox(productPriceDetail,from_=0.99,to=100000000.99)
    productCostPriceSpinner.grid(row=1,column=0)
    productSellingPriceSpinner.grid(row=1,column=1)

    for widget in productPriceDetail.winfo_children():
        widget.grid_configure(padx=20,pady=5)

    productMfgDateLabel = tk.Label(importantDates,text="Product Mfg Date")
    productExpDateLabel = tk.Label(importantDates,text="Product Expiry Date")
    productStockupDateLabel = tk.Label(importantDates,text="Product Stockup Date")
    productMfgDateLabel.grid(row=0,column=0)
    productExpDateLabel.grid(row=0,column=1)
    productStockupDateLabel.grid(row=0,column=2)

    productMfgDateEntry = DateEntry(importantDates)
    productExpDateEntry = DateEntry(importantDates)
    productStockupDateEntry = DateEntry(importantDates)
    productMfgDateEntry.grid(row = 1,column=0)
    productExpDateEntry.grid(row = 1,column=1)
    productStockupDateEntry.grid(row = 1,column=2)

    for widget in importantDates.winfo_children():
        widget.grid_configure(padx=20,pady=5)

    #buttons
    addButtonForProduct = tk.Button(addProductPageFrame,text="Add Product",command=addDataIntoExcel)
    addButtonForProduct.grid(sticky='news',padx=20,pady=20)
    clearButtonForProduct = tk.Button(addProductPageFrame,text="Clear")
    clearButtonForProduct.grid(sticky='news',padx=20,pady=20)

def listProductPage():
    destroyPage()
    listProductPageFrame = tk.Frame(mainFrame)
    listProductPageFrame.pack()
    productListLabel = tk.Label(listProductPageFrame,text="Registered Products").grid(row=0,column=0)
    productListTreeView = ttk.Treeview(listProductPageFrame)
    productListTreeView['columns'] = list(df_products.columns)
    productListTreeView['show'] = 'headings'
    for col in df_products.columns:
        productListTreeView.heading(col, text=col)
        productListTreeView.column(col, anchor="w", width=75)
        
    for _, row in df_products.iterrows():
        productListTreeView.insert('', 'end', values=list(row))
    productListTreeView.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")

def createTransactionPage():
    destroyPage()
    createTransactionPageFrame = tk.Frame(mainFrame)
    createTransactionPageFrame.pack()
    
    personalInformation = tk.LabelFrame(createTransactionPageFrame, text= "Personal Information")
    personalInformation.grid(row=0,column=0,sticky='news',padx=20,pady=20)

    customerNameLabel = tk.Label(personalInformation,text="Customer Name")
    customerNameLabel.grid(row=0,column=0)
    customerEmailLabel = tk.Label(personalInformation,text="Billing Email")
    customerEmailLabel.grid(row=1,column=0)

    customerNameEntry = tk.Entry(personalInformation)
    customerNameEntry.grid(row=0,column=1)
    customerEmailEntry= tk.Entry(personalInformation)
    customerEmailEntry.grid(row=1,column=1)
    for widget in personalInformation.winfo_children():
        widget.grid_configure(padx=20,pady=5)

    transactionDetails = tk.LabelFrame(createTransactionPageFrame,text = "Transaction Details")
    transactionDetails.grid(row=1,column=0,sticky='news',padx=20,pady=20)
    productIdLabel = tk.Label(transactionDetails,text="Product ID")
    productIdLabel.grid(row=0,column=0)
    productQtyLabel = tk.Label(transactionDetails,text="Product Quantity")
    productQtyLabel.grid(row=0,column=1)
    productIdEntry = tk.Entry(transactionDetails)
    productIdEntry.grid(row=1,column=0)
    productQtyEntry = tk.Spinbox(transactionDetails,from_=1,to=100)
    productQtyEntry.grid(row=1,column=1)

    productAddButton = tk.Button(transactionDetails,text="Add Product")
    productAddButton.grid(row=2,column=1)
    for widget in transactionDetails.winfo_children():
        widget.grid_configure(padx=20,pady=5)

    billingDetails = tk.LabelFrame(createTransactionPageFrame,text="Billing Details")
    billingDetails.grid(row=2,column=0,sticky='news',padx=20,pady=20)
    billingItemsLabel = tk.Label(billingDetails,text="Billed Items").grid(row=0,column=0)
    billingItemEntry = ttk.Treeview(billingDetails).grid(row=1,column=0)
    recomendedItemLabel = tk.Label(billingDetails,text="Recomended Item List").grid(row=0,column=1)
    recomendedItemEntry = ttk.Treeview(billingDetails).grid(row=1,column=1)
    
    for widget in billingDetails.winfo_children():
        widget.grid_configure(padx=20,pady=5)

    getRecommendationButton = tk.Button(createTransactionPageFrame,text="Get Association").grid(row=3,column=0,sticky='news',padx=20,pady=0)
    createTransactionButton = tk.Button(createTransactionPageFrame,text="Generate Bill").grid(row=4,column=0,sticky='news',padx=20,pady=20)


def checkTransactionPage():
    destroyPage()
    checkTransactionPageFrame = tk.Frame(mainFrame)
    checkTransactionPageFrame.pack()
    transactionPageLabel = tk.Label(checkTransactionPageFrame,text = "Recorded Transaction").grid(row=0,column=0)
    transactionPageTreeView = ttk.Treeview(checkTransactionPageFrame).grid(row=1,column=0)

def addExistingStockPage():
    destroyPage()
    checkTransactionPageFrame = tk.Frame(mainFrame)
    checkTransactionPageFrame.pack()
    demoLabel = tk.Label(mainFrame,text='Hey, How you Doin! - check Transaction')
    demoLabel.pack()

def destroyPage():
    for frame in mainFrame.winfo_children():
        frame.destroy()

def toggleMenu():
    def collapseToggleMenu():
        toggleMenuFrame.destroy()
        toggleMenubtn.config(text='=')
        toggleMenubtn.config(command=toggleMenu)
        # mainFrame.place(x=200,y=50)

    toggleMenuFrame = tk.Frame(mainWindow,bg='#c3c3c3')
    toggleMenuFrame.place(x=0,y=50,height=mainWindow.winfo_height(),width= 200)
    addProductBtn = tk.Button(toggleMenuFrame, text = 'Add Product', width=30,command=addProductPage)
    addProductBtn.grid(row=0, column=0)
    listProductBtn = tk.Button(toggleMenuFrame,text='View Products',width=30,command=listProductPage)
    listProductBtn.grid(row=1, column=0)
    createTransactionBtn = tk.Button(toggleMenuFrame,text='Create Transaction',width=30, command=createTransactionPage)
    createTransactionBtn.grid(row=2, column=0)
    checkTransactionBtn = tk.Button(toggleMenuFrame,text='Transaction History',width=30, command=checkTransactionPage)
    checkTransactionBtn.grid(row=3, column=0)
    addExistingStockBtn = tk.Button(toggleMenuFrame,text='Add Stock Entry',width=30, command=addExistingStockPage)
    addExistingStockBtn.grid(row=4, column=0)

    toggleMenubtn.config(text='X')
    toggleMenubtn.config(command=collapseToggleMenu)

def toggleWindow():
    def enterFullScreen():
        mainWindow.attributes('-fullscreen',True)
        toggleScreen.config(text='>Exit Full Screen<')
        toggleScreen.config(command=toggleWindow)
    mainWindow.attributes("-fullscreen",False)
    toggleScreen.config(text="<Enter Full Screen>")
    toggleScreen.config(command=enterFullScreen)

def close():
    mainWindow.destroy()

navBar = tk.Frame(mainWindow,bg='#158aff',highlightbackground='white',highlightthickness=1,height=50)
navBar.pack(side=tk.TOP, fill= tk.X)

navBar.pack_propagate(False)

toggleMenubtn = tk.Button(navBar,text = '=',bg='#158aff',fg='white',font=('Bold',20),bd=0,activebackground='#158aff',activeforeground='white',command=toggleMenu)
toggleMenubtn.pack(side=tk.LEFT)
# navBar.pack_configure(height=50)

titleLabel = tk.Label(navBar,text="AI-Enhanced POS System",bg='#158aff',fg='white',font=('Bold',20))
titleLabel.pack(side=tk.LEFT)

closeButton = tk.Button(navBar,text="Close",bg='red',command=close).pack(side=tk.RIGHT)
toggleScreen = tk.Button(navBar,text='>Exit Full Screen<',command=toggleWindow)
toggleScreen.pack(side=tk.RIGHT)

mainFrame = tk.Frame(mainWindow,bg='white')
mainFrame.pack()

homePage()

mainWindow.mainloop()
