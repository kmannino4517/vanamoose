from flask import Flask, request, render_template
from beginner_5k import generate_beginner_5k_plan
from intermediate_5k import generate_intermediate_5k_plan
from advanced_5k import generate_advanced_5k_plan
from beginner_10k import generate_beginner_10k_plan
from intermediate_10k import generate_intermediate_10k_plan

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/plan', methods=['GET', 'POST'])
def plan():
    if request.method == 'POST':
        name = request.form.get('name', 'Runner')
        goal = request.form.get('goal', '').lower()
        experience = request.form.get('experience', '').lower()
    else:
        name = request.args.get('name', 'Runner')
        goal = request.args.get('goal', '').lower()
        experience = request.args.get('experience', '').lower()
        if not goal or not experience:
            return """
                <!DOCTYPE html>
                <html lang="en">
                <head><meta charset="UTF-8"><title>Generate Plan</title></head>
                <body>
                  <h2>Generate a Custom Plan</h2>
                  <form method="post">
                    Name: <input type="text" name="name" value="Runner"><br>
                    Goal Race (e.g. 5K): <input type="text" name="goal" value="5k"><br>
                    Experience Level (Beginner, Intermediate, Advanced): <input type="text" name="experience"><br>
                    <input type="submit" value="Generate Plan">
                  </form>
                </body>
                </html>
            """

    if goal == "5k":
        if experience == "beginner_5k":
            plan_obj = generate_beginner_5k_plan()
        elif experience == "intermediate_5k":
            plan_obj = generate_intermediate_5k_plan()
        elif experience == "advanced_5k":
            plan_obj = generate_advanced_5k_plan()
    
    elif goal == "10k":
            if experience == "beginner_10k":
                plan_obj = generate_beginner_10k_plan()
            elif experience == "intermediate_10k":
                plan_obj = generate_intermediate_10k_plan()
            else:
                return "<p>Invalid experience level. Please enter Beginner or Intermediate.</p>"
    else:
        return "<p>Invalid goal. Please enter 5K or 10K.</p>"

        return render_template("plan.html", name=name, plan=plan_obj)

    return "<p>Sorry, only 5K & 10K plans are available right now.</p>"

@app.route('/beginner_5k')
def beginner_5k():
    plan = generate_beginner_5k_plan()
    return render_template("plan.html", name="Runner", plan=plan)

@app.route('/intermediate_5k')
def intermediate_5k():
    plan = generate_intermediate_5k_plan()
    return render_template("plan.html", name="Runner", plan=plan)

@app.route('/advanced_5k')
def advanced_5k():
    plan = generate_advanced_5k_plan()
    return render_template("plan.html", name="Runner", plan=plan)

@app.route('/beginner_10k')
def beginner_10k():
    plan = generate_beginner_10k_plan()
    return render_template("plan.html", name="Runner", plan=plan)

@app.route('/intermediate_10k')
def intermediate_10k():
    plan = generate_intermediate_10k_plan()
    return render_template("plan.html", name="Runner", plan=plan)

if __name__ == '__main__':
    app.run(debug=True)
