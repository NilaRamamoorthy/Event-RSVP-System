from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory storage for RSVPs
guests = []

@app.route("/rsvp", methods=["GET"])
def rsvp_form():
    # Render RSVP form
    return render_template("rsvp.html")

@app.route("/rsvp-confirm", methods=["POST"])
def rsvp_confirm():
    name = request.form.get("name")
    email = request.form.get("email")
    attending = request.form.get("attending")  # "yes" or "no"

    if not name or not email or not attending:
        return "All fields are required!", 400

    # Save guest
    guests.append({"name": name, "email": email, "attending": attending.lower()})

    # Redirect to personalized thank-you page
    return redirect(url_for("thank_you", name=name))

@app.route("/thank-you/<name>")
def thank_you(name):
    return render_template("thank_you.html", name=name)

@app.route("/guests")
def list_guests():
    attending = request.args.get("attending")
    if attending:
        filtered = [g for g in guests if g["attending"] == attending.lower()]
    else:
        filtered = guests
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=False)
