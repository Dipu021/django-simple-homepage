from django.shortcuts import render
from django.http import HttpResponse

def home_view(request):
    # print("home view called")
    html_code = """<h1>Welcome to Home Page</h1>
<p>This is the home page of our Django application.</p>
<p>Feel free to explore and enjoy your stay!</p>"""

    return HttpResponse(html_code)

def contact(request):
    # print("contact view called")
    html_code = """<h1>Contact Us</h1>
<p>If you have any questions, feel free to reach out to us!</p>"""

    return HttpResponse(html_code)

def about(request):
    # print("about view called")
    html_code = """<h1>About Us</h1>
<p>Learn more about our company and mission.</p>"""

    return HttpResponse(html_code)

products_list = ["Product A", "Product B", "Product C"]

def products(request):
    html_contents = ""
    for product in products_list:
        html_li = f"<li>{product}</li>"
        html_contents += html_li


    return HttpResponse(html_contents)

def view_product_details(request, product_id):
    
    product = products_list[product_id]

    html_contents = f"""

    <h1>{product} Details</h1>
    """
    return HttpResponse(html_contents)

def search_product_details(request, search_text):
    # case-insensitive matching: normalize both sides to lower-case
    q = search_text.strip().lower()
    searched_product = [p for p in products_list if q in p.lower()]

    if searched_product:
        html_contents = "".join(f"<li>{p}</li>" for p in searched_product)
    else:
        html_contents = "No products found matching your search."

    return HttpResponse(html_contents)
