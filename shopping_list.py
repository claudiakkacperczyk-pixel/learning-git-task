# Lista zakupow w roznych sklepach
shopping_list = {
    "Biedronka": ["mleko", "chleb", "maslo"],
    "Lidl": ["jablka", "jogurt"],
    "Rossmann": ["szampon", "mydlo", "pasta do zebow"]
}

for sklep, produkty in shopping_list.items():
    print("Ide do " + sklep.upper() + " i kupuje tam " + ", ".join([p.upper() for p in produkty]))

total = sum(len(produkty) for produkty in shopping_list.values())
print("W sumie kupuje " + str(total) + " produktow.")
shopping_dict["lidl"] = ["ser", "szynka", "jabłka"]
shopping_dict["kaufland"] = ["makaron", "pomidor", "oliwa"]

for shop, items in shopping_dict.items():
    print(f"Idę do {shop.upper()} i kupuję tam {[item.upper() for item in items]}")


total_items = sum(len(items) for items in shopping_dict.values())
print(f"W sumie kupuję {total_items} produktów.")

print("Pozdrowienia dla Mentora!")
