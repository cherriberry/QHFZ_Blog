from flask import Flask, request, jsonify

app = Flask(__name__)

###案例1###
@app.route('/') 
def home(): 
    return '欢迎来到首页！'

###案例2###
@app.route('/hello') 
@app.route('/hi') 
@app.route('/greet') 
def greet(): 
    return '你好！访问 /hello 或 /hi 或 /greet' 

###案例3###
@app.route('/user/<username>') 
def show_user_profile(username): 
    return f'用户: {username} 的个人主页'

###案例4###
@app.route('/post/<int:post_id>') 
def show_post(post_id): 
    return f'文章ID: {post_id} 的内容'

###案例5###
@app.route('/api', methods=['GET', 'POST']) 
def handle_api(): 
    if request.method == 'GET': 
        return jsonify({'method': 'GET请求成功'}) 
    else: 
        return jsonify({'method': 'POST请求成功'}), 201

###案例6###
# /photos  "拍照"这个功能按钮 
@app.route('/photos') 
def take_photo(): 
     return "📸 点击这里拍照" 

# /books/  "所有书"的列表 
@app.route('/books/') 
def view_books(): 
    return ''' 
        📁 你的所有书：
         - 书1.jpg
         - 书2.jpg 
         - 书3.jpg
        ''' 

# 判断当前模块是否作为主程序运行（而不是被导入）
if __name__ == '__main__':
  # 启动Flask开发服务器
  # host='0.0.0.0': 允许外部设备通过服务器IP访问
  # port=8080: 监听8080端口
  # debug=True参数开启调试模式：
    # 1. 代码修改后自动重启服务器
    # 2. 提供详细的错误页面
    # 3. 禁用生产环境优化
  app.run(host='0.0.0.0', port=8080,debug=True)