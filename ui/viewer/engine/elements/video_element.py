
from pathlib import Path

from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
)

from ui.viewer.engine.elements.base_element import BaseElement
from util.icons import get_icon


class VideoElement(BaseElement):

    def __init__(
        self,
        data: dict,
        parent=None,
        base_path=None,
        **kwargs
    ):
        super().__init__(data, parent, base_path)

        self.source = data.get("source", "")

        # 미디어 플레이어
        self.player = QMediaPlayer(self)

        self.audio_output = QAudioOutput(self)
        self.player.setAudioOutput(self.audio_output)

        # 영상 출력 위젯
        self.video_widget = QVideoWidget(self)
        self.player.setVideoOutput(self.video_widget)

        self.video_widget.setAspectRatioMode(
            Qt.AspectRatioMode.KeepAspectRatio
        )

        # 재생 버튼
        self.play_button = QPushButton(self)
        self.play_button.clicked.connect(self.toggle_playback)

        # 진행바
        self.position_slider = QSlider(
            Qt.Orientation.Horizontal,
            self
        )

        self.position_slider.sliderMoved.connect(
            self.player.setPosition
        )

        # 재생 시간
        self.time_label = QLabel("00:00 / 00:00", self)

        # 볼륨
        self.volume_slider = QSlider(
            Qt.Orientation.Horizontal,
            self
        )

        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(100)

        self.volume_slider.valueChanged.connect(
            lambda value: self.audio_output.setVolume(value / 100)
        )

        # 컨트롤 영역
        self.controls_layout = QHBoxLayout()
        self.controls_layout.addWidget(self.play_button)
        self.controls_layout.addWidget(self.position_slider, 1)
        self.controls_layout.addWidget(self.time_label)
        self.controls_layout.addWidget(self.volume_slider)

        # 전체 레이아웃
        self.main_layout = QVBoxLayout(self)

        self.main_layout.addWidget(self.video_widget, 1)
        self.main_layout.addLayout(self.controls_layout)

        self.player.positionChanged.connect(
            self.update_position
        )

        self.player.durationChanged.connect(
            self.update_duration
        )

        self.player.playbackStateChanged.connect(
            self.update_play_button
        )

        # 영상 로드
        self.load_video()

        self.render()

    def load_video(self):
        if not self.source:
            raise ValueError("Video source is required.")

        video_path = Path(self.source)

        if not video_path.is_absolute():
            if self.base_path is None:
                raise ValueError(
                    "base_path is required for relative video paths."
                )

            video_path = Path(self.base_path) / video_path

        if not video_path.exists():
            raise FileNotFoundError(
                f"Video file not found: {video_path}"
            )

        self.player.setSource(
            QUrl.fromLocalFile(str(video_path.resolve()))
        )

    def toggle_playback(self):
        if (
            self.player.playbackState()
            == QMediaPlayer.PlaybackState.PlayingState
        ):
            self.player.pause()
        else:
            self.player.play()

    def update_play_button(self, state):
        if state == QMediaPlayer.PlaybackState.PlayingState:
            icon_name = "pause.svg"
        else:
            icon_name = "play.svg"

        icon_size = max(1, self.scaled(20))

        self.play_button.setIcon(
            get_icon(
                icon_name,
                color="#FFFFFF",
                size=icon_size
            )
        )

    def update_position(self, position):
        self.position_slider.blockSignals(True)
        self.position_slider.setValue(position)
        self.position_slider.blockSignals(False)

        self.update_time_label()

    def update_duration(self, duration):
        self.position_slider.setRange(0, duration)
        self.update_time_label()

    def update_time_label(self):
        position = self.player.position()
        duration = self.player.duration()

        def format_time(milliseconds):
            seconds = milliseconds // 1000
            minutes = seconds // 60
            seconds %= 60

            return f"{minutes:02}:{seconds:02}"

        self.time_label.setText(
            f"{format_time(position)} / {format_time(duration)}"
        )

    def render(self):
        self.update_geometry()

        # 배율
        scale = self.scale_factor

        # 레이아웃 여백 및 간격
        margin = self.scaled(6)
        spacing = self.scaled(4)

        self.main_layout.setContentsMargins(
            margin,
            margin,
            margin,
            margin
        )

        self.main_layout.setSpacing(spacing)
        self.controls_layout.setSpacing(spacing)

        # 컨트롤 크기
        control_height = max(1, self.scaled(36))

        # 재생 버튼: 1:1 비율
        self.play_button.setFixedSize(
            control_height,
            control_height
        )

        # 아이콘 크기
        icon_size = max(1, self.scaled(20))

        self.play_button.setIconSize(
            QSize(icon_size, icon_size)
        )

        # 버튼 아이콘 갱신
        self.update_play_button(
            self.player.playbackState()
        )

        # 볼륨 슬라이더
        self.volume_slider.setFixedWidth(
            max(1, self.scaled(70))
        )

        # 재생 시간
        self.time_label.setMinimumWidth(
            max(1, self.scaled(90))
        )

        # 글자 크기
        font_size = max(1, self.scaled(14))

        # 재생 버튼 스타일
        self.play_button.setStyleSheet(f"""
            QPushButton {{
                background-color: #F97316;
                border: none;
                border-radius: {control_height // 2}px;
            }}

            QPushButton:hover {{
                background-color: #EA580C;
            }}
        """)

        # 재생 시간 스타일
        self.time_label.setStyleSheet(f"""
            QLabel {{
                color: #333333;
                font-size: {font_size}px;
            }}
        """)

        # 슬라이더 크기
        self.position_slider.setFixedHeight(
            max(1, self.scaled(18))
        )

        self.volume_slider.setFixedHeight(
            max(1, self.scaled(18))
        )

        self.show()
