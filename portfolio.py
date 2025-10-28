from flask import Flask, request

app = Flask(_name_)

# Home Page
@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Shweta's Portfolio</title>
        <style>
            body {font-family: Arial; text-align: center; background: #f0f2f5;}
            h1 {color: #007bff;}
            a {text-decoration: none; color: #007bff; margin: 10px;}
            form {margin-top: 20px;}
            input, textarea {width: 300px; padding: 8px; margin: 5px;}
            button {padding: 8px 15px; background: #007bff; color: white; border: none;}
        </style>
    </head>
    <body>
        <h1>Welcome to Shweta's Portfolio</h1>
        <p>Hello! I'm <b>Shweta</b>, a passionate web developer skilled in Python and Flask.</p>
        <p>I enjoy designing user-friendly websites and learning new technologies.</p>
        <p><a href="/">Home</a> | <a href="/contact">Contact</a></p>
    </body>
    </html>
    """

# Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        return f"<h3>Thank you, {name}! Your message has been sent successfully.</h3><p><a href='/'>Go Back Home</a></p>"

    return """
    <html>
    <head><title>Contact Shweta</title></head>
    <body style='font-family: Arial; text-align: center;'>
        <h2>Contact Shweta</h2>
        <form method="POST">
            <input type="text" name="name" placeholder="Your Name" required><br>
            <input type="email" name="email" placeholder="Your Email" required><br>
            <textarea name="message" placeholder="Your Message" rows="4" required></textarea><br>
            <button type="submit">Send</button>
        </form>
        <p><a href="/">Back to Home</a></p>
    </body>
    </html>
    """