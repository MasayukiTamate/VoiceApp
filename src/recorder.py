import streamlit as st
from typing import Optional

class VoiceRecorder:
    """
    音声録音機能を提供するクラスなのじゃ。
    Streamlitの機能を使用して録音を行うのじゃ。
    """
    def __init__(self):
        """
        VoiceRecorderの初期化を行うのじゃ。
        """
        pass

    def record(self) -> Optional[object]:
        """
        録音ウィジェットを表示し、録音された音声データを返すのじゃ。

        Returns:
            Optional[object]: 録音された音声データ（BytesIOなど）。録音されていない場合はNone。
        """
        # Streamlitのオーディオ入力ウィジェットを表示するのじゃ
        # ラベルは日本語で分かりやすくするのじゃ
        audio_value = st.audio_input("録音を開始するにはクリックするのじゃ")
        return audio_value
