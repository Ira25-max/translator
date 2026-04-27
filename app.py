from flask import Flask, request, render_template
from translator import translate_text

app = Flask(__name__)

# Home Route

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    input_text = ""
    selected_lang = ""

    if request.method == "POST":
        input_text = request.form.get("text", "").strip()
        selected_lang = request.form.get("lang", "").strip()

        if input_text and selected_lang:
            try:
                result = translate_text(input_text, selected_lang)
            except Exception as e:
                result = f"Error: {str(e)}"
        else:
            result = "Please enter text and select language"

    return render_template(
        "index.html",
        result=result,
        input_text=input_text,
        selected_lang=selected_lang
    )



# Run Server

if __name__ == "__main__":
    app.run(debug=True)