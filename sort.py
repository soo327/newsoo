# Marks = [10, 20 ,15, 9, 45]
# Marks.sort()
# print(Marks)
# Marks.sort(reverse=True)
# print(Marks)

Products = [
    {"id": 1, "title": "Fjallraven - Foldsack No. 1 Backpack, Fits 15 Laptops", "price": 109.95, "rating": {"rate": 3.9, "count": 120}},
    {"id": 2, "title": "Mens Casual Premium Slim Fit T-Shirts", "price": 22.3, "rating": {"rate": 4.1, "count": 259}},
    {"id": 3, "title": "Mens Cotton Jacket", "price": 55.99, "rating": {"rate": 4.7, "count": 500}},
    {"id": 4, "title": "Mens Casual Slim Fit", "price": 15.99, "rating": {"rate": 2.1, "count": 430}},
    {"id": 5, "title": "John Hardy Women's Legends Naga Gold & Silver Dragon Station Chain Bracelet", "price": 695, "rating": {"rate": 4.6, "count": 400}},
]

def sortby_rating(item):
    return item["rating"]["rate"]

Products.sort(key=sortby_rating)

for product in Products:
    print(product["id"], product["rating"]["rate"], product["title"])