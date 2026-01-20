from flask import Flask, render_template

app = Flask(__name__)
# empty app created

@app.route('/') # Define a route for the root URL
def index():
    return "Hello, World!"  # Return a simple response

@app.route('/page1') # Define a route for the /about URL
def page1():
    return "This is Page 1"  # Return a simple response for Page 1

@app.route('/page2') # Define a route for the /contact URL
def page2():
    return render_template('test01.html') # Render the test01.html template


app.run(debug=True)  # Run the app in debug mode