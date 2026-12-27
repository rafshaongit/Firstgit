from pathlib import Path

html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My First Web Page</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f2f6ff;
            color: #24324a;
            text-align: center;
            padding: 60px 20px;
        }
        .card {
            max-width: 650px;
            margin: auto;
            padding: 35px;
            background: white;
            border-radius: 14px;
            box-shadow: 0 4px 18px rgba(0, 0, 0, 0.08);
        }
        h1 { color: #2457a7; }
        button {
            background: #2457a7;
            color: white;
            border: 0;
            padding: 12px 22px;
            border-radius: 7px;
            cursor: pointer;
            font-size: 16px;
        }
        #message { margin-top: 18px; font-weight: bold; }
    </style>
</head>
<body>
    <main class="card">
        <h1>Welcome to My First Web Page!</h1>
        <p>This simple HTML page is hosted using GitHub Pages.</p>
        <p>HTML provides the structure, CSS adds the design, and JavaScript adds interactivity.</p>
        <button onclick="showMessage()">Click Me</button>
        <p id="message"></p>
    </main>

    <script>
        function showMessage() {
            document.getElementById("message").textContent =
                "Hello! Your web page is working successfully.";
        }
    </script>
</body>
</html>
"""

path = Path("/mnt/data/index.html")
path.write_text(html, encoding="utf-8")
print(f"Created: {path}")
STDOUT/STDERR
