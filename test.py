import streamlit as st
import os #ファイルやフォルダを操作するための道具

st.set_page_config(page_title='My Storage', page_icon='🎨', layout='wide')

#デザイン　　
css = """
<style>
/* 1. 全体の背景 */
.stApp {
    background-image: url("https://www.jigsaw.jp/img/goods/L/ens7038151402.jpg");
    background-size: cover;
    background-attachment: fixed;
}

div.block-container {
    background-color: rgba(255, 255, 255, 0.5) !important; 
    padding: 3rem !important;
    border-radius: 20px;
    margin-top: 2rem;
}

[data-testid="stColumn"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* 「列（カラム）」自体を白いカードにする */
[data-testid="stColumn"] [data-testid="stColumn"] {
    background-color: white !important;      /* 背景を白に */
    border: 1px solid #d0d0d0 !important;    /* 枠線 */
    border-radius: 15px !important;          /* 角丸 */
    padding: 15px !important;                /* 内側の余白 */
    box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important; /* 影 */
    transition: all 0.3s ease !important;    /* アニメーションの準備 */
    margin-bottom: 20px !important;
}

/* ホバーした時に浮き上がらせる */
[data-testid="stColumn"] [data-testid="stColumn"]:hover {
    transform: translateY(-10px) !important; /* 上に10px浮く */
    box-shadow: 0 10px 20px rgba(0,0,0,0.2) !important; /* 影を濃く */
    border-color: #ff4b4b !important;        /* 枠線を赤っぽく */
    z-index: 999 !important;
}

/* 文字色を黒に強制（ダークモード対策） */
[data-testid="stColumn"] [data-testid="stColumn"]* {
    color: #333333 !important;
}

/*  サイドバー */
[data-testid="stSidebar"] {
    background-color: rgba(255,255,255,0.9);
}
</style>
"""
st.markdown(css, unsafe_allow_html=True)


BASE_DIR = 'my_storage' #大元のフォルダ名
CATEGORIES = ['成績', 'プライベート', 'メモ']

#フォルダの準備
for cat in CATEGORIES:
     path = os.path.join(BASE_DIR, cat)
     if not os.path.exists(path):
          os.makedirs(path)

#---サイド場ー---
with st.sidebar:
    st.title('⚙設定・アップロード')
    target_cat = st.selectbox('保存先を選択', CATEGORIES)
    uploaded_file = st.file_uploader('ファイルを選んでね', type=['pdf', 'png', 'jpg'])
    
    if st.button('保存する', use_container_width=True):
        if uploaded_file is not None:
            #保存用のパス（フォルダ名＋ファイル名）を作る
            save_path = os.path.join(BASE_DIR, target_cat, uploaded_file.name)

            #実際にファイルを保存する
            with open(save_path, 'wb') as f:
                f.write(uploaded_file.getbuffer())

            st.success(f'保存完了！：{uploaded_file.name}')
            st.balloons()
            st.snow()
            #st.rerun()
        else:
            st.error('ファイルを選択してください')

# --- メイン部分 ---
st.title("📂 保存済みファイル一覧")

#カテゴリーの数だけタブを作成
tabs = st.tabs(CATEGORIES)

for i, cat in enumerate(CATEGORIES):
    with tabs[i]:
        st.subheader(f'{cat}の一覧')
        # 保存フォルダの中身を全部取ってくる
        target_path = os.path.join(BASE_DIR, cat)
        files = os.listdir(target_path)

        # ファイルがあるかチェック
        if len(files) == 0:
            st.write("まだファイルはありません。")
        else:
            #画面を4列にわける
            cols = st.columns(4)

            # 取得したファイル名を1つずつ取り出して表示するループ
            for j, file_name in enumerate(files):
                #順番に列を割り振る
                col = cols[j % 4]
                # カードのような枠線を付ける
                with col:
                    card_container = st.columns(1)[0]
                    with card_container:
                        #ファイルの完全な住所を作る
                        file_full_path = os.path.join(target_path, file_name)
                        
                        
                        # アイコンと名前を表示
                        if file_name.endswith((".png", ".jpg", ".jpeg")):
                                st.write(f"🖼️ **{file_name}**")
                                st.image(file_full_path, use_container_width=True)
                        elif file_name.endswith(".pdf"):
                                st.write(f"📄 **{file_name}**")
                                
                                # PDFを開く（ダウンロード）ボタン
                                with open(file_full_path, "rb") as f:
                                    st.download_button(
                                        label="PDFを開く",
                                        data=f,
                                        file_name=file_name,
                                        mime="application/pdf"
                                    )
                        else:
                                st.write(f"📁 {file_name}")

                        
                        # 削除ボタン（keyにはファイル名を使って区別する）
                        if st.button("削除", key=f'del_{cat}_{file_name}', use_container_width=True) :
                                os.remove(file_full_path) # 物理的にファイルを削除
                                st.success("削除しました")
                                st.rerun() # 画面を再読み込みしてリストを更新

