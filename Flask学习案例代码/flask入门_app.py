# 导入Flask类，用于创建Web应用
from flask import Flask
# 创建Flask应用实例，__name__表示当前模块名，用于确定应用根目录
app = Flask(__name__)

# 使用装饰器定义路由，将URL路径'/'与下面的函数绑定
@app.route('/')
def hello_world():
    # 当用户访问根路径时，返回字符串'Hello, World!'作为响应
    return 'Hello, World!'

# 判断当前模块是否作为主程序运行（而不是被import导入）
if __name__ == '__main__':
    # 启动Flask开发服务器
    # host='0.0.0.0': 允许外部设备通过服务器IP访问
    # port=8080: 监听8080端口
    # debug=True参数开启调试模式：
        # 1. 代码修改后自动重启服务器
        # 2. 提供详细的错误页面
        # 3. 禁用生产环境优化
    app.run(host='0.0.0.0', port=8080,debug=True)
