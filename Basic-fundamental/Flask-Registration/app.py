
from flask import Flask, request

app = Flask(__name__)
@app.route("/")
def home():
    return """
    <h2>User Registration Form</h2>
    <form action="/register" method="POST">
        Name: <input type="text" name="name" required>
        <br><br>
        City: <input type="text" name="city" required>
        <br><br>
        Phone: <input type="text" name="phone" required>
        <br><br>
        <input type="submit" value="Register">
    </form>
    """
@app.route("/register", methods=["POST"])
def register():
    name = request.form["name"]
    city = request.form["city"]
    phone = request.form["phone"]
    return f"""
    <h2>Registration Successful!</h2>
    <p>Name: {name}</p>
    <p>City: {city}</p>
    <p>Phone: {phone}</p>
    <a href="/">Register Another User</a>
    """
if __name__ == "__main__":
    app.run(debug=True)


