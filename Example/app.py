from flask import Flask, request, abort, render_template, session, redirect, url_for

app = Flask(__name__)



def search_blog_by_id(blog_df, blog_id):
    if not blog_id:
        return blog_df
    return blog_df[blog_df['id'] == blog_id]

def search_blog_by_name(blog_df, blog_name):
    if not blog_name:
        return blog_df
    return blog_df[blog_name in blog_df['name'].values]



@app.route('/')
def home():
    return render_template("home.html")

@app.route("/user")
def user():
    return render_template("user.html")

@app.route("/log")
def log():
    return render_template("log.html")

@app.route("/blog/<int:blog_id>")
def blog(blog_id):
    return render_template("blog.html")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080, use_reloader=False)