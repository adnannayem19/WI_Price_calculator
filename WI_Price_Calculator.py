
def source_Site():
    sourceSite = input("Please input the source site: ").strip()
    
    if sourceSite == "IE" or sourceSite.title() == "Ireland":
        sourceSiteValue = 1.23
    elif sourceSite == "BE" or sourceSite.title() == "Belgium" or sourceSite == "BEFR":
        sourceSiteValue = 1.21
    elif sourceSite == "DE" or sourceSite.title() == "Germany":
        sourceSiteValue = 1.19
    elif sourceSite == "FR" or sourceSite.title() == "France":
        sourceSiteValue = 1.20
    elif sourceSite == "IT" or sourceSite.title() == "Italy":
        sourceSiteValue = 1.22
    elif sourceSite == "ES" or sourceSite.title() == "Spain":
        sourceSiteValue = 1.21
    elif sourceSite == "HK" or sourceSite.title() == "Hongkong":
        sourceSiteValue = 1
    elif sourceSite == "SG" or sourceSite.title() == "Singapore":
        sourceSiteValue = 1.09
    elif sourceSite == "AT" or sourceSite.title() == "Austria":
        sourceSiteValue = 1.20
    else:
        print("Please enter correct site\nIf you use 2 letter then both should be in block letters")
    
    return sourceSiteValue


def translated_Site():
    translatedSite = input("Please input the translated site: ").strip()

    if translatedSite == "IE" or translatedSite.title() == "Ireland":
        translatedSiteValue = 1.23
    elif translatedSite.title() == "BE" or translatedSite.title() ==  "Belgium" or translatedSite ==  "BEFR":
        translatedSiteValue = 1.21
    elif translatedSite== "DE" or translatedSite.title() ==  "Germany":
        translatedSiteValue = 1.19
    elif translatedSite == "FR" or translatedSite.title() ==  "France":
        translatedSiteValue = 1.20
    elif translatedSite == "IT" or translatedSite.title() ==  "Italy":
        translatedSiteValue = 1.22
    elif translatedSite == "ES" or translatedSite.title() ==  "Spain":
        translatedSiteValue = 1.21
    elif translatedSite == "HK" or translatedSite.title() ==  "Hongkong":
        translatedSiteValue = 1
    elif translatedSite == "SG" or translatedSite.title() ==  "Singapore":
        translatedSiteValue = 1.09
    elif translatedSite == "AT" or translatedSite.title() ==  "Austria":
        translatedSiteValue = 1.20
    else:
        print("Please enter correct site\nIf you use 2 letter then both should be in block letters")
    
    return translatedSiteValue


def price_Increse():
    priceIncrease = input("Please input the price increase: ")

    if priceIncrease == "":
        priceIncreaseValue = 1
    else:
        priceIncreaseValue = 1+float((priceIncrease/100))
    
    return priceIncreaseValue

def shipping_Cost():
    
    shippingCost = input("Please input the shipping cost: ")

    if shippingCost == "":
        shippingCostValue = 0
    else:
        shippingCostValue = float(shippingCost)
    
    return shippingCostValue



def WI_calculate():

    Price = float(input("Please input the price of the item: "))
        
    sourceSiteValue = source_Site()
    translatedSiteValue = translated_Site()
    priceIncreaseValue = price_Increse()
    shippingCostValue = shipping_Cost()

    result =(Price/sourceSiteValue)*translatedSiteValue*priceIncreaseValue+shippingCostValue
    #return result
    print(result)

WI_calculate()






