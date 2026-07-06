#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用本机 ffmpeg 验证 download_m3u8 的端到端下载+合并代码路径。
不触碰红果 CDN（数据中心 IP 会被拦），改用公共测试 HLS 流证明链路可用。
输出写入 output/verify/public_test.mp4，作为「视频保存目录」样例。
"""
import pathlib
import hongguo_downloader as h

# 用本机已有的 ffmpeg（不在 PATH，显式指定）
FF = r"D:\EVCapture\ffmpeg.exe"
h.FFMPEG_BIN = h._resolve_ffmpeg(FF)
print("resolved ffmpeg:", h.FFMPEG_BIN)

pathlib.Path("output/verify").mkdir(parents=True, exist_ok=True)
out = "output/verify/public_test.mp4"

# 公共测试流（数据中心 IP 可直达，不受红果 CDN 拦截影响）
url = "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8"
ok = h.download_m3u8(url, out, ref="https://test-streams.mux.dev/", retries=1)
print("DOWNLOAD", "OK" if ok else "FAIL")

if ok:
    size = pathlib.Path(out).stat().st_size
    print(f"验证产出文件：{out}  ({size/1024/1024:.2f} MB)")
