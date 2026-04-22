from app import create_app

app = create_app()

@app.route("/")
def home():
    return """
    <html>
    <body style="font-family: Arial; padding: 40px;">
        <h1>AI Document Assistant</h1>

        <input id="q" placeholder="Ask something..." style="width:300px; padding:10px"/>
        <button onclick="ask()">Ask</button>

        <h3>Response:</h3>
        <pre id="res" style="background:#f0f0f0; padding:15px;"></pre>

        <script>
        async function ask() {
            let q = document.getElementById("q").value;

            let res = await fetch("/query", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({query: q})
            });

            let data = await res.json();
            console.log(data);

            document.getElementById("res").innerText =
              data.answer || "No answer returned";
        }
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True, port=8000)