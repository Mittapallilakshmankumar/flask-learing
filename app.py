#thisis thw siple code for the flask  and this is the one page routing 
# from flask import Flask
# app=Flask(__name__)
# @app.route("/")
# def home():
#     return "this sis first progrom of flask"
    
# if __name__=="__main__":
#      app.run(debug=True)
#######################################

#day1
# from flask import Flask
# app=Flask(__name__)
# @app.route("/home")
# def home():
#     return "this is the home page"

# @app.route("/login")
# def login():
#     return "this is the login page "

# @app.route("/signup")
# def signup():
#     return "this is the signup page"

# if __name__== "__main__":
#     app.run(debug=True)


##############################
# day2
# from flask import Flask
# app=Flask(__name__)
# @app.route("/home")
# def home():
#     return "this is my home"
# @app.route("/login")
# def login():
#     return "this is my login page "
# if __name__== "__main__":
#     app.run(debug=True)

#####################################
# from flask import Flask
# v=Flask(__name__)
# @v.route("/home")
# def home():
#     return "this is my home "
# @v.route("/login")
# def login():
#     return "thi is my login page"
# if __name__ == "__main__":
#     v.run(debug=True)

####################################

# day3
#topic:multiple routing 
# from flask import Flask
# app=Flask(__name__)
# @app.route("/home")
# def home():
#     return "this is my home"
# @app.route("/login")
# def login():
#     return "this is my login page"
# @app.route("/about")
# def about():
#     return "this is my about page"

# if __name__ == "__main__":
#     app.run(debug=True)

#########################
#day3 
# topic:dynamic routing
# from flask import Flask
# app=Flask(__name__)
# @app.route("/home")
# def home():
#     return "this is my home page"
# @app.route("/sign/<username>")
# def sign(username):
#     return f"this is my {username}"
# @app.route("/login/<loginname>")
# def login(loginname):
#     return f"this is my {loginname}"
# if __name__ =="__main__":
#     app.run(debug=True)

#####################################
# day3 practice 
# from flask import Flask
# app=Flask(__name__)
# @app.route("/home/<homename>")
# def home(homename):
#     return f"this is my home page  {homename}"
# @app.route("/login/<loginname>")
# def login(loginname):
#     return f"this is my login page {loginname}"
# if __name__ == "__main__":
#     app.run(debug=True) 

#######################################
#day3 practice 
from flask import Flask
app=Flask(__name__)
@app.route("/home")
def home():
    return "this is my home page "
@app.route("/login/<loginuser>")
def login(loginuser):
    return f"this is my login page user name is {loginuser}"
@app.route("/signup/<signupuser>")
def  signup(signupuser):
    return f"this is my signup user name  the user name is {signupuser}"
if __name__ == "__main__":
    app.run(debug=True)

#########################################
#day4