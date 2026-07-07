from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Aditya@123",
    database="college"
)

@app.route("/", methods=["GET","POST"])
def index():

    result = None

    if request.method == "POST":

        branch = request.form["branch"]
        semester = request.form["semester"]

        cur = db.cursor()

        sql = """
        SELECT admission_fee, course_fee
        FROM course
        WHERE branch=%s AND semester=%s
        """

        cur.execute(sql,(branch,semester))

        result = cur.fetchone()

        cur.close()

    return render_template("index.html", result=result)

if __name__=="__main__":
    app.run(debug=True)