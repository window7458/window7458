from flask import Flask, request, render_template_string

# Flask 앱 생성
app = Flask(__name__)

# 과목과 ID를 저장할 딕셔너리
subjects_dict = {}

# HTML 템플릿
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>과목 리스트</title>
</head>
<body>
    <h2>과목 추가하기</h2>
    <form method="POST">
        과목 이름: <input type="text" name="subject_name"><br>
        과목 ID: <input type="text" name="subject_id"><br>
        <input type="submit" name="action" value="추가하기">
    </form>
    <h2>과목 삭제하기</h2>
    <form method="POST">
        과목 이름: <input type="text" name="delete_subject_name"><br>
        <input type="submit" name="action" value="삭제하기">
    </form>
    <h2>현재 과목 리스트</h2>
    <ul>
    {% for subject, id in subjects_dict.items() %}
        <li>과목: {{ subject }}, ID: {{ id }}</li>
    {% endfor %}
    </ul>
</body>
</html>
"""


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        action = request.form.get('action')

        if action == "추가하기":
            # 폼 데이터에서 과목 이름과 ID를 가져온다
            subject_name = request.form.get('subject_name')
            subject_id = request.form.get('subject_id')

            # 딕셔너리에 추가
            if subject_name and subject_id:  # 입력값이 비어있지 않은 경우에만 추가
                subjects_dict[subject_name] = subject_id

        elif action == "삭제하기":
            # 삭제할 과목 이름을 가져온다
            delete_subject_name = request.form.get('delete_subject_name')

            # 딕셔너리에서 삭제
            if delete_subject_name in subjects_dict:  # 과목이 딕셔너리에 존재하는 경우에만 삭제
                del subjects_dict[delete_subject_name]

    # HTML 페이지 렌더링
    return render_template_string(HTML_TEMPLATE, subjects_dict=subjects_dict)


if __name__ == '__main__':
    app.run(debug=True)
