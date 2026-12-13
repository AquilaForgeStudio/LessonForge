
from pathlib import Path

from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from PySide6.QtWidgets import QPushButton

from ui.viewer.engine.elements.base_element import BaseElement
from util.icons import get_icon


class AudioElement(BaseElement):

    def __init__(
        self,
        data: dict,
        parent=None,
        base_path=None,
        **kwargs
    ):
        super().__init__(data, parent, base_path)

        self.source = data.get("source", "")

        # 오디오 플레이어
        self.player = QMediaPlayer(self)

        self.audio_output = QAudioOutput(self)
        self.player.setAudioOutput(self.audio_output)

        # 재생 버튼
        self.play_button = QPushButton(self)
        self.play_button.clicked.connect(
            self.toggle_playback
        )

        # 오디오 재생 상태
        self.is_playing = False

        self.player.playbackStateChanged.connect(
            self.update_play_button
        )

        # 오디오 로드
        self.load_audio()

        self.render()

    def load_audio(self):
        if not self.source:
            raise ValueError("Audio source is required.")

        audio_path = Path(self.source)

        if not audio_path.is_absolute():
            if self.base_path is None:
                raise ValueError(
                    "base_path is required for relative audio paths."
                )

            audio_path = Path(self.base_path) / audio_path

        if not audio_path.exists():
            raise FileNotFoundError(
                f"Audio file not found: {audio_path}"
            )

        self.player.setSource(
            QUrl.fromLocalFile(str(audio_path.resolve()))
        )

    def toggle_playback(self):
        if (
            self.player.playbackState()
            == QMediaPlayer.PlaybackState.PlayingState
        ):
            self.player.stop()
            self.player.setPosition(0)
        else:
            self.player.setPosition(0)
            self.player.play()

    def update_play_button(self, state):
        if state == QMediaPlayer.PlaybackState.PlayingState:
            icon_name = "pause.svg"
            self.is_playing = True
        else:
            icon_name = "play.svg"
            self.is_playing = False

        icon_size = max(1, self.scaled(20))

        self.play_button.setIcon(
            get_icon(
                icon_name,
                color="#FFFFFF",
                size=icon_size
            )
        )

    def render(self):
        self.update_geometry()

        # 배율
        button_size = max(1, self.scaled(44))
        icon_size = max(1, self.scaled(20))

        # 버튼 크기
        self.play_button.setFixedSize(
            button_size,
            button_size
        )

        # 아이콘 크기
        self.play_button.setIconSize(
            QSize(icon_size, icon_size)
        )

        # 버튼 스타일
        self.play_button.setStyleSheet(f"""
            QPushButton {{
                background-color: #F97316;
                border: none;
                border-radius: {button_size // 2}px;
            }}

            QPushButton:hover {{
                background-color: #EA580C;
            }}
        """)

        # 현재 재생 상태에 맞는 아이콘
        self.update_play_button(
            self.player.playbackState()
        )

        self.show()
