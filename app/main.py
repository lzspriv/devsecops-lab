import ast
from flask import Flask, request, jsonify
from app.database import get_user, init_db

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify({"status": "ok", "message": "devsecops-lab running"})


@app.route("/user/<int:user_id>")
def user(user_id):
    result = get_user(user_id)
    if result:
        return jsonify({"user": result})
    return jsonify({"error": "not found"}), 404


@app.route("/eval")
def run_eval():
    expr = request.args.get("expr", "")
    try:
        # 使用 ast.literal_eval 替代 eval，僅允許解析安全的 Python 資料結構（如字串、數值、串列）
        result = ast.literal_eval(expr)
        return jsonify({"result": str(result)})
    except (ValueError, SyntaxError):
        return jsonify({"error": "Invalid input"}), 400


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)  # nosemgrep: python.flask.security.audit.app-run-param-config.avoid_app_run_with_bad_host -- Codespaces需要綁定0.0.0.0才能對外access，非production環境
