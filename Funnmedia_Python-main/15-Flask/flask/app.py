from flask import Flask
'''
It Creates an instance of the Flask class.
Which will be your WSGI(Web Server GateWay Interface) application.
'''
# WSGI Application
app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this best Flask course!. So you Can Join the Course"
    
@app.route("/index")
def index():
    return "Welcome to Index Page"
    

    
if __name__ == '__main__':
    app.run(debug = True)