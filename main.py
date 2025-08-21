from flask import Flask

app = Flask(__name__)

#Home Page 
@app.route("/")
def HomePage():
  return'<h2>This is my website</h2>'

listOfProducts = ["Airpod", "Ipad", "Laptop"] #STORAGE

#Get product
@app.route("/products") #API  (REQUEST - GET )
def getProducts(): 
  result = ""
  for product in listOfProducts: #LOGIC / DATA COMMUNICATION
    result += f"<p>{product}<p>"
  return result


#variable rules 
#get a specific category of products  products/clothes
@app.route("/products/<category>")
def getCategoryProducts(category):
  if category == "shoes":
    return "<p>Airforce 1, Sandals, Jordans, Sliders</p>"
  elif category == "Electronics":
    return "<p>airpods, Ipad, Lpatops</p>"
  else:
    return "<p>Sorry not available</p>"

# GET: request data from a  specific resource
# POST: create a resource 
# PUT/Patch: update a resource 
# DELETE: delete a resource 
#DATA SRORAGE, DATA COMMUNICATION, LOGIC, AUTHENTICATION , API


#Get product
# @app.route("/")
# def getProduct():
#   return["Airpod", "Ipad", "Bracelet"]


