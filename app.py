# in the name of god

from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from DQL import get_admin_by_username,get_categories_data,get_foods_data,get_category_name,get_food_data_by_id,get_foods_data_by_category_data
from DML import insert_food_data,delete_food_data,update_food_data
import config
from texts import text
from werkzeug.utils import secure_filename
import os
import uuid
app = Flask(__name__)
app.config["SECRET_KEY"] =config.SECRET_KEY
UPLOAD_FOLDER = os.path.join("static", "images", "products")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}


def allowed_file(filename):
    if "." not in filename:
        return False
    extension = filename.rsplit(".", 1)[1].lower()
    return extension in ALLOWED_EXTENSIONS

@app.route("/")
def home():
    categories = get_categories_data()
    popular_foods = get_foods_data()
    for food in popular_foods:
        food["category_name"] = get_category_name(food["category_id"])
    return render_template("home.html",categories=categories,popular_foods=popular_foods)
    
@app.route("/menu")
def menu():
    category_id = request.args.get("category_id")
    if category_id:
        foods = get_foods_data_by_category_data(category_id)
    else:
        foods = get_foods_data()
    for food in foods:
        food["category_name"] = get_category_name(food["category_id"])
    return render_template("menu.html",foods=foods)

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        admin = get_admin_by_username(username)
        if admin:
            hashed_password = admin["password"]
            if check_password_hash( hashed_password, password):
                session["admin_id"] = admin["admin_id"]
                session["admin_username"] = admin["username"]
                flash( text["welcome"], "success")
                return redirect( url_for("admin_dashboard"))
        flash(text["invalid login"], "error" )
        return redirect( url_for("admin_login"))
    return render_template( "admin/login.html")

def is_admin_logged_in():
    return "admin_id" in session

@app.route("/admin/dashboard")
def admin_dashboard():
    if not is_admin_logged_in():
        flash(text["first login please"],"error")
        return redirect(url_for("admin_login"))
    foods = get_foods_data()
    for food in foods:
        food["category_name"] = get_category_name(food["category_id"])
    return render_template("admin/dashboard.html",foods=foods)

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    flash( text["log out successfully"], "success" )
    return redirect( url_for("admin_login"))
    
@app.route("/admin/foods/add",methods=["POST","GET"])
def add_food():
    if not is_admin_logged_in(): 
        flash(text["first login please"], "error")
        return redirect( url_for("admin_login"))
    categories=get_categories_data()
    if request.method=="POST":
        name=request.form["name"]
        category_id=request.form["category"]
        description=request.form["description"]
        price=request.form["price"]
        status=request.form["status"]
        image = request.files["image"]
        if not allowed_file(image.filename):
            flash(text["dont allowed image format"], "error")
            return redirect(url_for("add_food"))
        filename = secure_filename(image.filename)
        unique_filename = (f"{uuid.uuid4().hex}_{filename}" )
        image.save( os.path.join( app.config["UPLOAD_FOLDER"], unique_filename ) )
        result=insert_food_data(category_id,name,description,price,unique_filename,status)
        if result:
            flash(text["insert successfully"], "success")
            return redirect(url_for("add_food"))
    return render_template( "admin/add_food.html",categories=categories )

@app.route("/admin/foods")
def manage_foods():
    if not is_admin_logged_in():
        flash(text["first login please"],"error")
        return redirect(url_for("admin_login"))
    foods = get_foods_data()
    for food in foods:
        food["category_name"]=get_category_name(food["category_id"])
    return render_template("admin/manage_foods.html",foods=foods)
    
@app.route( "/admin/foods/<int:food_id>/edit", methods=["GET", "POST"])
def edit_food(food_id):
    food = get_food_data_by_id(food_id)
    if not food:
        flash(text["didnt find food"],"error")
        return redirect(url_for("manage_foods"))
    categories = get_categories_data()
    if request.method == "POST":
        name = request.form["name"]
        category_id = request.form["category"]
        description = request.form["description"]
        price = request.form["price"]
        status = request.form["status"]
        image = request.files.get("image")
        if image and image.filename != "":
            if not allowed_file(image.filename):
                flash(text["dont allowed image format"],"error")
                return redirect(url_for( "edit_food", food_id=food_id))
            filename = secure_filename(image.filename)
            unique_filename = (f"{uuid.uuid4().hex}_{filename}")
            image.save(os.path.join(app.config["UPLOAD_FOLDER"],unique_filename))
            image_filename = unique_filename
        else:
            image_filename = food["image"]
        result = update_food_data(category_id, name, description, price, image_filename, status, food_id)
        if result:
            flash(text["update successfully"],"success")
            return redirect(url_for("manage_foods") )
        flash(text["update unsuccessfully"],"error" )
    return render_template( "admin/edit_food.html", food=food, categories=categories)


@app.route("/admin/foods/<int:food_id>",methods=["GET","POST"])
def delete_food(food_id):
    result=delete_food_data(food_id)
    if result:
        flash(text["successfully delete"],"success")
        redirect(url_for("manage_foods"))
    else:
        flash(text["unsuccessfully delete"],"error")
        return redirect(url_for("manage_foods"))
    foods = get_foods_data()
    for food in foods:
        food["category_name"]=get_category_name(food["category_id"])
    return render_template("admin/manage_foods.html" ,foods=foods)


if __name__ == "__main__":
    app.run(debug=True)