from flask import Flask, request, abort, render_template, session, redirect, url_for
#import pandas as pd


app = Flask(__name__)

def load_blog_data():
    # This is a placeholder function. Replace with actual data loading logic.
    data = {
        'id': [1, 2, 3],
        'name': ['First Blog', 'Second Blog', 'Third Blog'],
        'content': ['Content of first blog', 'Content of second blog', 'Content of third blog']
    }
    return 
    #return pd.DataFrame(data)

def search_blog_by_id(blog_df, blog_id):
    if not blog_id:
        return blog_df
    return blog_df[blog_df['id'] == blog_id]

def search_blog_by_name(blog_df, blog_name):
    if not blog_name:
        return blog_df
    return blog_df[blog_df['name'].str.contains(blog_name)] #只要里面有包含关系就行

def blog_index(request):
    search_words = request.args.get('search_words', '')
    search_type = request.args.get('search_type', '')
    blog_df = load_blog_data()  # Assume this function loads your blog data into a DataFrame

    if search_type == 'id':
        blog_df = search_blog_by_id(blog_df, int(search_words))
    if search_type == 'name':
        blog_df = search_blog_by_name(blog_df, search_words)

    return blog_df


@app.route('/home')
@app.route('/')
def home():
    return render_template("home.html")

@app.route("/user")
def user():
    return render_template("user.html")

@app.route("/log")
def log():
    blogs = [
        {'id': 1, 'name': 'First Blog', 'content': 'Content of first blog'},
        {'id': 2, 'name': 'Second Blog', 'content': 'Content of second blog'},
        {'id': 3, 'name': 'Third Blog', 'content': 'Content of third blog'}
    ]
    class Paginator:
        def __init__(self, num_pages):
            self.num_pages = num_pages
    class BlogsPage:
        def __iter__(self):
            return iter(self.object_list)
        def __init__(self, blogs, number, paginator):
            self.object_list = blogs
            self.number = number
            self.paginator = paginator
            self.has_previous = number > 1
            self.has_next = number < paginator.num_pages
            self.previous_page_number = number - 1 if self.has_previous else 1
            self.next_page_number = number + 1 if self.has_next else paginator.num_pages
    paginator = Paginator(num_pages=3)
    blogs_page = BlogsPage(blogs, 1, paginator)
    return render_template("log.html", blogs_page=blogs_page)

@app.route("/blog/<int:blog_id>")
def blog(blog_id):
    return render_template("blog.html", blog_id=blog_id)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080, use_reloader=True)