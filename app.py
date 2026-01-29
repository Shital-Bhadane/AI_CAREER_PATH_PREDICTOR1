from flask import Flask, render_template, request

from google import genai
client = genai.Client(api_key="AIzaSyC3QgVaJtL7rhmOJrk1i-WzeOplqb59i-A")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template('index.html')
    elif request.method == "POST":
        v1 = int(request.form.get("inp1"))
        v2 = request.form.get("inp2")
        v3 = request.form.get("inp3")
        v4 = int(request.form.get("inp4"))
        v5 = int(request.form.get("inp5"))
        v6 = int(request.form.get("inp6"))
        v7 = request.form.get("inp7")
        v8 = request.form.get("inp8")
        v9 = request.form.get("inp9")
        v10 = request.form.get("inp10")
        v11 = request.form.get("inp11")
        v12 = int(request.form.get("inp12"))
        v13 = request.form.get("inp13")

        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=f"Analyze the following student profile and provide personalized career guidance. Sudent Profil is {v1},{v2},{v3},{v4},{v5},{v6},{v7},{v8},{v9},{v10},{v11},{v12},{v13}. Task is Suggest best career paths, Explain why, and Give a 6-month learning roadmap. Mandaterly give all the output in html format. make it as moderen website add some animation."
        )

        result = response.text

        return render_template('result.html', res =result)

#app.run(debug=True)

