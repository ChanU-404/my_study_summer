import os
import urllib.request

def get_wikidocs(page, out_dir=None):
    url = f"https://wikidocs.net/{page}"
    # 저장 폴더 결정: 지정 없으면 스크립트 폴더(인터프리터면 현재 작업폴더)
    if out_dir is None:
        out_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    os.makedirs(out_dir, exist_ok=True)

    dest = os.path.join(out_dir, f"wikidocs_{page}.html")
    with urllib.request.urlopen(url) as s, open(dest, "wb") as f:
        f.write(s.read())
    print("Saved to:", dest)

# 사용 예
get_wikidocs(12)
