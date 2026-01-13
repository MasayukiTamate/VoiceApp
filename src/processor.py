import numpy as np
from io import BytesIO
from scipy.io import wavfile

class AudioProcessor:
    """
    音声データの処理を行うクラスなのじゃ。
    音量変更などの機能を提供するのじゃ。
    """
    def __init__(self):
        pass

    def change_volume(self, audio_data: object, volume: float) -> object:
        """
        音声データの音量を変更するのじゃ。

        Args:
            audio_data (object): 元の音声データ (BytesIO)。
            volume (float): 音量倍率 (0.0 〜 4.0)。

        Returns:
            object: 音量変更後の音声データ (BytesIO)。
        """
        if audio_data is None:
            return None

        try:
            # BytesIOから読み込むためにポインタを戻すのじゃ
            audio_data.seek(0)
            
            # scipyを使ってwavデータを読み込むのじゃ
            # samplerate: サンプリングレート, data: 波形データ
            samplerate, data = wavfile.read(audio_data)

            # 音量を変更するのじゃ
            # 型をfloatにして計算し、元の型に戻す必要があるのじゃ
            # クリッピング（音割れ）を防ぐために範囲を制限するのも重要じゃが、
            # ここでは単純に掛け算して、元のデータ型の範囲に収めるのじゃ
            
            dtype = data.dtype
            new_data = data * volume
            
            # クリップ処理（型ごとの最大・最小値を超えないようにする）
            if np.issubdtype(dtype, np.integer):
                info = np.iinfo(dtype)
                new_data = np.clip(new_data, info.min, info.max)
            else:
                # floatの場合はクリップしなくても再生できる場合が多いが、念のため
                new_data = np.clip(new_data, -1.0, 1.0)

            # 元の型に戻すのじゃ
            new_data = new_data.astype(dtype)

            # 新しいBytesIOオブジェクトに書き込むのじゃ
            output_bytes = BytesIO()
            wavfile.write(output_bytes, samplerate, new_data)
            output_bytes.seek(0)
            
            return output_bytes

        except Exception as e:
            # エラーが発生した場合は元のデータをそのまま返すか、Noneを返すか
            # ここではエラーをログに出して元のデータを返すようにするのじゃ
            print(f"Error changing volume: {e}")
            return audio_data
