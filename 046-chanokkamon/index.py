from flask import Flask, app, render_tempiate_string, adort, render_template_string 
app = Flask(__name__)

PAGE = """

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>   

    <h1>Hello, world!</h1>
    
</body>
</html>

"""

@app.route("/" )
def index():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(debug=True)