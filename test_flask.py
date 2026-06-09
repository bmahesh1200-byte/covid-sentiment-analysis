from flask import Flask, render_template
import os
app = Flask(__name__)
@app.route('/')
def test():
    return render_template('index.html')

if __name__ == '__main__':
    with app.app_context():
        print("Testing template render...")
        try:
            render_template('index.html')
            print("Success")
        except Exception as e:
            import traceback
            traceback.print_exc()
