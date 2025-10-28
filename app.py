from flask import Flask, request

app = Flask(_name_)

# ---------------- HOME PAGE ----------------
@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Flask Assignment 2</title>
        <style>
            body {font-family: Arial; background: #f2f2f2; text-align: center;}
            .container {background: white; padding: 20px; width: 300px;
                        margin: 100px auto; border-radius: 10px; box-shadow: 0 0 10px gray;}
            a {display: block; margin: 10px; text-decoration: none; color: white;
               background: green; padding: 10px; border-radius: 5px;}
            a:hover {background: darkgreen;}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Welcome!</h2>
            <p>Select an option below:</p>
            <a href="/login">Login Form</a>
            <a href="/feedback">Feedback Form</a>
        </div>
    </body>
    </html>
    '''


# ---------------- LOGIN FORM ----------------
@app.route('/login')
def login_form():
    return '''
    <html>
    <head>
        <title>Login Form</title>
        <style>
            body {font-family: Arial; background: #f9f9f9; text-align: center;}
            form {background: white; padding: 20px; width: 300px;
                  margin: 100px auto; border-radius: 10px; box-shadow: 0 0 10px gray;}
            input {width: 90%; padding: 8px; margin: 8px 0;}
            input[type=submit] {background: green; color: white; border: none; cursor: pointer;}
            input[type=submit]:hover {background: darkgreen;}
        </style>
    </head>
    <body>
        <form action="/login" method="POST">
            <h2>Login</h2>
            <input type="text" name="username" placeholder="Username"><br>
            <input type="password" name="password" placeholder="Password"><br>
            <input type="submit" value="Login">
        </form>
    </body>
    </html>
    '''

@app.route('/login', methods=['POST'])
def login_submit():
    username = request.form.get('username')
    password = request.form.get('password')

    if not username or not password:
        return '''
        <h2 style="color:red; text-align:center;">Error: Both fields are required!</h2>
        <p style="text-align:center;"><a href="/login">Go Back</a></p>
        '''

    return f'''
    <h2 style="text-align:center; color:green;">Welcome, {username}!</h2>
    <p style="text-align:center;"><a href="/">Go Home</a></p>
    '''


# ---------------- FEEDBACK FORM ----------------
@app.route('/feedback')
def feedback_form():
    return '''
    <html>
    <head>
        <title>Feedback Form</title>
        <style>
            body {font-family: Arial; background: #f0f0f0; text-align: center;}
            form {background: white; padding: 20px; width: 350px;
                  margin: 100px auto; border-radius: 10px; box-shadow: 0 0 10px gray;}
            textarea, input {width: 90%; padding: 8px; margin: 8px 0;}
            input[type=submit] {background: blue; color: white; border: none; cursor: pointer;}
            input[type=submit]:hover {background: darkblue;}
        </style>
    </head>
    <body>
        <form action="/feedback" method="POST">
            <h2>Feedback Form</h2>
            <input type="text" name="name" placeholder="Your Name"><br>
            <input type="email" name="email" placeholder="Your Email"><br>
            <textarea name="message" placeholder="Your Message"></textarea><br>
            <input type="submit" value="Submit Feedback">
        </form>
    </body>
    </html>
    '''

@app.route('/feedback', methods=['POST'])
def feedback_submit():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    if not name or not email or not message:
        return '''
        <h2 style="color:red; text-align:center;">Error: Please fill all fields!</h2>
        <p style="text-align:center;"><a href="/feedback">Go Back</a></p>
        '''

    return f'''
    <html>
    <head>
        <title>Feedback Received</title>
        <style>
            body {{font-family: Arial; background: #fafafa; text-align: center; padding-top: 50px;}}
            div {{background: white; display: inline-block; padding: 20px; border-radius: 10px;
                 box-shadow: 0 0 10px gray;}}
            a {{text-decoration: none; color: white; background: blue; padding: 8px 12px;
                border-radius: 5px; display: inline-block; margin-top: 10px;}}
            a:hover {{background: darkblue;}}
        </style>
    </head>
    <body>
        <div>
            <h2>Feedback Received!</h2>
            <p><b>Name:</b> {name}</p>
            <p><b>Email:</b> {email}</p>
            <p><b>Message:</b> {message}</p>
            <a href="/">Go Home</a>
        </div>
    </body>
    </html>
    '''


# ---------------- RUN APP ----------------
if _name_ == '_main_':
    app.run(debug=True)
