import streamlit as st
# srcフォルダをパスに追加してインポートできるようにするのじゃ（念のため）
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.voice_app import VoiceApp

def main():
    """
    アプリケーションのエントリーポイントなのじゃ。
    VoiceAppを実行するのじゃ。
    """
    # ページ設定を行うのじゃ
    st.set_page_config(
        page_title="Voice Check App",
        page_icon="🎙️",
        layout="centered"
    )

    try:
        # アプリのインスタンスを作成して実行するのじゃ
        app = VoiceApp()
        app.run()
    except Exception as e:
        import traceback
        import datetime
        
        # エラーごとの詳細な分析と記録を行うのじゃ
        error_message = f"[{datetime.datetime.now()}] Error: {str(e)}\n"
        error_detail = traceback.format_exc()
        
        # エラーログファイルに追記するのじゃ
        with open("errarlog", "a", encoding="utf-8") as f:
            f.write(error_message)
            f.write(error_detail)
            f.write("-" * 20 + "\n")
            
        st.error("予期せぬエラーが発生したのじゃ。詳細は errarlog を確認してほしいのじゃ。")
        st.code(error_detail)

if __name__ == "__main__":
    main()
