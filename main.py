from flask import Flask, render_template, request

app = Flask(__name__)

#Home Page 
@app.route("/")
def HomePage():
  return render_template("index.html",newFavouritePerson = ["Silvia","Mimi","Helen","Loren"])

#Login
@app.route("/login", methods=["GET","POST"])
def handleForm():
  if request.method == "POST":
    email = request.form['email']
    password = request.form['password']
    return f"<h4> I stole your info hahahha! {email}, {password}</h4>"
  return render_template("login.html")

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

if __name__ == '__main__':
  app.run(debug=True) 
