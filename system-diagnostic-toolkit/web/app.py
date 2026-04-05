from flask import Flask, render_template
import sys, os
sys.path.append(os.path.abspath('../src'))

from parser import parse_logs
from analyzer import analyze_logs
from ai_analyzer import ai_analyze

app = Flask(__name__)

@app.route("/")
def index():
    logs = parse_logs("../data/sample_logs.txt")
    return render_template("index.html",
        results=analyze_logs(logs),
        insights=ai_analyze(logs)
    )

app.run(debug=True)
