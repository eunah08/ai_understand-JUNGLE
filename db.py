# Day 1 - MongoDB 연결

# TODO 1. MongoDB에 접속하는 도구 가져오기
from pymongo import MongoClient

# TODO 2. 내 컴퓨터의 MongoDB에 접속하기
client = MongoClient('localhost:27017')

# TODO 3. 사용할 데이터베이스와 게시글 컬렉션 정하기
db = client.daba
posts = db.posts