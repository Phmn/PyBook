此目录用于存放从 PPT 或用户上传的图片资源。

建议命名：
- course-card.png   (左侧课程卡片截图)
- slide1-img.png    (其它幻灯片截图)

如果你有 .pptx 文件，运行项目根目录下的 `extract_images.py`：

python .\extract_images.py .\presentation.pptx .\assets\

之后将提取出的图片重命名为上面的约定名，打开 `deck.md` 即可预览。
