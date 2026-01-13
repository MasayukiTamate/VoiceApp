import streamlit as st
from src.recorder import VoiceRecorder
from src.player import AudioPlayer
from src.processor import AudioProcessor # AudioProcessorをインポート

class VoiceApp:
    """
    メインアプリケーションのロジックを管理するクラスなのじゃ。
    UIの構築と各コンポーネントの連携を行うのじゃ。
    """
    def __init__(self):
        """
        VoiceAppのコンストラクタなのじゃ。
        レコーダーとプレイヤーを初期化するのじゃ。
        """
        self.recorder = VoiceRecorder() # 録音機能のインスタンス
        self.player = AudioPlayer()     # 再生機能のインスタンス
        self.processor = AudioProcessor() # 音声処理機能のインスタンス
        self.title = "自分の声を確認するアプリなのじゃ" # アプリのタイトル

    def run(self) -> None:
        """
        アプリケーションを実行するのじゃ。
        画面の描画とイベント処理を行うのじゃ。
        """
        st.title(self.title)
        st.write("マイクを使って声を録音し、すぐに確認できるのじゃ。")

        # 録音セクション
        st.subheader("1. 録音")
        audio_data = self.recorder.record()

        # 再生セクション
        if audio_data:
            st.subheader("2. 確認")
            
            # 音量調整用スライダーを追加するのじゃ
            # 0% (0.0) 〜 400% (4.0)、初期値は 100% (1.0)
            volume = st.slider("音量調整 (0% - 400%)", min_value=0.0, max_value=4.0, value=1.0, step=0.1)
            
            # 音量を変更するのじゃ
            # スライダーの値が変わるとここが再実行されるのじゃ
            processed_audio = self.processor.change_volume(audio_data, volume)
            
            self.player.play(processed_audio)
            
            if processed_audio:
                st.success("録音が完了したのじゃ！")
