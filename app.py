from flask import Flask,render_template,redirect,request,url_for
import pandas as pd
import pickle
app=Flask(__name__)

@app.route("/",methods=["GET","POST"])
def home():
    

    if request.method=="POST":
        Square_Footage=float(request.form.get("Square_Footage"))
        Lot_Size=float(request.form.get("Lot_Size"))
        Garage_Size=float(request.form.get("Garage_Size"))
        number_of_room=int(request.form.get("number_of_room"))
        house_age=int(request.form.get("house_age"))

        dict={
            "Square_Footage":[Square_Footage],
            "Lot_Size":[Lot_Size],
            "Garage_Size":[Garage_Size],
            "number_of_room":[number_of_room],
            "house_age":[house_age]
        }
        df=pd.DataFrame(dict)

        with open("model.pkl", "rb") as file:
            model = pickle.load(file)

            price=model.predict(df)[0].astype(int)
        return render_template("price.html",price=price)

    return render_template("home.html")

if __name__=="__main__":
    app.run(debug=True)