# Day 1 - Flask 서버. 위에서부터 하나씩 직접 작성하고, 하나 끝날 때마다 실행해 보기.

# TODO 1. 필요한 도구 가져오기 (Flask, 그리고 db.py에서 만든 것)
from flask import Flask

# TODO 2. Flask 앱 만들기
app = Flask(__name__)   

# TODO 3. 화면 주소 3개: 목록, 상세, 작성 (templates 폴더의 HTML을 보여주기)
#   확인: 브라우저에서 화면 3개가 열린다

# TODO 4. GET /api/posts  (게시글 목록)
#   받는 것: 없음
#   돌려주는 것: 게시글들의 id, 제목, 작성자, 태그, 작성일

# TODO 5. GET /api/posts/<id>  (게시글 상세)
#   받는 것: 게시글 id
#   돌려주는 것: 본문과 댓글까지 전부. 없는 id면 어떻게 할지도 정하기

# TODO 6. POST /api/posts  (게시글 작성)
#   받는 것: 제목, 본문, 작성자, 태그(쉼표로 구분한 글자)
#   할 일: 빈 값 확인 -> 태그 나누기 -> 작성일 붙이기 -> 저장

# TODO 7. POST /api/posts/<id>/comments  (댓글 작성)
#   받는 것: 게시글 id, 댓글 작성자, 댓글 내용
#   할 일: 그 게시글의 댓글 목록에 하나 추가

# TODO 8. 서버 실행하기
if __name__ == "__main__" :
    app.run()