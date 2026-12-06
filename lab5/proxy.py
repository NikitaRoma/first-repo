class VideoFile:
    def __init__(self, filename: str):
        self.filename = filename
        self.load_from_disk()

    def load_from_disk(self):
        print(f"Загрузка тяжелого видеофайла {self.filename} с диска...")

    def play(self):
        print(f"Воспроизведение видео {self.filename}")


class VideoProxy:
    def __init__(self, filename: str):
        self.filename = filename
        self._real_video = None

    def play(self):
        if self._real_video is None:
            self._real_video = VideoFile(self.filename)
        self._real_video.play()


video = VideoProxy("lecture.mp4")
print("Видео создано, но еще не загружено")
video.play()
video.play()
