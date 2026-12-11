# Day 1 - 연습용 게시글 30개 이상 넣기 (주제: 정글 Q&A)
#
# 게시글 하나에 들어갈 것:
#   title, body, author, tags(목록), comments(목록: author, body, created_at), created_at

# TODO 1. db.py에서 게시글 컬렉션 가져오기
from db import posts

# TODO 2. 게시글 데이터를 목록으로 만들기 (처음엔 3개로 시험)
q_posts = [
    {
    "title"     : "시작", 
    "body"      : "안녕", 
    "author"    : "조은아", 
    "tags"      : ["인사"], 
    "comments"  : [], 
    "created_at": "2026-12-11"
    },
    {
    "title"     : "중간", 
    "body"      : "이네", 
    "author"    : "넵", 
    "tags"      : ["인사"], 
    "comments"  : [], 
    "created_at": "2026-12-12"
    },
    {
    "title"     : "끝", 
    "body"      : "바이", 
    "author"    : "조은아", 
    "tags"      : ["인사"], 
    "comments"  : [], 
    "created_at": "2026-12-11"
    }
]

# TODO 3. 여러 번 실행해도 중복으로 쌓이지 않게 하기
posts.delete_many({})

# TODO 4. 저장하고, 몇 개 들어갔는지 출력하기
posts.insert_many(q_posts)
print(posts.count_documents({}))

# TODO 5. 30개 이상으로 늘리기
