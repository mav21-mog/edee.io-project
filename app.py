from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    answer = ""

    if request.method == "POST":
        query = request.form.get("query", "")
        answer = f"You asked: {query}"

    return f"""
    <html>
    <body style="font-family: Arial; padding: 40px;">
        <h1>✅ AI Document Assistant</h1>
        
        <form method="post">
            <input name="query" placeholder="Ask something..." style="width:300px; padding:10px"/>
            <button type="submit">Ask</button>
        </form>

        <h3>Response:</h3>
        <div style="background:#f0f0f0; padding:15px;">
            {answer}
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True, port=8000)