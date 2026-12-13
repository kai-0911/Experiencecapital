# 結果ページの生成

結果ページ（result_*.html の16枚）は、このフォルダのテンプレートとデータから作っています。
直接 result_*.html を編集せず、次のファイルを直してから生成し直してください。

- 文章・色・画像・相性を直す → `characters.json`
- レイアウト・デザイン・機能を直す → `result_template.html`
- 生成：リポジトリのトップで `python3 _build/build_results.py`（Jinja2 が必要：`pip install jinja2`）

このフォルダは名前が `_` で始まるため、GitHub Pages では公開されません。
