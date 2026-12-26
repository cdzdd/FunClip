# Cut from card 01 to card 03

[Original video · 8.84 s](./chapters.mp4) · [Finished clip · 3.28 s](./first-last.mp4) · [Original SRT](./chapters.srt) · [Clip SRT](./first-last.srt)

Play the two MP4 files to compare the cuts. If your browser cannot play the video, download it and open it with its matching SRT file. The captions below show how the second selected line moves up to follow the first.

播放原片和成片，对照字幕时间。若浏览器无法预览，可下载 MP4 和同名 SRT，在本地播放器打开。成片从 01 直接切到 03，第三句接在第一句后面。

| Card / 画面 | Transcript / 台词 | Source / 原片 (s) | Clip / 成片 (s) |
| --- | --- | --- | --- |
| 01 | 这并不是告别 | 0.520–1.780 | 0.000–1.260 |
| 02 | 这是一个篇章的结束 | 3.300–4.980 | Removed / 已剪掉 |
| 03 | 也是新篇章的开始 | 6.280–8.285 | 1.260–3.265 |

## Generate subtitles in your browser / 在浏览器中生成字幕

Download the original `chapters.mp4` above and drop it into [SenseVoice Web](https://funaudiollm-sensevoice-web.static.hf.space/). Select **Transcribe** → **Save SRT**. Save in a separate folder to avoid replacing `chapters.srt`. The video stays on your device. First use downloads about 256 MB.

下载上方的原片 `chapters.mp4`，拖入 [SenseVoice 网页版](https://funaudiollm-sensevoice-web.static.hf.space/?lang=zh)，转写后点击**下载 SRT**。请另存到其他文件夹，以免覆盖 `chapters.srt`。视频留在本机，首次使用需下载约 256 MB。

If your browser cannot decode AAC, run this next to the MP4 and drag in the WAV instead. Subtitle timing may vary.

若浏览器不支持 AAC，在原片目录运行下列命令，改用生成的 WAV。字幕时间可能与示例略有不同。

```shell
ffmpeg -n -i chapters.mp4 -vn -ac 1 -ar 16000 funclip-sample.wav
```

## Try it locally / 本地试剪

After [installation](../installation.md), run both commands from the repository root. The first command transcribes the supplied video with Paraformer and may download models. The second reuses that transcript. The `#` separates the two phrases to keep. No LLM key is needed.

[安装依赖](../installation.md)后，在仓库根目录依次运行下面两条命令。第一步用 Paraformer 转写自带样片，首次运行可能需要下载模型。第二步复用识别结果，用 `#` 分隔要保留的两句话。无需大模型密钥。

```shell
python funclip/videoclipper.py --stage 1 --file docs/chapters/chapters.mp4 --output_dir chapters-demo
python funclip/videoclipper.py --stage 2 --file docs/chapters/chapters.mp4 --output_dir chapters-demo --dest_text "这并不是告别#也是新篇章的开始" --output_file chapters-demo/first-last.mp4
```

Check `chapters-demo/total.srt` before clipping. If the words differ, copy both phrases from your transcript. Open `chapters-demo/first-last.mp4` and `chapters-demo/first-last.srt` to review the result. Timing can vary with the model.

剪辑前查看 `chapters-demo/total.srt`。若识别文字有差异，请从实际结果里复制首尾两句。成片和对应字幕在 `chapters-demo` 下的 `first-last.mp4` 和 `first-last.srt`，使用不同模型时切点可能略有差异。

## Sample credits / 样片来源

The Mandarin recording comes from [FLEURS](https://huggingface.co/datasets/google/fleurs) by Google and the FLEURS authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It is row 1 of `0000.parquet` in the `cmn_hans_cn` test split at revision `168de341b3db6859a9bac1c50a2ef5e3b47647e0`. [Original audio](https://github.com/QwenAudio/Qwen-Audio-Jev/blob/81a243e5750121b557b38aa12695d47154dfdae8/examples/audios/tasks/601158e75e991eeff3dface8.wav).

The [FunClip demo](https://huggingface.co/spaces/FunAudioLLM/FunClip/blob/435be1372a0daabdbf4224ad6e20a5144b30ec3d/README.md) trimmed the audio, adjusted pauses and added bilingual cards and a waveform. We transcribed the sample, kept the first and last spoken lines with FunClip and exported both subtitle files. The sample videos and subtitles in this directory are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
