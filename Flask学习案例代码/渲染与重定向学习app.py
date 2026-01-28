from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)
@app.route('/nihao/')
@app.route('/nihao/<name>')
def saynihao(name=None):
    # 如果没有传入name参数，使用默认值"小明"
    if name is None:
        name = "小明"
    return render_template('hello.html', name=name)

# 重定向1：使用固定参数
@app.route('/gonihao')
def go_nihao():
    # 重定向到/nihao/小红
    return redirect('/nihao/小红')

# 重定向2：使用url_for带参数
@app.route('/gosayhello')
def go_sayhello():
    # 重定向到/nihao/小刚
    return redirect(url_for('saynihao', name='小刚'))
if __name__ == '__main__':
  app.run(host='0.0.0.0', port=8080,debug=True)
