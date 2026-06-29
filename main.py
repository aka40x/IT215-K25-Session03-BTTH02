from fastapi import FastAPI

app = FastAPI(
    title = 'Xử lý danh sách sách theo trạng thái',
    description='API trả về danh sách khóa học'
)

books = [
  {
    "id": 1,

    "title": "Python Basic",

    "author": "Nguyen Van A",

    "category": "programming",

    "year": 2022,

    "is_available": True
  },
  {

    "id": 2,

    "title": "Web API Design",

    "author": "Tran Van B",

    "category": "web",

    "year": 2021,

    "is_available": False

  }
]

@app.get('/books/avaiable')
def get_books_avaiable():
    lst = []
    for i in books:
        if i['is_available'] is True:
            lst.append(i)
    return lst
  
@app.get('/books/borrowed')
def get_books_borrow():
  lst = []
  for i in books:
    if i['is_available'] is False:
      lst.append(i)
  return lst