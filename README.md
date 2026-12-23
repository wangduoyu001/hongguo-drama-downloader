# 短剧网页下载工具

## 来源与限制

默认站点 hongguoapp.cn 的官方身份未经核实。有用户反馈其可能是第三方镜像。请勿将其视为红果官方站点。仅处理你有权下载的内容。代码许可证不授予视频版权。

## 排障

HTTP 404 可能表示地址失效。403、502 或无播放地址可能由访问限制或页面变更导致。请核对来源和权限后停止重试。可用 --test 测试单集。请在反馈中附上脱敏后的错误码和页面路径，勿提供 Cookie。

# 红果短剧批量下载器 · 使用说明

> ⚠️ **合规声明**：本工具仅供**个人学习分镜、离线研究**使用。
> - 下载内容版权归原作者/平台所有，**请勿传播、二创搬运、商用**。
> - 批量抓取可能违反平台服务条款，请仅用于个人学习并控制频率。
> - 由此产生的版权/账号风险由使用者自行承担。

## 环境准备（本地电脑，非云端）
1. 安装 Python 3.8+（已装在 D 盘更好）。
2. 安装下载后端（二选一，推荐 yt-dlp）：
   - `pip install yt-dlp`
   - 或本机已有 ffmpeg：若 ffmpeg 不在 PATH，用 `--ffmpeg` 显式指定 exe 路径，
     例如 `python hongguo_downloader.py --id 15297 --ffmpeg "D:\EVCapture\ffmpeg.exe"`。
     脚本也会自动探测 `D:\EVCapture\`、`C:\ffmpeg\bin\` 等常见目录作为兜底。
3. 确认能访问 `https://www.hongguoapp.cn`（家庭宽带一般可直接访问）。

## 怎么拿到「id」
浏览器打开红果短剧网页版 → 点开想下的那部剧 →
地址栏类似 `https://www.hongguoapp.cn/voddetail/15297.html`
或 `https://www.hongguoapp.cn/vodplay/15297-1-1.html`
其中 **15297** 就是 id。

## 运行
```bash
# 0) 随机剧解析自测（不下载，验证解析逻辑 + CDN 域名分布，适合在任意网络快速验证）
python hongguo_downloader.py --selftest 20

# 1) 先测 1 集，确认你本地能下（最重要的一步）
python hongguo_downloader.py --id 15297 --test

# 2) 整部批量下载到 D:/短剧
python hongguo_downloader.py --id 15297 --out "D:/短剧"

# 3) 按剧名搜索并整部下载（家庭宽带通常可过，被拦则改用 --id）
python hongguo_downloader.py --name "宴律" --out "D:/短剧"
python hongguo_downloader.py --name "宴律" --select        # 多结果时手动选

# 4) 也可直接贴链接，自动提取 id
python hongguo_downloader.py --url "https://www.hongguoapp.cn/vodplay/15297-1-1.html"

# 5) 只下第 5~10 集 / 加延时防封（--delay 默认 1.5 秒）
python hongguo_downloader.py --id 15297 --start 5 --end 10
python hongguo_downloader.py --id 15297 --delay 3
```

## 为什么要在本地跑，而不是让 AI 云端跑？
- 红果播放页/CDN 域名会**按剧轮换**（实测见 `wwzycdn.10cong.com`、`wangwangzyvod.com` 等多个源）。
- 该站视频 CDN（HyperCDN）会**屏蔽数据中心 IP**（云服务器/沙箱），只放行家庭宽带。
- 实测：播放页接口可解析（拿到 m3u8 主索引），但**视频分片（变体列表 + .ts）被 CDN 返回 502**。
- 因此脚本逻辑已用「随机剧 --selftest」+「公共测试流」验证，但**红果真实整集下载必须由你在家庭宽带电脑执行**。

## 常见问题
- **大量 502/403**：CDN 屏蔽了你的 IP 或需要登录态。请核实站点和访问权限，遇限制停止请求。请勿分享登录凭据。
- **搜索无结果 / 被拦截**：该站搜索接口可能被 Cloudflare 拦截（云端实测 403）。家庭宽带通常能过；若仍不行，直接用浏览器打开剧集页拿 `--id` 最稳。
- **某集下到一半断流**：重跑脚本，已存在的集会自动跳过；脚本对单集失败会自动重试 2 次。
- **如何避免被封**：保持默认 `--delay 1.5`，不要并发，单部剧分多次下。
