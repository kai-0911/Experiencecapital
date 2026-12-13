# 結果ページ16枚を、テンプレートとキャラデータから生成する
#   使い方: python3 _build/build_results.py   （リポジトリのトップで実行）
#   文章を直すとき   → _build/characters.json を編集
#   レイアウトを直すとき → _build/result_template.html を編集
#   どちらも、編集後にこのスクリプトを実行すると result_*.html が作り直される
import json, os
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, '_build')
AXIS_PAIRS = [('内向', '外向'), ('秩序', '自由'), ('独立', '関係'), ('精神', '物質')]

env = Environment(loader=FileSystemLoader(BUILD), autoescape=False,
                  undefined=StrictUndefined, keep_trailing_newline=True)
tpl = env.get_template('result_template.html')
chars = json.load(open(os.path.join(BUILD, 'characters.json'), encoding='utf-8'))
for c in chars:
    html = tpl.render(c=c, axis_pairs=AXIS_PAIRS)
    with open(os.path.join(ROOT, f"result_{c['slug']}.html"), 'w', encoding='utf-8') as f:
        f.write(html)
print(f'{len(chars)} pages built')
