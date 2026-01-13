import streamlit as st

class AudioPlayer:
    """
    音声再生機能を提供するクラスなのじゃ。
    """
    def __init__(self):
        """
        AudioPlayerの初期化を行うのじゃ。
        """
        pass

    def play(self, audio_data: object) -> None:
        """
        音声データを再生するのじゃ。

        Args:
            audio_data (object): 再生する音声データ。
        """
        if audio_data:
            st.write("録音した音声を再生するのじゃ：")
            st.audio(audio_data)
        else:
            st.warning("再生する音声データがないのじゃ。")
