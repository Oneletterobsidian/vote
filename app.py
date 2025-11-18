from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# 投票问题（poll question）
poll_question = "your favorite way to study?"

# 选项列表（choices list）
# 内存存储 (in-memory storage)，程序重启后会清零
choices = [
    {"id": 1, "text": "Collaborative Learning", "votes": 0},
    {"id": 2, "text": "Mentorship", "votes": 0},
    {"id": 3, "text": "Online Courses", "votes": 0},
    {"id": 4, "text": "Paper-based learning", "votes": 0},
]

# 简单的 HTML 模板（simple inline HTML template）
INDEX_HTML = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <title>Simple Voting App</title>
</head>
<body>
    <h1>{{ question }}</h1>
    <form method="post" action="{{ url_for('vote') }}">
        {% for c in choices %}
            <div>
                <label>
                    <input type="radio" name="choice_id" value="{{ c.id }}">
                    {{ c.text }}
                </label>
            </div>
        {% endfor %}
        <button type="submit">Submit</button>
    </form>
    <p>
        <a href="{{ url_for('results') }}">View Results</a>
    </p>
</body>
</html>
"""

RESULTS_HTML = """
<!doctype html>
<html lang="zh-cn">
<head>
    <meta charset="utf-8">
    <title>Voting Results</title>
</head>
<body>
    <h1>{{ question }}</h1>
    <h2>Current Results</h2>
    <ul>
        {% for c in choices %}
            <li>{{ c.text }}: {{ c.votes }} votes</li>
        {% endfor %}
    </ul>
    <p>
        <a href="{{ url_for('index') }}">Back to Vote</a>
    </p>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def index():
    """显示投票页面（show voting page）"""
    return render_template_string(INDEX_HTML, question=poll_question, choices=choices)


@app.route("/vote", methods=["POST"])
def vote():
    """处理投票（handle vote submission）"""
    choice_id = request.form.get("choice_id")
    if not choice_id:
        # 没选任何选项（no choice selected）
        return "You must select a choice.", 400

    # 将表单里的字符串 id 转为 int
    try:
        cid = int(choice_id)
    except ValueError:
        return "invalid choice.", 400

    # 在 choices 列表中找到对应选项并加票
    for c in choices:
        if c["id"] == cid:
            c["votes"] += 1
            break
    else:
        # 没找到匹配选项
        return "choice not found.", 404

    # 投票完重定向到结果页（redirect to results page）
    return redirect(url_for("results"))


@app.route("/results", methods=["GET"])
def results():
    """显示投票结果（show voting results）"""
    return render_template_string(RESULTS_HTML, question=poll_question, choices=choices)


if __name__ == "__main__":
    # debug=True 方便开发调试（auto reload & debug info）
    app.run(debug=True)
