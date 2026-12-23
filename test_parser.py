import unittest
import hongguo_downloader as downloader


class ParserTests(unittest.TestCase):
    def test_missing_player(self):
        self.assertEqual(downloader.extract_m3u8("<html>unavailable</html>"), (None, ""))

    def test_player(self):
        html = '<script>var player_abc={"url":"https://example.org/video.m3u8","title":"demo"}</script>'
        self.assertEqual(downloader.extract_m3u8(html), ("https://example.org/video.m3u8", "demo"))


if __name__ == "__main__":
    unittest.main()
