from flask import Flask, render_template, request

from src.agents.agent import ask
#from src.rag.chat import ask


app = Flask(__name__)


@app.route("/")
def index():

    return render_template(
        "index.html"
    )



@app.route("/chat", methods=["POST"])
def chat():

    print("★★★★★ /chat に来ました ★★★★★")

    question = request.form["question"]

    result = ask(question)


    return render_template(
        "result.html",
        result=result
    )

@app.route("/review", methods=["POST"])
def review():

    document = request.form["document"]

    from src.tools.review_tool import review_requirement

    result = review_requirement.invoke(
        document
    )


    return render_template(
        "result.html",
        result=result
    )



@app.route("/generate", methods=["POST"])
def generate():

    condition = request.form["condition"]

    from src.tools.generate_tool import create_migration_requirement

    result = create_migration_requirement.invoke(
        condition
    )


    return render_template(
        "result.html",
        result=result
    )

@app.route("/function", methods=["POST"])
def function():

    condition = request.form["condition"]


    from src.tools.create_all_function_requirement import create_all_function_requirement


    result = create_all_function_requirement.invoke(
        condition
    )


    return render_template(
        "result.html",
        result=result
    )



if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )