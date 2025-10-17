from pyscript import display 

# string data type
restaurant_name = "All You Want"
owner="Sharlette Jane Elechosa"
order= "Dine-in available"

# integer data type
year_since= 2025

# float data type
tax_rate = 0.08

# float data type 
delivery = True
dine_in = True
takeout = False

# list data type
product_names = ["Spaghetti", "Adobo", "Musubi", "Mogu Mogu", "Alfredo", "Pesto", "Sinigang na Baboy", "Buffalo Wings", "Siomai", "Rice", "Kaldereta", "Bistek", "Fried Chicken", "Graham Balls", "Pepero", "Milky knots", "Four Seasons", "Iced tea", "Milo", "Coke"]

# tuple data type
business_hours = ("11:00AM") 
business_hours_second=("10:00PM")

# dictionary data type
menu = {
    "Spaghetti": 80,
    "Adobo": 120.00, 
    "Musubi": 60, 
    "Mogu Mogu": 50,
    "Alfredo": 80,
    "Pesto": 80, 
    "Sinigang na Baboy": 120,
    "Buffalo Wings": 120, 
    "Siomai": 60.00,
    "Rice": 20,
    "Kaldereta": 120.00,
    "Bistek": 120,
    "Fried Chicken": 120,
    "Graham balls": 20,
    "Pepero": 60,
    "Milky knots": 12,
    "Four Seasons": 20, 
    "Iced tea": 40.00,
    "Milo": 40.00,
    "Coke": 50,
} 

# set data type
common_allergens = {"gluten", "dairy", "nuts"}

display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

display(product_names[0], target="prod1")
display(f"P{menu['Spaghetti']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P{menu['Adobo']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"P{menu['Musubi']:.2f}", target="price3")

display(product_names[3], target="prod4")
display(f"P{menu['Mogu Mogu']:.2f}", target="price4")

display(product_names[4], target="prod5")
display(f"P{menu['Alfredo']:.2f}", target="price5")

display(product_names[5], target="prod6")
display(f"P{menu['Pesto']:.2f}", target="price6")

display(product_names[6], target="prod7")
display(f"P{menu['Sinigang na Baboy']:.2f}", target="price7")

display(product_names[7], target="prod8")
display(f"P{menu['Buffalo Wings']:.2f}", target="price8")

display(product_names[8], target="prod9")
display(f"P{menu['Siomai']:.2f}", target="price9")

display(product_names[9], target="prod10")
display(f"P{menu['Rice']:.2f}", target="price10")

display(product_names[10], target="prod11")
display(f"P{menu['Kaldereta']:.2f}", target="price11")

display(product_names[11], target="prod12")
display(f"P{menu['Bistek']:.2f}", target="price12")

display(product_names[12], target="prod13")
display(f"P{menu['Fried Chicken']:.2f}", target="price13")

display(product_names[13], target="prod14")
display(f"P{menu['Graham balls']:.2f}", target="price14")

display(product_names[14], target="prod15")
display(f"P{menu['Pepero']:.2f}", target="price15")

display(product_names[15], target="prod16")
display(f"P{menu['Milky knots']:.2f}", target="price16")

display(product_names[16], target="prod17")
display(f"P{menu['Four Seasons']:.2f}", target="price17")

display(product_names[17], target="prod18")
display(f"P{menu['Iced tea']:.2f}", target="price18")

display(product_names[18], target="prod19")
display(f"P{menu['Milo']:.2f}", target="price19")

display(product_names[19], target="prod20")
display(f"P{menu['Coke']:.2f}", target="price20")

display(f"From {business_hours} to {business_hours_second}", target="openingHours")
display(order, target="orderType")