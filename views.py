from flask import Blueprint, render_template, request

views = Blueprint(__name__, "views")

recipes = [
    {"name": "Idli", "category": "Breakfast"},
    {"name": "Poori", "category": "Breakfast"},
    {"name": "Wada", "category": "Breakfast"},
    {"name": "Dosa", "category": "Breakfast"},
    {"name": "Upma", "category": "Breakfast"},

    {"name": "Coconut Rice", "category": "Rice"},
    {"name": "Lemon Rice", "category": "Rice"},
    {"name": "Jeera Rice", "category": "Rice"},
    {"name": "Bagara Rice", "category": "Rice"},
    {"name": "Curd Rice", "category": "Rice"},

    {"name": "Masala Brinjal", "category": "Veg"},
    {"name": "Potato", "category": "Veg"},
    {"name": "Lady Fingers", "category": "Veg"},
    {"name": "Cabbage", "category": "Veg"},
    {"name": "Cauliflower", "category": "Veg"},

    {"name": "Chicken", "category": "Non-Veg"},
    {"name": "Mutton", "category": "Non-Veg"},
    {"name": "Fish", "category": "Non-Veg"},
    {"name": "Prawn", "category": "Non-Veg"}
    ]

@views.route("/")
def home():
    return render_template("index.html")

@views.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

@views.route("/contactus")
def contactus():
    return render_template("contactus.html")

@views.route("/breakfast")
def breakfast():
    return render_template("breakfast.html")

@views.route("/rice")
def rice():
    return render_template("rice.html")

@views.route("/vegrecipes")
def veg():
    return render_template("vegrecipes.html")

@views.route("/nonvegrecipes")
def nonveg():
    return render_template("nonvegrecipes.html")

@views.route("/search")
def search():

    query = request.args.get("q", "").lower()

    results = []

    if query:
        results = [
            recipe
            for recipe in recipes
            if query in recipe["name"].lower()
        ]

    return render_template(
        "search.html",
        query=query,
        results=results
    )